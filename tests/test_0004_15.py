from src.svc_0004_15 import Rec_0004_15, Proc_0004_15, report_0004_15
def test_total_0004_15():
    assert Rec_0004_15(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0004_15():
    r = Rec_0004_15(2, "b", qty=2, price_cents=500)
    assert Proc_0004_15().discount(r, 10) >= 0
def test_report_0004_15():
    recs = [Rec_0004_15(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0004" in report_0004_15(recs)
