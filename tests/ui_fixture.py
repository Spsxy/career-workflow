"""Temporary fictional workspace for a loopback-only browser test."""
import test_workspace as t

fixture = t.Flow()
fixture.setUp()
try:
    job = fixture.import_job()
    fixture.packet(job)
    malicious = fixture.job("xss")
    malicious["company"] = '<img src=x onerror="window.injected=true">'
    fixture.ws.review([malicious], t.TODAY)
    fixture.ws.db.commit()
    t.m.serve(fixture.ws.root, 0)
finally:
    fixture.tearDown()
