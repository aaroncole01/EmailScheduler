from src.emailscheduler.models import ScheduledEmail

def test_create_basic():
    e = ScheduledEmail.create(to="a@b", subject="s", body="b", at_str="2025-03-01 09:42", from_=None)
    assert e.id and e.to == "a@b" and e.subject == "s"
