"""網站流量統計（GoatCounter，編輯 2026-12-06 指定）。

只放在網站各頁；寄出的電子報不放（信箱會擋 script）。
電子報裡連到網站的連結會加 ?utm_campaign=<期別>&utm_source=newsletter，
在 GoatCounter 的 Campaigns 欄就分得出從電子報點進來的讀者；網站版電子報再把參數拿掉。

儀表板：https://<GOATCOUNTER_CODE>.goatcounter.com/
"""
import re

GOATCOUNTER_CODE = "cuesheetnews"
MARK = "data-goatcounter"
GC_SNIPPET = (f'<script {MARK}="https://{GOATCOUNTER_CODE}.goatcounter.com/count" '
              f'async src="//gc.zgo.at/count.js"></script>')

SITE_RE = r'href="(https://mesple\.github\.io/cuesheet/[^"?#]*)(?=["#])'  # 已帶參數的連結不動


def add_snippet(html):
    """在 </head> 前插入統計碼；已有就不重複加。"""
    if MARK in html or "</head>" not in html:
        return html
    return html.replace("</head>", GC_SNIPPET + "\n</head>", 1)


def tag_newsletter_links(html, issue):
    """電子報版：連到網站的連結加上電子報來源參數。"""
    return re.sub(SITE_RE, lambda m: f'href="{m.group(1)}?utm_campaign={issue}&amp;utm_source=newsletter', html)


def untag_newsletter_links(html):
    """網站版：拿掉電子報來源參數，免得網站上的點擊被算成電子報。"""
    return re.sub(r'\?utm_campaign=[^"&]*&amp;utm_source=newsletter', "", html)
