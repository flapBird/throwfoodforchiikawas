# -*- coding: utf-8 -*-
"""Dump unique CJK chars + stray ASCII words from Japanese content for eyeballing."""
import re
import sys
import unicodedata

CJK = re.compile(r"[\u3400-\u4DBF\u4E00-\u9FFF\uF900-\uFAFF]")
# intentional English tokens in the JA copy (game terms / UI / brand)
ALLOWED_EN = set("""Throw Power Roblox Codes Shop Gift invalid already redeemed
RELEASE LAUNCH UPDATE1 UPDATE2 MILESTONE DISCORD SORRY Roblox GTM GA4 bauval
container Chiikawa Unofficial World GTM-TZ2WZL88 en ja xhtml urlset loc lastmod
changefreq hreflang x-default http https www site css js html png svg xml com
discord youtube YouTube TikTok iOS Android PC""".split())

def main():
    for f in sys.argv[1:]:
        text = open(f, encoding="utf-8").read()
        # unique CJK chars in codepoint order
        chars = sorted(set(CJK.findall(text)))
        print("=== %s : %d unique CJK chars ===" % (f, len(chars)))
        # print 30 per line with codepoint for anything unusual
        line = []
        for c in chars:
            line.append(c)
        print("".join(line))
        # stray english words outside tags/comments
        words = re.findall(r"[A-Za-z][A-Za-z']+", text)
        from collections import Counter
        cnt = Counter(w for w in words if w not in ALLOWED_EN and not w.isupper())
        if cnt:
            print("-- non-allowed ASCII words:", dict(cnt))

if __name__ == "__main__":
    main()
