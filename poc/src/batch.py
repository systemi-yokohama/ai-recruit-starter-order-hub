"""バッチ確定（ファイル生成）。"""


def run_build(ledger, batch_id):
    """戻り値: {"newly_confirmed": [order_no...], "file_text": str, "file_hash": str}
    契約バー: 取りこぼしゼロ/二重計上ゼロ・冪等(再buildで二重に動かない)・固定長変換のサイレント破損禁止。"""
    raise NotImplementedError("TODO: 実装してください")
