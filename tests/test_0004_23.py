from src.svc_0004_23 import Rec_0004_23, Proc_0004_23, report_0004_23
def test_total_0004_23():
    assert Rec_0004_23(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0004_23():
    r = Rec_0004_23(2, "b", qty=2, price_cents=500)
    assert Proc_0004_23().discount(r, 10) >= 0
def test_report_0004_23():
    recs = [Rec_0004_23(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0004" in report_0004_23(recs)
