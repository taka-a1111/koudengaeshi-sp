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

## 第2版（2026-12-15、ChatGPT と Gemini の指摘を反映）

- 見本: /sp/aisatsu2.html、/sp/noshi2.html（第1版は /sp/aisatsu.html、/sp/noshi.html に残す）
- kgs.css・kgs.js・body_*.html・build.py は第2版。第1版の控えは *_v1.*
- 変更: 本文16px・濃い文字、押す所は高さ44px以上、目次の小項目は「開く」で開閉、帯見出しの色を少し明るく（内側の白い線は高崎さんの希望で第1版から残す）、小見出しの左の線をやめて下線に、通信欄の枠は左線だけ、包装の順番の箱をなくした、374px以下ではかけ紙の種類を1列に、縦長の見本画像を小さく

## お支払い方法・お客様の声（12/15 追加）
- 見本：sp/oshiharai.html（entries/3）、sp/koe.html（/SHOP/rating_list.html）
- build_b.py：見本の生成、check_b.py：文章の照合と表示の点検、body_entries3.html：お支払い方法の本文
- kgr.css・kgr.js：お客様の声だけのデザイン。本番では head追記に入れる。クラス kg-rev は rating_list のURLのときだけ付く（スマホ幅だけ）
- 平均点は data-avg（ヘッダ＞お店ページ）、件数は一覧に出ている実数
- kgs.css に お支払い方法用の部品（一覧・注意事項の枠・見出しつきの手順）を足した
