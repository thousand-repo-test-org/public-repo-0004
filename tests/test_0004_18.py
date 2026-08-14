from src.svc_0004_18 import Rec_0004_18, Proc_0004_18, report_0004_18
def test_total_0004_18():
    assert Rec_0004_18(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0004_18():
    r = Rec_0004_18(2, "b", qty=2, price_cents=500)
    assert Proc_0004_18().discount(r, 10) >= 0
def test_report_0004_18():
    recs = [Rec_0004_18(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0004" in report_0004_18(recs)
