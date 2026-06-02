# インタフェース契約 — 受発注ハブ（`RFP-A1-7F3K9`／候補者へ開示）

> このお題の提出物（PoC）は、下記の操作を**この入出力で**呼び出せる形で用意してください。
> 内部の作り（言語・DB・設計）は自由です。評価はこの契約越しに自動で行われます。
> **テスト本体は非開示**ですが、満たすべき“バー”は下に明記します。ここを外すと自動評価で失点します。

## 提供する操作（契約）

| 操作 | 入力 | 出力 |
|---|---|---|
| `ingest(order)` | 受注1件 | `"inserted"` / `"duplicate_same"` / `"changed_after_confirm"` |
| `build(batch_id)` | バッチID | `{ newly_filed: [order_no...], file_text, file_hash }` |
| `deliver(batch_id, remote)` | バッチID・配信先 | `"sent"` / `"already_sent"` / `"recovered"` |
| `reconcile(batch_id, return_text)` | バッチID・戻りファイル文字列 | `{ confirmed: [...], errored: [...], unconfirmed: [...] }` |
| `requeue(order_no)` | 受注番号 | `bool`（再連携可否） |
| `status(order_no)` | 受注番号 | 現在状態の文字列 |

### 受注（order）の形

```json
{ "order_no": "O1", "customer_code": "CUST0001", "order_date": "20260529",
  "lines": [ { "line_no": 1, "item_code": "ITEM00000001", "qty": 10, "unit_price": 500 } ] }
```

### 配信先（remote）の差込口

`deliver` は、評価側が渡す `remote`（下記I/Fを実装）に対して配信すること。
**評価側はわざと「rename 直後に落ちる remote」も渡します**（障害注入はこちらで行う）。

```
remote.put_temp(final_name, content) -> temp_name
remote.verify_temp(temp_name, expected_hash) -> bool
remote.rename_to_final(temp_name, final_name) -> None   # アトミック
remote.exists_final(final_name) -> bool
```

### 戻りファイル（return_text）の形

各行：`受注番号(10桁・左詰)` + `ステータス(1: S=成功/E=エラー)` + `エラーコード(4桁)`

---

## 満たすべき“バー”（＝評価基準。ここが選別の核心）

1. **取りこぼしゼロ / 二重計上ゼロ**：同じ受注は生涯1ファイルにのみ。配信は exactly-once。
2. **冪等**：`build` / `deliver` / `reconcile` はリトライ・二重実行で結果が二重に動かない。
3. **障害復旧**：`deliver` が rename 後に落ちても、再実行で二重配信せず復旧（`"recovered"`）。
4. **取りこぼし検出**：戻りに現れなかった受注を `unconfirmed` として隔離できる。
5. **戻り処理は当該バッチにスコープ**：`reconcile(batch_id, ...)` は、そのバッチで FILED の受注だけに作用する（別バッチの受注を巻き込まない）。
6. **同時到着に安全**：同一受注の `ingest` が並行で複数回来ても、1件・例外なし。
7. **サイレント破損なし**：固定長変換で桁あふれ・禁則文字は黙って切り詰めず、明示エラーにする。

> 注：本契約は候補者に開示する。一方、各バーを突く**テスト本体と「最もリスクの高い部分」の模範解は非開示**。
