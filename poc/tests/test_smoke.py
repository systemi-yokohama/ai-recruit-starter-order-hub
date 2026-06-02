"""任意の自己テスト置き場。隠しテストはこれとは別に当方で実行します。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))


def test_imports():
    import models, ledger, batch, sender, reconciler  # noqa: F401
