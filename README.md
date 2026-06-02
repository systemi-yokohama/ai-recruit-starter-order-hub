# お題スターター：受発注ハブ（A1 / order-hub）

> 株式会社システムアイ「AI Recruit」のお題用スターターリポジトリです。
> このテンプレートから **「Use this template」で自分のリポジトリを作成**して取り組んでください。

## ルール（重要）
- **AIツールの利用は自由**です。むしろ使いこなしてください。
- 作業期間は **お題を受領した時点から7日間**（サーバ時刻で計測）。
- **こまめにコミット**してください（プロセスも評価対象です）。
- カルチャー面談で **設計判断を本人が説明**できることを前提にしています。

## やること
1. `CONTRACT.md`（インタフェース契約）を読む。
2. `poc/src/` のスケルトン（`models / ledger / batch / sender / reconciler`）を実装して契約の操作を満たす。
3. 要件定義・設計・README を添える（フォーマット自由）。
4. 提出はこのリポジトリのURLをエントリー画面に入力。

## ディレクトリ
```
poc/src/        実装（この構成・関数シグネチャは自動評価の接続点。名前は変えない）
  models.py     Order / OrderLine
  status.py     状態
  ledger.py     受注台帳（ingest / status）
  batch.py      バッチ確定（build）
  sender.py     配信（FakeRemote / deliver）
  reconciler.py 戻り突合（reconcile / requeue）
poc/tests/      任意の自己テスト
```

> 評価は `CONTRACT.md` の“バー”を**非開示の隠しテスト**で検証します。完璧な正解より、**スコープを切って根拠をもって仕上げる**ことを見ます。
