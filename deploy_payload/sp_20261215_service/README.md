# サービス説明ページ改装（スマホ） 見本 2026-12-15

契約: https://crowdworks.jp/contracts/65381651 （税込44,000円、納品予定 2027-01-29）
状態: 見本のみ。本番には入れていない。先方の了承前に本番へ入れない。

- 見本: /sp/aisatsu.html（entries/31 挨拶状）、/sp/noshi.html（entries/29 のし・包装紙）
- kgs.css: 共通デザイン。スマホは html.kg-free #Journal .kgs の中だけ。PC幅は今の見た目を保つための最小限のみ
- kgs.js: ページ名を全角スペースの所で2行に分ける（スマホのみ）
- body_entries31.html / body_entries29.html: フリーページの本文
- build.py: 本番の生HTML（e31.html, e29.html）から見本を作る。計測タグと外部レコメンドは外す
- check.py: 今の本文と見本の文章・画像・リンクの突き合わせ

本番に入れるとき: kgs.css と kgs.js は head追記の末尾に {literal} で囲んで入れ、本文は各フリーページに入れる。
