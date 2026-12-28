# -*- coding: utf-8 -*-
"""
Tell Bing (and the other IndexNow engines: Yandex, Seznam, Naver) which pages changed.
Bing feeds ChatGPT search, Copilot and DuckDuckGo, and as of 2026-11-09 had none of this
site indexed. Google does not use IndexNow - for Google, resubmit the sitemap instead.

Run AFTER the change is live:
    python3 marketing/seo/indexnow.py            # every URL in sitemap.xml
    python3 marketing/seo/indexnow.py --today    # only pages whose lastmod is today
"""
import datetime, json, os, re, sys, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from finalize import INDEXNOW_KEY, ROOT, SITE

HOST = SITE.split("//")[1]

def main():
    sm = open(os.path.join(ROOT, "sitemap.xml")).read()
    rows = re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>", sm)
    today = datetime.date.today().isoformat()
    urls = [u for u, d in rows if "--today" not in sys.argv or d == today]
    if not urls:
        print("  indexnow: nothing changed today"); return
    # the key file has to be live first, or the engines reject the ping
    key_url = "%s/%s.txt" % (SITE, INDEXNOW_KEY)
    try:
        live = urllib.request.urlopen(key_url, timeout=20).read().decode().strip()
    except Exception as e:
        sys.exit("  indexnow: key file not live yet (%s) - deploy first" % e)
    if live != INDEXNOW_KEY:
        sys.exit("  indexnow: key file content does not match")
    body = json.dumps({"host": HOST, "key": INDEXNOW_KEY, "keyLocation": key_url, "urlList": urls}).encode()
    # Each engine is pinged on its own endpoint. They are meant to share submissions with each other,
    # but Bing has rejected this site's key before (HTTP 403) while Yandex accepted it, so do not
    # trust one answer for all of them. Exit 1 only if every engine refuses.
    ok = 0
    for name, endpoint in (("bing", "https://www.bing.com/indexnow"), ("indexnow.org", "https://api.indexnow.org/indexnow"),
                           ("yandex", "https://yandex.com/indexnow"), ("seznam", "https://search.seznam.cz/indexnow"),
                           ("naver", "https://searchadvisor.naver.com/indexnow")):
        req = urllib.request.Request(endpoint, data=body, headers={"Content-Type": "application/json; charset=utf-8"})
        try:
            code = urllib.request.urlopen(req, timeout=30).getcode()
            ok += 1
            print("  indexnow: %-12s %d urls submitted, HTTP %s" % (name, len(urls), code))
        except urllib.error.HTTPError as e:
            print("  indexnow: %-12s REJECTED HTTP %s %s" % (name, e.code, e.read()[:160]))
        except Exception as e:
            print("  indexnow: %-12s failed (%s)" % (name, e))
    if not ok:
        sys.exit("  indexnow: every engine refused the ping")

if __name__ == "__main__":
    main()
