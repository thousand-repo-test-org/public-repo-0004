from src.svc_0004_06 import Rec_0004_06, Proc_0004_06, report_0004_06
def test_total_0004_06():
    assert Rec_0004_06(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0004_06():
    r = Rec_0004_06(2, "b", qty=2, price_cents=500)
    assert Proc_0004_06().discount(r, 10) >= 0
def test_report_0004_06():
    recs = [Rec_0004_06(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0004" in report_0004_06(recs)
