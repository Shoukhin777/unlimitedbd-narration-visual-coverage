import copy,json,subprocess,sys,tempfile,unittest
from pathlib import Path
from core import audit
ROOT=Path(__file__).resolve().parent
EX=json.loads((ROOT/"example.json").read_text())
CASES=json.loads('[["match", {}, false], ["wrong", {"shots": [{"start_ms": 0, "end_ms": 1000, "concepts": ["disk"]}]}, true], ["gap", {"shots": []}, true], ["partial", {"shots": [{"start_ms": 0, "end_ms": 500, "concepts": ["router"]}]}, true], ["union", {"shots": [{"start_ms": 0, "end_ms": 600, "concepts": ["router"]}, {"start_ms": 300, "end_ms": 1000, "concepts": ["router"]}]}, false], ["edge", {"shots": [{"start_ms": 0, "end_ms": 800, "concepts": ["router"]}]}, false]]')
INVALID=json.loads('[{"narration": []}, {"narration": [{"start_ms": 0, "end_ms": 1000, "concept": "a"}, {"start_ms": 500, "end_ms": 1200, "concept": "b"}]}]')
FIELD='needs_review'
class AuditTests(unittest.TestCase):
    def test_valid_cases(self):
        for name,patch,expected in CASES:
            with self.subTest(name=name):
                obj=copy.deepcopy(EX); obj.update(patch)
                self.assertEqual(audit(obj)[FIELD],expected)
    def test_invalid_cases(self):
        for patch in INVALID:
            with self.subTest(patch=patch):
                obj=copy.deepcopy(EX); obj.update(patch)
                with self.assertRaises((ValueError,KeyError,TypeError)):
                    audit(obj)
    def test_deterministic_no_mutation(self):
        obj=copy.deepcopy(EX); result=audit(obj)
        self.assertEqual(obj,EX);self.assertEqual(result,audit(obj))
    def test_cli(self):
        p=subprocess.run([sys.executable,str(ROOT/"tool.py"),str(ROOT/"example.json")],capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(p.stdout),audit(EX))
    def test_cli_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"invalid.json";path.write_text("[]")
            p=subprocess.run([sys.executable,str(ROOT/"tool.py"),str(path)],capture_output=True,text=True)
            self.assertEqual(p.returncode,2)

def _case_0(self):
    obj=copy.deepcopy(EX); obj.update(CASES[0][1]); self.assertEqual(audit(obj)[FIELD],CASES[0][2])
AuditTests.test_case_match = _case_0
def _case_1(self):
    obj=copy.deepcopy(EX); obj.update(CASES[1][1]); self.assertEqual(audit(obj)[FIELD],CASES[1][2])
AuditTests.test_case_wrong = _case_1
def _case_2(self):
    obj=copy.deepcopy(EX); obj.update(CASES[2][1]); self.assertEqual(audit(obj)[FIELD],CASES[2][2])
AuditTests.test_case_gap = _case_2
def _case_3(self):
    obj=copy.deepcopy(EX); obj.update(CASES[3][1]); self.assertEqual(audit(obj)[FIELD],CASES[3][2])
AuditTests.test_case_partial = _case_3
def _case_4(self):
    obj=copy.deepcopy(EX); obj.update(CASES[4][1]); self.assertEqual(audit(obj)[FIELD],CASES[4][2])
AuditTests.test_case_union = _case_4
def _case_5(self):
    obj=copy.deepcopy(EX); obj.update(CASES[5][1]); self.assertEqual(audit(obj)[FIELD],CASES[5][2])
AuditTests.test_case_edge = _case_5
