from src.emailscheduler.models import ScheduledEmail

def test_id_is_uuid_like():
    e = ScheduledEmail.create(to="x@y", subject="s", body="b", at_str="2025-03-01 09:42", from_=None)
    assert "-" in e.id and len(e.id) > 10

def test_create_basic():
    e = ScheduledEmail.create(to="a@b", subject="s", body="b", at_str="2025-03-01 09:42", from_=None)
    assert e.id and e.to == "a@b" and e.subject == "s"
