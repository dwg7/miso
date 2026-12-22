# DECISIONS.md — 決定の台帳

hfu の決定を、1 決定 1 行で記録する。**詳しい内容は、元の場所に置いたままにして、ここからリンクする**(重複して書かない)。
決定を足すときは、決定者、日付、置き場所を書く。日付は、決定を hfu が述べた日(記録から分かる範囲)。

| # | 日付 | 決定 | 決定者 | 詳しい内容 |
|---|---|---|---|---|
| D-001 | 2026-10-27 | 当時の `dwg7/kcaim`(現 `dwg7/miso`)で、`main` への直接コミットと直接 push を許可した | hfu | AI のメモリに記録されていた。**D-008 で廃止**(メモリのファイルは削除した) |
| D-002 | 2026-11-07 | 呼び名を miso(旧称 kcaim)とする。移行は、遡らず、新しいものから塗り替える(新陳代謝) | hfu | `CONCEPT.md` の改訂履歴、`MIGRATION.md` の方針 |
| D-003 | 2026-11-07 | リポジトリを `dwg7/kcaim` から `dwg7/miso` に改名する | hfu | `MIGRATION.md` の「実施の記録」 |
| D-004 | 2026-11-28 | `examples/kcaim-scala.md` を完成させ、`examples/miso-scala.md` に改名する。他の例のファイル名は、新陳代謝により当面変えない | hfu | `MIGRATION.md` の移行表 #3、#4 |
| D-005 | 2026-11-30 | 公開範囲は、インスタンス単位で 1 つ宣言する(オブジェクトごとの `classification` は採らない) | hfu | `CONCEPT.md` §2.4、§12-1、`FORMAT.md` §7 |
| D-006 | 2026-11-30 | `volatile` は改名せず、欄(`status` / `result`)で区別する | hfu | `CONCEPT.md` §5.1 |
| D-007 | 2026-11-30 | `CONCEPT.md` 自身を miso のインスタンスとして書くことは、当面行わない | hfu | `CONCEPT-REVISION-PROPOSAL.md` の「決定」 |
| D-008 | 2026-12-23 | AI の作業の決まりを、リポジトリに置く(`AGENTS.md`、CI)。AI は `main` に直接 push せず、PR で提案し、hfu がマージする。CI は警告でも止める(`--strict`) | hfu(PR #2 のマージ) | `AGENTS.md`、`AI-RULES-REVIEW.md`。ブランチ保護(ルールセット)は、まだ設定していない(同文書 §7) |
