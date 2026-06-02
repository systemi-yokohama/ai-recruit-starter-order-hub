"""公開セルフチェック（基本フローのみ）。`pytest` で実行。隠しテストは別途・非開示。
これが通っても満点ではありません（障害復旧・バッチ跨ぎ・同時到着などは隠しテストで見ます）。"""
import os, sys, sqlite3, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ledger import Ledger
from models import Order, OrderLine
import batch as cbatch
import sender as csender
import reconciler as crecon


def _sys():
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    return Ledger(conn), csender.FakeRemote(tempfile.mkdtemp())

def _order(no):
    return Order(no, "CUST0001", "20260529", [OrderLine(line_no=1, item_code="ITEM00000001", qty=10, unit_price=500)])


def test_ingest_idempotent():
    ledger, _ = _sys()
    assert ledger.upsert_pending(_order("O1")) == "inserted"
    assert ledger.upsert_pending(_order("O1")) == "duplicate_same"

def test_build_deliver_reconcile():
    ledger, remote = _sys()
    ledger.upsert_pending(_order("O1"))
    r = cbatch.run_build(ledger, "B1")
    assert "O1" in r["newly_confirmed"] and r["file_text"] and r["file_hash"]
    assert csender.deliver(ledger, remote, "B1", r["file_text"], r["file_hash"]) == "sent"
    assert csender.deliver(ledger, remote, "B1", r["file_text"], r["file_hash"]) == "already_sent"
    res = crecon.reconcile(ledger, "B1", "O1        S0000\n")
    assert "O1" in res.confirmed


if __name__ == "__main__":
    for n, f in sorted(globals().items()):
        if n.startswith("test_") and callable(f):
            f(); print("ok", n)
    print("基本セルフチェック完了")
