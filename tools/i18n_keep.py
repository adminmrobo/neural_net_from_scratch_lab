"""외국어판 전환 단추(i18n:switcher)와 hreflang 링크를 한국어 페이지에 다시 끼운다.
ahnboat_translations가 만든 덩어리를 tools/i18n/ 에 보관해 두고, 빌드할 때마다 같은 자리에 넣는다.
  python3 tools/i18n_keep.py save    # 지금 페이지에서 덩어리 보관
"""
import os, re, sys
PAGES = ["index.html", "ep02_learning_rate.html", "ep03_layers.html"]
D = os.path.join(os.path.dirname(__file__), "i18n")
SW = re.compile(r"<!-- i18n:switcher -->.*?<!-- /i18n:switcher -->", re.S)
ALT = re.compile(r'(<link rel="alternate" hreflang=[^\n]*)\n</head>')

def save():
    for p in PAGES:
        s = open(p, encoding="utf-8").read()
        sw, alt = SW.search(s), ALT.search(s)
        if sw: open(f"{D}/{p}.switch.txt", "w", encoding="utf-8").write(sw.group(0))
        if alt: open(f"{D}/{p}.alt.txt", "w", encoding="utf-8").write(alt.group(1))
        print(p, bool(sw), bool(alt))

def inject(p, s):
    f1, f2 = f"{D}/{p}.switch.txt", f"{D}/{p}.alt.txt"
    if os.path.exists(f1) and "<!-- i18n:switcher -->" not in s:
        s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + open(f1, encoding="utf-8").read(), 1)
    if os.path.exists(f2) and 'rel="alternate" hreflang' not in s:
        s = s.replace("\n</head>", "\n" + open(f2, encoding="utf-8").read() + "\n</head>", 1)
    return s

if __name__ == "__main__" and sys.argv[1:] == ["save"]:
    save()
