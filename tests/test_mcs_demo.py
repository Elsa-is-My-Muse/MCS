# SPDX-License-Identifier: MIT
"""Repeatable tests of an original teaching model, not charging validation."""
import contextlib
import copy
import io
import json
import math
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from software import mcs_demo as demo

ROOT = Path(__file__).resolve().parents[1]


class ModelTests(unittest.TestCase):
    def running(self, config=None):
        model=demo.Session(config)
        for event in [{'type':'connect'},{'type':'ready'},{'type':'start','requested_power_kw':8}]:
            model.apply(event)
        return model

    def test_default_scenario(self):
        result=demo.run_scenario(demo.default_scenario())
        self.assertEqual(result['summary']['state'],'stopped')
        self.assertEqual(result['summary']['elapsed_seconds'],120)
        self.assertAlmostEqual(result['summary']['energy_kwh'],8*120/3600)

    def test_power_is_minimum(self):
        for config,expected in [(demo.Config(6,9),6),(demo.Config(12,4),4),(demo.Config(),8)]:
            with self.subTest(config=config):
                self.assertEqual(self.running(config).actual_power_kw,expected)

    def test_rejected_event_is_atomic(self):
        model=self.running();before=copy.deepcopy(model.__dict__)
        for event in [{'type':'tick','seconds':-1},{'type':'start','requested_power_kw':8},
                      {'type':'tick','seconds':60,'extra':True},{'type':'fault','reason':' '}]:
            with self.subTest(event=event):
                with self.assertRaises(demo.DemoError):model.apply(event)
                self.assertEqual(model.__dict__,before)

    def test_invalid_event_shapes(self):
        for value in [None,[],42,{}, {'type':3},{'type':'unknown'},{'type':'connect','unknown':1}]:
            with self.subTest(value=value):
                with self.assertRaises(demo.DemoError):demo.Session().apply(value)

    def test_every_state_event_pair(self):
        valid={'connect':{'idle'},'ready':{'connected'},'start':{'ready'},'tick':{'running'},
               'stop':{'connected','ready','running'},'fault':{'connected','ready','running'},'reset':{'stopped','fault'}}
        for state in demo.STATES:
            for kind,states in valid.items():
                model=demo.Session();model.state=state
                event={'type':kind}
                if kind=='start':event['requested_power_kw']=8
                if kind=='tick':event['seconds']=60
                if kind=='fault':event['reason']='synthetic'
                with self.subTest(state=state,event=kind):
                    if state in states:model.apply(event)
                    else:
                        with self.assertRaises(demo.DemoError):model.apply(event)

    def test_invalid_numbers(self):
        for value in [True,False,None,'8',0,-1,math.nan,math.inf,-math.inf,1001,10**400]:
            with self.subTest(value=repr(value)):
                with self.assertRaises(demo.DemoError):demo.Config(value,9)
                model=demo.Session();model.apply({'type':'connect'});model.apply({'type':'ready'})
                with self.assertRaises(demo.DemoError):model.apply({'type':'start','requested_power_kw':value})

    def test_fault_stops_model_and_blocks_tick(self):
        model=self.running();model.apply({'type':'tick','seconds':30});energy=model.energy_kwh
        model.apply({'type':'fault','reason':'synthetic'})
        self.assertEqual(model.actual_power_kw,0)
        with self.assertRaises(demo.DemoError):model.apply({'type':'tick','seconds':60})
        self.assertEqual(model.energy_kwh,energy)
        model.apply({'type':'reset'})
        self.assertEqual(model.state,'idle');self.assertEqual(model.fault_reason,'')
        self.assertEqual(model.energy_kwh,energy);self.assertEqual(model.elapsed_seconds,30)

    def test_stop_resets_power(self):
        model=self.running();model.apply({'type':'stop'})
        self.assertEqual(model.actual_power_kw,0);self.assertEqual(model.requested_power_kw,0)

    def test_tick_limits_and_total_elapsed(self):
        for seconds in [0,-1,True,math.nan,3601]:
            with self.subTest(seconds=seconds):
                with self.assertRaises(demo.DemoError):self.running().apply({'type':'tick','seconds':seconds})
        model=self.running()
        for _ in range(24):model.apply({'type':'tick','seconds':3600})
        self.assertEqual(model.elapsed_seconds,86400)
        with self.assertRaises(demo.DemoError):model.apply({'type':'tick','seconds':1})
        self.assertEqual(model.elapsed_seconds,86400)

    def test_event_count_limit(self):
        model=demo.Session();model.history=[{}]*demo.MAX_EVENTS
        with self.assertRaises(demo.DemoError):model.apply({'type':'connect'})

    def test_reason_validation(self):
        for reason in ['', ' ', 'x'*121, 123, None]:
            with self.subTest(reason=reason):
                with self.assertRaises(demo.DemoError):self.running().apply({'type':'fault','reason':reason})

    def test_returned_record_is_copy(self):
        model=demo.Session();record=model.apply({'type':'connect'});record['state']='fault'
        self.assertEqual(model.history[0]['state'],'connected')

    def test_incomplete_scenario_is_not_implied_success(self):
        scenario=demo.default_scenario();scenario['events']=[{'type':'connect'}]
        self.assertEqual(demo.run_scenario(scenario)['summary']['state'],'connected')

    def test_scenario_validation(self):
        values=[None,{},dict(demo.default_scenario(),schema_version=True),
                dict(demo.default_scenario(),schema_version=1.0),dict(demo.default_scenario(),name=' '),
                dict(demo.default_scenario(),events=[]),dict(demo.default_scenario(),events={}),
                dict(demo.default_scenario(),config={'unexpected':1}),dict(demo.default_scenario(),config=None),
                dict(demo.default_scenario(),extra=True),dict(demo.default_scenario(),events=[{}]*(demo.MAX_EVENTS+1))]
        for value in values:
            with self.subTest(value=str(value)[:100]):
                with self.assertRaises(demo.DemoError):demo.run_scenario(value)

    def test_example_results(self):
        expected=json.loads((ROOT/'software/examples/expected_results.json').read_text(encoding='utf-8'))
        for name,summary in expected.items():
            actual=demo.run_scenario(demo.load_scenario(ROOT/'software/examples'/f'{name}.json'))['summary']
            with self.subTest(name=name):
                for key,value in summary.items():
                    if isinstance(value,float):self.assertAlmostEqual(actual[key],value)
                    else:self.assertEqual(actual[key],value)

    def test_embedded_browser_examples_match_json_files(self):
        import re
        page=(ROOT/'software/demo.html').read_text(encoding='utf-8')
        match=re.search(r'<script id="demo-scenarios" type="application/json">(.*?)</script>',page,re.S)
        data=json.loads(match.group(1))
        self.assertEqual(set(data),{'normal_session','power_limited','fault_recovery'})
        for name,value in data.items():self.assertEqual(value,demo.load_scenario(ROOT/'software/examples'/f'{name}.json'))
        self.assertNotIn('fetch(',page);self.assertNotIn('<script src=',page)


class InputAndCLITests(unittest.TestCase):
    def test_invalid_json(self):
        for text in ['{"x":1,"x":2}', '{"x":NaN}', '{"x":Infinity}', '{bad', '['*1100]:
            with tempfile.TemporaryDirectory() as folder:
                path=Path(folder)/'input.json';path.write_text(text,encoding='utf-8')
                with self.subTest(text=text[:40]):
                    with self.assertRaises(demo.DemoError):demo.load_scenario(path)

    def test_input_size_limit(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'input.json';path.write_bytes(b' '*(demo.MAX_INPUT_BYTES+1))
            with self.assertRaises(demo.DemoError):demo.load_scenario(path)

    def test_bom_accepted(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'input.json';path.write_text(json.dumps(demo.default_scenario()),encoding='utf-8-sig')
            self.assertEqual(demo.load_scenario(path),demo.default_scenario())

    def test_cli_stdout(self):
        stdout=io.StringIO()
        with contextlib.redirect_stdout(stdout):self.assertEqual(demo.main([]),0)
        self.assertEqual(json.loads(stdout.getvalue())['summary']['state'],'stopped')

    def test_cli_writes_new_report_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            out=Path(folder)/'report.json'
            self.assertEqual(demo.main(['--output',str(out)]),0)
            before=out.read_bytes()
            with contextlib.redirect_stderr(io.StringIO()):self.assertEqual(demo.main(['--output',str(out)]),2)
            self.assertEqual(out.read_bytes(),before)

    def test_cli_rejects_bad_scenario_without_output(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'input.json';path.write_text('{}',encoding='utf-8');out=Path(folder)/'out.json'
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(demo.main([str(path),'--output',str(out)]),2)
            self.assertFalse(out.exists())

    def test_module_and_direct_entrypoints(self):
        for args in [['-m','software.mcs_demo'],['software/mcs_demo.py']]:
            with self.subTest(args=args):
                result=subprocess.run([sys.executable,'-B',*args],cwd=ROOT,capture_output=True,text=True,check=True)
                self.assertEqual(json.loads(result.stdout)['summary']['state'],'stopped')


if __name__=='__main__':unittest.main()
