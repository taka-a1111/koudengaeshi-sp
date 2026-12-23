# 本番に入れる entries/31 挨拶状（2026-12-23、先方の 16:36「挨拶状も実装お願い致します」）

- デザインは見本 aisatsu12。変わるのはスマホ（768px以下）だけ。PCは今の本文をそのまま残す
- 本番に入れるもの：body_31.txt（24,860字前後。上限は25,000字）。before_31.txt は 12/23 の本番の本文（切り戻し用。入れる前に編集画面の値と同じかを確かめる）
- 画像台帳に先に登録するもの：kg_aisatsu_main.jpg（sp/img/aisatsu-main-202612.jpg、契約ページの添付 60154950）、kg_housho_photo.jpg（sp/img/housho-photo.jpg、添付 60161112）。kg_washi.jpg は登録済み
- 入れ方・注意は ../honban_20261223b/README.md と同じ（headタグ欄は空、「お店ページの更新」は押さない、保存後に画面のエラー文と配信HTMLを見る）

## 作り方
1. build.py → body_31_full.txt（縮める前。57,102字。表示の基準）
2. aisatsu_sp.css（CSS）・sp_31.html（スマホ用の本文）・sp_31.js（組み立てと動き）→ shorten.py → body_31.txt
   - スマホ用の本文の `<u>…</u>` は、sp_31.js がその場で組み立てる印。見出し・説明・画像のリンクは、PC用の本文（.kgp-pc）から読む。PC用の本文を直すとスマホ側の見出し・画像も変わる
   - クラス名 k-… は shorten.py が2文字に縮める
   - 書体の候補の並びは短くした（実機では先頭の Noto Sans JP・Noto Serif JP が読み込まれる）
3. 点検：compare.py（full と1画素ずつ比べる）、cmpel.py（位置と文字の差）、rehearse.py（本番のHTMLに継いで表示）、act.py（ボタン・目次・備考・#付きURL）、menu.py（MENU の開閉）。公開後は verify_live.py 31・check_live.py 31・act.py live・menu.py live 31（公開前のHTMLを /tmp/p31.html に置く）

## 点検の結果（公開前）
- スマホ 320〜768 の9つの幅で full と画素の差0（備考を開いた状態は、撮影時のスライドの番号の違いだけ。ボタンを実際に押して番号と前後の切り替えを確認）。PC 1024・1280 は今の本番と画素の差0
- 横はみ出し0・画像切れ0・44px未満の押す所0・リンク切れ0・下部の空き30px・計測タグあり・MENU の開閉OK・JSエラー0
