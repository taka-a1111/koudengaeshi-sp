# 本番に入れる entries/3 お支払い方法・entries/36 手提げ袋・entries/7 キャッシュバック（2026-12-24 に先に作った材料。まだ本番に入れていない）

- 先方の公開のOKと、高崎さんの了承を待つ。修正の指示が来たページは、見本を直してから作り直す
- 3：見本 oshiharai9 → body_3.txt（20,847字、SHA-256 5d5c49f4f4077531…）／36：tesage10 → body_36.txt（13,258字、86ab6f23fbde9cfd…）／7：cashback11 → body_7.txt（21,694字、8f185c12444cad52…）。3ページともPC用に今の本文を .kgp-pc に残し、スマホ用の本文を足す
- 画像台帳に先に登録するもの：img/ の11点（kg_pay_*.jpg 8点＝3、kg_tesage_bag.jpg＝36、kg_cashback_kansha.jpg・kg_cashback_table.jpg＝7）。背景の kg_washi.jpg は登録済み。登録直後は404・不一致になることがあるので、何度も開いて安定してから本文を入れる
- kg_cashback_table.jpg（1440×1020）と、そこから切り出した kg_pay_cashback.jpg は、支給画像 60243331 を画面から取り込んだもの。公開の前に、添付の原本と大きさを比べる
- before_3・36・7.txt は 12/24 の本番の本文（切り戻し用）。書く前に、編集画面の本文がこれと同じかを確かめる
- 入れ方・注意は ../honban_20261224/README.md と同じ（headタグ欄は空、「お店ページの更新」は押さない、保存されるのは form1 の欄だけ）

## 作り方と点検
1. python3 build.py 3 36 7 → body_N_full.txt 2. python3 shorten.py 3 36 7 → body_N.txt 3. compare.py N・rehearse.py 3 36 7・act.py reh・menu.py reh 3 36 7。公開後は verify_live.py・check_live.py・act.py live・menu.py live（公開前のHTMLは /tmp/pN.html、公開前の画面は /tmp/reh25）
- 結果（公開前）：縮める前とスマホ9幅で画素の差0、PC 1280 は今の本番と画素の差0・文章も同じ。横はみ出し0・画像切れ0・44px未満0・下部の空き30px・計測タグあり・JSエラー0・目次と「ページトップへ」・# つきリンク・MENU OK
- 気をつけた点：CSS の中の ✓ は文字を置き換えられない（&#10003; のまま出る）ので、li の data-c に入れて出す。見本の画像の指定が img/… の短い書き方だと差し替えから漏れるので、build.py で残っていないかを必ず見る
- 一覧ページ（categories/1242・1250）では元の本文に戻る指定を入れてある（../honban_20261224b）。公開後は一覧2ページも最後までスクロールして見る
