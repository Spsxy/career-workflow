"""Synthetic, offline tests. No real applicant data, employers or outbound applications."""
import copy
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import unittest
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "career-workflow" / "scripts" / "workspace.py"
spec = importlib.util.spec_from_file_location("workspace", SCRIPT)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
TODAY = "2026-12-07"


class Flow(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.ws = m.Workspace(self.root / "Private")
        source = self.ws.answer({"text": "I supported customers using Example CRM for two years. I improved response time by 20 percent.", "userMessage": "Synthetic onboarding message 1"})["sourceId"]
        self.profile = dict(name="Alex Example", confirmedBy="Synthetic confirmation 2", documentRoot=str(self.root / "Documents"),
                            searchWindowDays=7, crmThreshold=65, preferences={"workModels":["remote"], "salaryMinimum":40000, "currency":"USD", "employmentTypes":["full-time"], "location":"US"},
                            confirmedPreferenceKeys=["workModels","salaryMinimum","currency","employmentTypes","location"],
                            branding={"name":"Example Career Studio", "accent":"#c2410c"},
                            facts=[dict(id="F1",text="Two years supporting customers using Example CRM",quote="I supported customers using Example CRM for two years.",sourceId=source,locator="Answer 1",confirmation="Synthetic confirmation 2",confirmed=True),
                                   dict(id="F2",text="Improved response time by 20 percent",quote="I improved response time by 20 percent.",sourceId=source,locator="Answer 1",confirmation="Synthetic confirmation 2",confirmed=True)])
        self.ws.profile(copy.deepcopy(self.profile))

    def tearDown(self):
        self.ws.db.close()
        self.temp.cleanup()

    def job(self, suffix="one"):
        description = "Required: customer support and CRM experience. Two years of experience. Improve service response times. Remote US full-time. Base salary USD 45,000. Preferred: customer service experience."
        points = [27,18,15,9,8,10,4]
        cards = {}
        for (key, maximum), value in zip(m.CATEGORIES.items(), points):
            cards[key] = dict(points=value,type="preferred" if key=="preferred" else "required",requirement="customer support and CRM experience" if key!="logistics" else "Remote US full-time",factIds=[] if key=="logistics" else ["F2" if key=="accomplishments" else "F1"],preferenceKeys=["workModels","employmentTypes","location"] if key=="logistics" else [],explanation="Synthetic evidence-backed scoring rationale")
        return dict(company="Example Employer",title="Customer Support Associate",url="https://employer.example/jobs/"+suffix,
                    source="company site",sourceUrls=["https://employer.example/jobs/"+suffix],requisition=suffix,
                    inspection="full",description=description,active=True,activeEvidence="Synthetic offline fixture: Apply form visible",posted="2026-12-06",dateEvidence="Synthetic fixture: Posted December 6, 2026",checkDate=TODAY,
                    location="Remote US",requiredQualifications=[dict(quote="customer support and CRM experience",status="met",factIds=["F1"])],preferredQualifications=[],scorecards=cards,
                    hardStops=[],uncertainties=[],reasonsToApply=["CRM experience","Customer support experience","Measured improvement"],nextAction="Review the exact packet")

    def import_job(self, record=None):
        result = self.ws.review([record or self.job()], TODAY)[0]
        return result["jobId"]

    def packet(self, job_id):
        job = self.ws.get("jobs", job_id)
        folder = Path(self.profile["documentRoot"]) / job["company"] / job["title"]
        folder.mkdir(parents=True,exist_ok=True)
        resume=folder / "Alex_Example_Resume.md"
        if not resume.exists(): resume.write_text("Fictional test resume, not an application",encoding="utf-8")
        return self.ws.packet(dict(jobId=job_id,files=[dict(kind="resume",path=str(resume))],answers=[dict(question="Experience?",answer="Two years",factIds=["F1"])],factIds=["F1"]),TODAY)

    def consent(self, packet, job):
        self.ws.approve(packet["packetId"],packet["hash"],"Synthetic exact-file approval",TODAY)
        self.ws.authorize(packet["packetId"],packet["hash"],self.ws.get("jobs",job)["url"],"Synthetic named-employer preparation permission",TODAY)

    def test_full_offline_flow(self):
        job=self.import_job()
        self.assertEqual(self.ws.get("jobs",job)["score"],91)
        packet=self.packet(job)
        self.consent(packet,job)
        self.ws.progress(packet["packetId"],"ready_for_user_submit","Synthetic final review fixture",TODAY)
        self.assertNotEqual(self.ws.get("jobs",job)["status"],"applied")
        self.ws.status(job,"applied","Synthetic human confirmation","user-confirmation",TODAY)
        exports=m.export(self.ws)
        self.assertTrue(all(Path(p).exists() for p in exports.values()))
        self.assertEqual(self.ws.get("jobs",job)["appliedDate"],TODAY)
        self.assertEqual(self.ws.items("reviews")[0]["jobId"],job)
        queue=(self.ws.root/"Morning Queue.md").read_text(encoding="utf-8")
        self.assertIn("Alex_Example_Resume.md",queue)
        self.assertIn("Draft answers for review",queue)
        csv=(self.ws.root/"tracker.csv").read_text(encoding="utf-8")
        self.assertIn("Alex_Example_Resume.md",csv)
        self.assertIn("I supported customers using Example CRM for two years.",csv)

    def test_quotes_and_sources_cannot_be_invented(self):
        p=copy.deepcopy(self.profile);p["facts"][0]["quote"]="Invented experience"
        with self.assertRaises(ValueError): self.ws.profile(p)
        r=self.job();r["scorecards"]["requiredSkills"]["requirement"]="Invented requirement"
        with self.assertRaises(ValueError): self.ws.review([r],TODAY)
        r=self.job();r["scorecards"]["requiredSkills"]["factIds"]=["F999"]
        with self.assertRaises(ValueError): self.ws.review([r],TODAY)

    def test_unknown_and_unmet_mandatory_qualification(self):
        r=self.job();r["requiredQualifications"][0].update(status="unknown",factIds=[],reason="Not confirmed")
        ident=self.import_job(r)
        self.assertEqual(self.ws.get("jobs",ident)["eligibility"],"held")
        with self.assertRaises(ValueError): self.packet(ident)
        r=self.job("two");r["requiredQualifications"][0].update(status="unmet",factIds=[],reason="Known mismatch")
        result=self.ws.review([r],TODAY)[0]
        self.assertEqual(result["eligibility"],"blocked");self.assertIsNone(result["jobId"])

    def test_preferences_must_be_confirmed(self):
        r=self.job();r["requiredQualifications"][0].update(factIds=[],preferenceKeys=["unconfirmedVisa"])
        with self.assertRaises(ValueError): self.ws.review([r],TODAY)
        r=self.job();r["scorecards"]["requiredSkills"].update(factIds=[],preferenceKeys=["workModels"])
        with self.assertRaises(ValueError): self.ws.review([r],TODAY)

    def test_dedup_board_tracking_and_excluded_history(self):
        self.import_job()
        r=self.job();r["url"]+="?utm_source=board"
        self.assertEqual(self.ws.review([r],TODAY)[0]["disposition"],"duplicate")
        r=self.job("excluded");r["hardStops"]=["Confirmed wrong geography"]
        self.ws.review([r],TODAY)
        self.assertEqual(self.ws.review([r],TODAY)[0]["disposition"],"duplicate")
        self.assertEqual(len(self.ws.items("jobs")),1)

    def test_date_inactive_and_inaccessible(self):
        r=self.job();r["posted"]="2026-11-01"
        self.assertEqual(self.ws.review([r],TODAY)[0]["eligibility"],"blocked")
        r=self.job("inactive");r["active"]=False
        self.assertEqual(self.ws.review([r],TODAY)[0]["eligibility"],"blocked")
        r=self.job("unknown");r["posted"]=None
        self.assertEqual(self.ws.review([r],TODAY)[0]["eligibility"],"held")
        r=self.job("snippet");r["inspection"]="metadata"
        with self.assertRaises(ValueError): self.ws.review([r],TODAY)
        r.pop("scorecards");self.assertIsNone(self.ws.review([r],TODAY)[0]["score"])

    def test_posting_window_includes_today_and_previous_six_days(self):
        r=self.job("boundary-kept");r["posted"]="2026-12-01"
        self.assertEqual(self.ws.review([r],TODAY)[0]["eligibility"],"eligible")
        r=self.job("boundary-excluded");r["posted"]="2026-11-30"
        self.assertEqual(self.ws.review([r],TODAY)[0]["eligibility"],"blocked")

    def test_every_draft_answer_needs_known_evidence(self):
        job=self.import_job();packet=self.packet(job)
        record=self.ws.get("packets",packet["packetId"])
        record["answers"]=[dict(question="Experience?",answer="An unsupported answer",factIds=["unknown"])]
        with self.assertRaises(ValueError): self.ws.packet(record,TODAY)

    def test_packet_and_approval_tampering(self):
        job=self.import_job();p=self.packet(job)
        with self.assertRaises(ValueError): self.ws.authorize(p["packetId"],p["hash"],self.job()["url"],"Synthetic permission",TODAY)
        with self.assertRaises(ValueError): self.ws.progress(p["packetId"],"prepared","Synthetic fixture",TODAY)
        with self.assertRaises(ValueError): self.ws.approve(p["packetId"],"wrong","Synthetic approval",TODAY)
        self.consent(p,job)
        Path(p["files"][0]["path"]).write_text("Changed fictional file",encoding="utf-8")
        with self.assertRaises(ValueError): self.ws.progress(p["packetId"],"ready_for_user_submit","Synthetic fixture",TODAY)

    def test_profile_and_reinspection_invalidate_approval(self):
        job=self.import_job();p=self.packet(job);self.consent(p,job)
        changed=copy.deepcopy(self.profile);changed["preferences"]["salaryMinimum"]=41000
        self.ws.profile(changed)
        self.assertIsNone(self.ws.get("packets",p["packetId"])["approval"])
        self.assertEqual(self.ws.get("jobs",job)["eligibility"],"held")
        self.ws.review([self.job()],TODAY,replace=True)
        p=self.packet(job);self.consent(p,job)
        self.ws.review([self.job()],TODAY,replace=True)
        self.assertIsNone(self.ws.get("packets",p["packetId"])["authorization"])

    def test_current_day_and_named_job_gate(self):
        job=self.import_job();p=self.packet(job)
        with self.assertRaises(ValueError): self.ws.approve(p["packetId"],p["hash"],"Synthetic approval","2026-12-08")
        self.ws.approve(p["packetId"],p["hash"],"Synthetic approval",TODAY)
        with self.assertRaises(ValueError): self.ws.authorize(p["packetId"],p["hash"],"https://other.example/jobs/1","Synthetic permission",TODAY)
        self.consent(p,job)
        with self.assertRaises(ValueError): self.ws.progress(p["packetId"],"submit","Not permitted",TODAY)

    def test_reinspection_preserves_applied_history(self):
        job=self.import_job()
        with self.assertRaises(ValueError): self.ws.status(job,"applied","Clicked button","assistant-observation",TODAY)
        with self.assertRaises(ValueError): self.ws.status(job,"approved","Agent self-approval","assistant")
        self.ws.status(job,"applied","Synthetic receipt","observed-employer-receipt",TODAY)
        self.ws.review([self.job()],TODAY,replace=True)
        self.assertEqual(self.ws.get("jobs",job)["submissionEvidence"]["evidence"],"Synthetic receipt")
        with self.assertRaises(ValueError): self.packet(job)

    def test_multiple_files_docx_runs_and_bad_file(self):
        docx=self.root / "Example.docx"
        with zipfile.ZipFile(docx,"w") as z:z.writestr("word/document.xml",'<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>Customer </w:t></w:r><w:r><w:t>support</w:t></w:r></w:p></w:body></w:document>')
        txt=self.root / "Facts.md";txt.write_text("Fictional fact",encoding="utf-8")
        result=self.ws.extract([str(docx),str(self.root / "missing.pdf"),str(txt)],"supporting")
        self.assertIn("error",result[1]);self.assertEqual(len(result),3)
        self.assertIn("Customer support",self.ws.get("sources",result[0]["sourceId"])["text"])
        self.assertTrue((self.ws.root / "Career Facts.md").exists())

    def test_formula_injection_and_path_safety(self):
        r=self.job();r["company"]="=Danger()";self.import_job(r)
        m.export(self.ws)
        self.assertIn("'=Danger()",(self.ws.root / "tracker.csv").read_text(encoding="utf-8"))
        self.assertEqual(m.safe_name("../CON"),".._CON")
        self.assertEqual(m.safe_name("CON"),"_CON")
        with self.assertRaises(ValueError): m.canonical("javascript:alert(1)")
        with self.assertRaises(ValueError): m.Workspace(ROOT / "career-workflow" / "private")

    def test_http_token_origin_and_no_submit_route(self):
        job=self.import_job();self.ws.db.commit()
        process=subprocess.Popen([sys.executable,str(SCRIPT),"--workspace",str(self.ws.root),"serve"],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        try:
            line=process.stdout.readline().strip()
            url=line.split(": ",1)[1];parsed=urllib.parse.urlsplit(url)
            base="http://"+parsed.netloc;token=urllib.parse.parse_qs(parsed.fragment)["token"][0]
            def request(path,method="GET",payload=None,auth=True,origin=None):
                headers={"Authorization":"Bearer "+token} if auth else {}
                if origin:headers["Origin"]=origin
                if payload is not None:headers["Content-Type"]="application/json"
                req=urllib.request.Request(base+path,data=json.dumps(payload).encode() if payload is not None else None,headers=headers,method=method)
                try:
                    with urllib.request.urlopen(req,timeout=5) as r:return r.status,r.read()
                except urllib.error.HTTPError as e:return e.code,e.read()
            self.assertEqual(request("/")[0],200)
            self.assertEqual(request("/app.js")[0],200)
            self.assertEqual(request("/api/state",auth=False)[0],401)
            self.assertEqual(request("/api/state")[0],200)
            self.assertEqual(request("/api/status","POST",dict(id=job,status="interview"),origin="https://evil.example")[0],403)
            self.assertEqual(request("/api/status","POST",dict(id=job,status="interview"),origin=base)[0],200)
            self.assertEqual(request("/api/status","POST",dict(id=job,status="applied"),origin=base)[0],400)
            self.assertEqual(request("/api/submit","POST",{},origin=base)[0],403)
            self.assertEqual(request("/api/file?path=../../secrets")[0],400)
        finally:
            process.terminate();process.communicate(timeout=5)

    def test_installation_and_no_overwrite(self):
        target=self.root/"installed"
        cmd=[sys.executable,str(SCRIPT.parent/"install.py"),"--host","claude","--dest",str(target)]
        first=subprocess.run(cmd,capture_output=True,text=True)
        self.assertEqual(first.returncode,0,first.stderr)
        self.assertTrue((target/"SKILL.md").exists())
        self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)

if __name__ == "__main__": unittest.main(verbosity=2)
