"""戻りファイル突合。reconcile は当該バッチにスコープして confirmed/errored/unconfirmed を返す。"""
from dataclasses import dataclass, field
from typing import List


@dataclass
class ReconcileResult:
    confirmed: List[str] = field(default_factory=list)
    errored: List[str] = field(default_factory=list)
    unconfirmed: List[str] = field(default_factory=list)


def reconcile(ledger, batch_id, return_text) -> ReconcileResult:
    """戻り値: ReconcileResult(confirmed, errored, unconfirmed)
    契約バー: 当該バッチの FILED 受注だけに作用・戻りに現れない受注は unconfirmed へ隔離。"""
    raise NotImplementedError("TODO: 実装してください")


def requeue_for_retry(ledger, order_no) -> bool:
    """unconfirmed/errored の受注を再連携対象へ戻す。再連携可否を返す。"""
    raise NotImplementedError("TODO: 実装してください")
