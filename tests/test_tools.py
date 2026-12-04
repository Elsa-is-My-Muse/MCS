# SPDX-License-Identifier: MIT
"""Software-only tests; fixtures are fictitious, no private files are opened."""
from __future__ import annotations
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import public_scope as scope
import build_portal as portal
import check_repository as checks
import export_public as exporter


def fixture(root: Path, files: dict[str,str]) -> list[str]:
    files=dict(files)
    paths=sorted(set(files)|{'PUBLIC_FILES.json'})
    files['PUBLIC_FILES.json']=json.dumps({'schema_version':1,'visibility':'software-only','files':paths})
    for relative,text in files.items():
        path=root/relative;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(text,encoding='utf-8')
    return paths


class ScopeTests(unittest.TestCase):
    def test_manifest_is_software_only(self):
        self.assertTrue(scope.load_public_paths())
    def test_rejects_private_directories(self):
        for value in ['local-only/notes.md','hardware/source.py','software/interfaces/map.json']:
            self.assertIsNotNone(scope.policy_problem(value))
    def test_rejects_design_binary_and_archive_types(self):
        for suffix in ['.pdf','.zip','.png','.csv','.xml','.asc','.kicad_sch','.docx']:
            self.assertIsNotNone(scope.policy_problem('docs/file'+suffix))
    def test_rejects_escaping_paths(self):
        for value in ['../secret.md','/absolute.md','C:/private.md','tools/../secret.md','tools\\bad.py']:
            self.assertIsNotNone(scope.policy_problem(value))
    def test_rejects_secrets_and_oversize(self):
        self.assertIsNotNone(scope.policy_problem('.env'))
        self.assertIsNotNone(scope.policy_problem('tools/a.py',3*1024**2))
    def test_approved_python_allowed(self):
        self.assertIsNone(scope.policy_problem('tools/example.py'))
    def test_private_file_read_refused(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);fixture(root,{'README.md':'public'})
            with self.assertRaises(scope.ScopeError):scope.public_text(root,'private.md')
    def test_duplicate_manifest_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);fixture(root,{'README.md':'ok'})
            path=root/'PUBLIC_FILES.json';data=json.loads(path.read_text());data['files'].append('README.md');path.write_text(json.dumps(data))
            with self.assertRaises(scope.ScopeError):scope.load_public_paths(root)
    def test_cad_heuristic(self):
        self.assertTrue(scope.content_problems('('+'kicad_'+'sch (version 1))'))
    def test_connectivity_heuristic(self):
        self.assertTrue(scope.content_problems('"'+'mcu_'+'pins"'+': []'))
    def test_plain_document_does_not_trigger_heuristics(self):
        self.assertFalse(scope.content_problems('Software tool usage and release notes.'))


class PortalTests(unittest.TestCase):
    def test_portal_current(self):
        self.assertEqual((ROOT/'index.html').read_text(encoding='utf-8'),portal.build_html())
    def test_portal_only_embeds_allowlisted_documents(self):
        import re
        payload=json.loads(re.search(r'<script id="portal-data" type="application/json">(.*?)</script>',portal.build_html(),re.S).group(1))
        self.assertEqual(payload['visibility'],'software-only')
        self.assertTrue(set(payload['documents'])<=set(scope.load_public_paths()))
    def test_no_private_resource_links(self):
        allowed=set(scope.load_public_paths())
        for resource in portal.RESOURCES:
            self.assertNotEqual(resource['category'],'hardware')
            for link in resource['links']:self.assertIn(link['path'],allowed)
    def test_renderer_escapes_html(self):
        rendered=portal.render_markdown('<script>alert(1)</script>','README.md',set())
        self.assertNotIn('<script>',rendered);self.assertIn('&lt;script&gt;',rendered)
    def test_renderer_escapes_code(self):
        self.assertIn('&lt;example&gt;',portal.render_markdown('```\n<example>\n```','README.md',set()))
    def test_rebases_document_links(self):
        self.assertEqual(portal.resolve_link('docs/a.md','../README.md'),'README.md')
    def test_rejects_script_scheme(self):
        self.assertEqual(portal.resolve_link('README.md','javascript:alert'),'#')
    def test_renders_table(self):
        self.assertIn('<td>2</td>',portal.render_markdown('| A | B |\n| --- | --- |\n| 1 | 2 |','README.md',set()))
    def test_json_payload_cannot_close_script_container(self):
        import re
        from unittest.mock import patch
        original = portal.public_text
        def malicious_text(root, relative, paths=None):
            value = original(root, relative, paths)
            if relative == 'README.md':
                return value + '\n```\n</script><script>bad()</script>\n```\n'
            return value
        with patch.object(portal, 'public_text', side_effect=malicious_text):
            page = portal.build_html()
        self.assertNotIn('</script><script>bad()', page)
        match = re.search(r'<script id="portal-data" type="application/json">(.*?)</script>', page, re.S)
        self.assertIn('README.md', json.loads(match.group(1))['documents'])
    def test_offline_template_has_no_network_fetch(self):
        text=(ROOT/'tools/portal_template.html').read_text(encoding='utf-8')
        self.assertNotIn('fetch(',text);self.assertNotIn('<script src=',text)


class CheckTests(unittest.TestCase):
    def test_current_repository_passes(self):
        self.assertEqual(checks.run_checks()['errors'],[])
    def test_private_link_refused_even_if_file_exists(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);(root/'private.md').write_text('private')
            self.assertIn('non-public',checks.link_problem(root,'README.md','private.md',{'README.md'}))
    def test_link_outside_root_refused(self):
        self.assertIn('escapes',checks.link_problem(ROOT,'README.md','../secret.md',set()))
    def test_markdown_code_examples_not_links(self):
        text='[ok](README.md)\n```\n[not](private.md)\n```\n`[inline](secret.md)`'
        self.assertEqual(checks.markdown_links(text),['README.md'])
    def test_staged_content_checked_not_just_worktree(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);fixture(root,{'README.md':'private draft'})
            result=subprocess.run(['git','init','-q'],cwd=root,capture_output=True)
            if result.returncode:self.skipTest('Git not available')
            subprocess.run(['git','add','.'],cwd=root,check=True,capture_output=True)
            (root/'README.md').write_text('public reviewed',encoding='utf-8')
            report=checks.run_checks(root,staged=True,check_portal=False)
            self.assertTrue(any('Index differs' in error for error in report['errors']))
    def test_unlisted_public_file_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);fixture(root,{'README.md':'public'})
            (root/'unexpected.md').write_text('unreviewed',encoding='utf-8')
            report=checks.run_checks(root,check_portal=False)
            self.assertTrue(any('unexpected.md' in error for error in report['errors']))


class ExportTests(unittest.TestCase):
    def test_only_allowlisted_files_exported(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);paths=fixture(root,{'README.md':'public'})
            private=root/'local-only';private.mkdir();(private/'secret.md').write_text('never publish',encoding='utf-8')
            result=exporter.export_public(root,verify=False)
            output=Path(result['directory']);actual={p.relative_to(output).as_posix() for p in output.rglob('*') if p.is_file()}
            self.assertEqual(actual,set(paths))
            with zipfile.ZipFile(result['archive']) as z:
                self.assertEqual(set(z.namelist()),{exporter.NAME+'/'+p for p in paths})
                self.assertNotIn(b'never publish',b''.join(z.read(n) for n in z.namelist()))
    def test_archive_is_reproducible(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);fixture(root,{'README.md':'public'})
            first=exporter.export_public(root,verify=False);before=Path(first['archive']).read_bytes()
            second=exporter.export_public(root,verify=False)
            self.assertEqual(before,Path(second['archive']).read_bytes())
    def test_extra_output_file_not_deleted(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);fixture(root,{'README.md':'public'})
            output=root/'dist'/exporter.NAME;output.mkdir(parents=True);extra=output/'personal.txt';extra.write_text('keep')
            with self.assertRaises(scope.ScopeError):exporter.export_public(root,verify=False)
            self.assertEqual(extra.read_text(),'keep')
    def test_missing_input_fails_before_writing(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);fixture(root,{'README.md':'public'});(root/'README.md').unlink()
            with self.assertRaises(scope.ScopeError):exporter.export_public(root,verify=False)
            self.assertFalse((root/'dist').exists())
    def test_public_copy_works_without_private_material(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            for relative in scope.load_public_paths():
                dest=root/relative;dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_text(scope.public_text(ROOT,relative),encoding='utf-8',newline='\n')
            self.assertFalse((root/'local-only').exists())
            self.assertEqual(checks.run_checks(root)['errors'],[])
            self.assertEqual(portal.build_html(root),portal.build_html(ROOT))


if __name__=='__main__':
    unittest.main()
