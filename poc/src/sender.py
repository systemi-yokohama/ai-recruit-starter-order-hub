"""配信。FakeRemote は CONTRACT の remote I/F を満たす差込先。deliver は exactly-once 配信＋障害復旧。"""


class FakeRemote:
    """評価側はこれを継承して『rename 直後に落ちる』障害も注入します（I/Fは厳守）。"""

    def __init__(self, root):
        self.root = root
        # TODO

    def put_temp(self, final_name, content):
        raise NotImplementedError("TODO")

    def verify_temp(self, temp_name, expected_hash):
        raise NotImplementedError("TODO")

    def rename_to_final(self, temp_name, final_name):
        raise NotImplementedError("TODO")

    def exists_final(self, final_name):
        raise NotImplementedError("TODO")


def deliver(ledger, remote, batch_id, text, file_hash):
    """戻り値: "sent" / "already_sent" / "recovered"
    契約バー: exactly-once・冪等・rename 後クラッシュからの復旧(recovered)。"""
    raise NotImplementedError("TODO: 実装してください")
