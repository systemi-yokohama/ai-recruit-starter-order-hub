"""受注台帳。SQLite接続を受け取り、受注の保存・状態管理を担う。
契約: ingest=upsert_pending / status=get_status。
build・deliver・reconcile から参照される内部状態(FILED/SENT/CONFIRMED等)もここで管理する想定。"""
from models import Order
from status import Status  # noqa: F401  (実装で利用)


class Ledger:
    def __init__(self, conn):
        self.conn = conn
        # TODO: スキーマ作成（orders / lines / バッチ割当 / 状態 など）

    def upsert_pending(self, order: Order) -> str:
        """受注を取り込む。戻り値: "inserted" / "duplicate_same" / "changed_after_confirm"。
        契約バー: 同時到着(並行ingest)でも1件・例外なし／確定後の変更は changed_after_confirm。"""
        raise NotImplementedError("TODO: 実装してください")

    def get_status(self, order_no: str):
        """受注番号の現在状態(Status)を返す。未知なら None。"""
        raise NotImplementedError("TODO: 実装してください")
