"""2편·3편 만들기 — 1편 틀(tools/page.html)의 모양·등장인물·애니메이션 틀·지식 색인 자리를 가져다 쓴다.

순서 (저장소 맨 위 폴더에서)
  python3 tools/experiment.py; python3 tools/experiment2.py; python3 tools/experiment3.py
  python3 tools/build.py        # 1편 index.html
  python3 tools/build_eps.py    # 2편 ep02_learning_rate.html, 3편 ep03_layers.html
"""
import json, os, re, sys
sys.path.insert(0, "tools")
from i18n_keep import inject

base = open("tools/page.html", encoding="utf-8").read()
CSS = base[base.index("<style>\n") + 8: base.index("\n</style>")]
PX = base[base.index("<!-- px-fix v1 -->"): base.index("<!-- /px-fix -->") + len("<!-- /px-fix -->")]
CAST = base[base.index('<section id="cast">'): base.index("</section>", base.index('<section id="cast">')) + 10]
ANIM = base[base.index('<section id="anim">'): base.index("</section>", base.index('<section id="anim">')) + 10]
k0 = base.index('<section class="kgx kgx-sec" id="kg">')
KGSEC = base[k0: base.index("</section>", base.index('id="export"')) + 10]
LIB = open("tools/lib.js", encoding="utf-8").read()
SPR = json.load(open("data/sprites.json", encoding="utf-8"))
KEEP = ["neutral", "happy", "point", "surprise", "think", "cheer", "wink", "sparkle", "fly_neutral", "fly_think", "fly_surprise", "fly_point",
        "fly_proud", "fly_happy", "jup_neutral", "jup_point", "jup_proud", "jup_sparkle", "jup_sweat", "jup_happy", "jup_think",
        "doc_neutral", "doc_point", "doc_proud", "f_haru", "f_fly", "f_jup", "f_doc"]
SPR = {k: SPR[k] for k in KEEP if k in SPR}
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
URL = "https://adminmrobo.github.io/neural_net_from_scratch_lab/"
DATE = "2026-12-10"
REFS = {
    "rumelhart1986": {"id": "rumelhart1986", "type": "article-journal", "title": "Learning representations by back-propagating errors",
                      "author": [{"family": "Rumelhart", "given": "David E."}, {"family": "Hinton", "given": "Geoffrey E."}, {"family": "Williams", "given": "Ronald J."}],
                      "container-title": "Nature", "volume": "323", "issue": "6088", "page": "533-536", "issued": {"date-parts": [[1986]]}, "DOI": "10.1038/323533a0", "lab": {"verified": "doi"}},
    "bengio2012": {"id": "bengio2012", "type": "article", "title": "Practical recommendations for gradient-based training of deep architectures",
                   "author": [{"family": "Bengio", "given": "Yoshua"}], "issued": {"date-parts": [[2012]]}, "URL": "https://arxiv.org/abs/1206.5533", "lab": {"verified": "arxiv"}},
    "glorot2010": {"id": "glorot2010", "type": "paper-conference", "title": "Understanding the difficulty of training deep feedforward neural networks",
                   "author": [{"family": "Glorot", "given": "Xavier"}, {"family": "Bengio", "given": "Yoshua"}], "container-title": "Proceedings of AISTATS 2010",
                   "page": "249-256", "issued": {"date-parts": [[2010]]}, "URL": "https://proceedings.mlr.press/v9/glorot10a.html", "lab": {"verified": "proceedings"}},
}


def kg_blocks(page, num, title, nodes, edges, refs, file):
    N = [{"id": i, "type": t, "label": {"ko": ko, "en": en}, "page": page, "anchor": a, "level": lv, "status": "known", "confidence": "high",
          "coverage": "explained" if lv < 3 else "mentioned", "domain": ["ai", "dl"], "match": [], "definition": {"ko": d}}
         for i, t, ko, en, a, d, lv in nodes]
    raw = {"version": "1.0", "page": page, "nodes": N,
           "edges": [{"s": s, "p": "lab:" + p, "o": o, "anchor": next(n["anchor"] for n in N if n["id"] == s), "confidence": "high"} for s, p, o in edges]}
    ctx = {"@vocab": "urn:lab:", "lab": "urn:lab:", "skos": "http://www.w3.org/2004/02/skos/core#", "schema": "https://schema.org/",
           "dct": "http://purl.org/dc/terms/", "prov": "http://www.w3.org/ns/prov#", "rdfs": "http://www.w3.org/2000/01/rdf-schema#"}
    g = [{"@id": f"urn:lab:page/nnfs-{num}", "@type": ["schema:LearningResource", "schema:WebPage"], "schema:name": title, "schema:dateCreated": DATE,
          "schema:version": "1.0", "dct:isPartOf": "신경망을 처음부터", "schema:about": [{"@id": n["id"]} for n in N[:8]], "schema:educationalLevel": "입문",
          "dct:source": [{"@id": "urn:lab:work/" + r} for r in refs]}]
    for n in N:
        e = {"@id": n["id"], "@type": ["lab:" + n["type"], "skos:Concept"],
             "skos:prefLabel": [{"@value": n["label"]["ko"], "@language": "ko"}, {"@value": n["label"]["en"], "@language": "en"}],
             "skos:definition": [{"@value": n["definition"]["ko"], "@language": "ko"}], "lab:level": n["level"], "lab:page": page, "lab:anchor": n["anchor"]}
        for s, p, o in edges:
            if s == n["id"]:
                e.setdefault("lab:" + p, []).append({"@id": o})
        g.append(e)
    meta = {"title": title, "number": num, "series": "신경망을 처음부터", "date": DATE, "version": "1.0",
            "creator": [{"name": "안상선", "role": "author"}], "contributor": [{"name": "AI 보조 제작", "role": "assistant"}],
            "about": [n["id"] for n in N[:6]], "basedOn": [], "educationalLevel": "입문", "license": "CC BY-NC 4.0", "url": URL + file,
            "registry": "KG_00_registry 0.3", "seeAlso": URL, "suggestedCitation": f"안상선 (2026). {title}. 신경망을 처음부터, v1.0. {URL + file}"}
    return "\n".join([f'<script type="application/json" id="kg-raw">{dump(raw)}</script>',
                      f'<script type="application/ld+json" id="kg-ld">{dump({"@context": ctx, "@graph": g})}</script>',
                      f'<script type="application/json" id="refs-csl">{dump([REFS[r] for r in refs])}</script>',
                      f'<script type="application/json" id="page-meta">{dump(meta)}</script>'])


def build(tpl, out, data, extra, kg):
    s = open(tpl, encoding="utf-8").read()
    rep = {"__CSS__": CSS, "__PXFIX__": PX, "__CAST__": CAST, "__ANIM__": ANIM, "__KGSEC__": KGSEC, "__LIB__": LIB,
           "__DATA__": dump(data), "__SPRITES__": dump(SPR), "__KGDATA__": kg}
    rep.update(extra)
    for k, v in rep.items():
        assert k in s, (tpl, k)
        s = s.replace(k, v)
    left = re.findall(r"__[A-Z0-9]+__", s)
    assert not left, left
    s = inject(out, s)
    open(out, "w", encoding="utf-8").write(s)
    print(out, len(s.encode()), "bytes")


run1 = json.load(open("data/run.json", encoding="utf-8"))
inits8 = [run1["inits"][f"8_{sd}"] for sd in (0, 1, 2)]

# ---------------- 2편 ----------------
r2 = json.load(open("data/run2.json", encoding="utf-8"))
r2["jumps"] = r2.pop("jumps20")
nodes2 = [
    ("lab:concept/learning-rate", "Concept", "학습률(보폭)", "Learning rate", "#s1", "기울기에 곱해 한 걸음의 크기를 정하는 숫자 η.", 2),
    ("lab:method/gradient-descent", "Method", "경사하강", "Gradient descent", "#s1", "새 연결 = 옛 연결 − 보폭 × 기울기를 되풀이해 오차를 줄인다.", 2),
    ("lab:concept/slow-convergence", "Concept", "느린 수렴", "Slow convergence", "#s2", "보폭이 작으면 방향은 맞지만 같은 수준까지 걸음이 많이 든다(0.05는 1보다 약 20배).", 2),
    ("lab:concept/divergence", "Concept", "발산·진동", "Divergence / oscillation", "#s3", "보폭이 너무 크면 골짜기를 건너뛰며 연결 숫자가 크게 오간다.", 2),
    ("lab:concept/saturation", "Concept", "포화(꽉 참)", "Saturation", "#s3", "tanh 값이 ±1에 붙은 상태. 기울기 1 − h²가 0에 가까워진다.", 2),
    ("lab:concept/vanishing-gradient", "Concept", "기울기 소실", "Vanishing gradient", "#s3", "포화된 뉴런을 지나며 거꾸로 나눠 받는 몫이 0이 되어 학습이 멈춘다.", 2),
    ("lab:method/lr-sweep", "Method", "학습률 훑어보기", "Learning-rate sweep", "#s4", "0.01, 0.1, 1, 10처럼 10배씩 훑고 좋은 범위를 촘촘히 다시 본다.", 2),
    ("lab:metric/mean-abs-error", "Metric", "평균 오차", "Mean absolute error", "#dash", "점 4개의 |예측 − 정답| 평균. 코드의 print 줄.", 2),
    ("lab:metric/steps-to-threshold", "Metric", "0.05 도달 걸음 수", "Steps to threshold", "#s2", "평균 오차가 처음 0.05 아래로 내려가는 걸음 수.", 2),
    ("lab:simulation/lr-race", "Simulation", "보폭 경주 대시보드", "Learning-rate race", "#dash", "세 보폭을 같은 출발점에서 동시에 학습시켜 비교한다.", 2),
    ("lab:limitation/cliff", "Limitation", "학습률 절벽", "Learning-rate cliff", "#duel", "\"클수록 빠르다\"는 경계 앞까지만 성립. 시드 0에서는 5와 8 사이.", 2),
    ("lab:question/cliff-position", "Question", "절벽 위치는 무엇이 정하나?", "What sets the cliff?", "#s4", "출발점·모델 크기·데이터에 따라 절벽이 어떻게 움직이는지는 이 페이지에서 일부만 보였다.", 3),
]
edges2 = [("lab:concept/learning-rate", "partOf", "lab:method/gradient-descent"), ("lab:concept/learning-rate", "causes", "lab:concept/slow-convergence"),
          ("lab:concept/learning-rate", "causes", "lab:concept/divergence"), ("lab:concept/divergence", "causes", "lab:concept/saturation"),
          ("lab:concept/saturation", "causes", "lab:concept/vanishing-gradient"), ("lab:method/lr-sweep", "addresses", "lab:concept/learning-rate"),
          ("lab:concept/slow-convergence", "measuredBy", "lab:metric/steps-to-threshold"), ("lab:method/gradient-descent", "evaluatedBy", "lab:metric/mean-abs-error"),
          ("lab:method/gradient-descent", "demonstratedBy", "lab:simulation/lr-race"), ("lab:concept/learning-rate", "hasLimitation", "lab:limitation/cliff"),
          ("lab:limitation/cliff", "raises", "lab:question/cliff-position")]
T2 = "신경망을 처음부터 2편 — 보폭(학습률): 너무 작게, 알맞게, 너무 크게"
pct = lambda v: f"{round(v * 100)}%"
build("tools/ep02.html", "ep02_learning_rate.html", {"inits": inits8, "r": r2},
      {"__E005__": f"{r2['0.05']['print'][4][1]:.3f}", "__E1__": f"{r2['1']['print'][4][1]:.3f}", "__E20__": f"{r2['20']['print'][4][1]:.2f}",
       "__SAT20__": pct(r2["20"]["sat"]), "__SAT1__": pct(r2["1"]["sat"])},
      kg_blocks("ep02_learning_rate", "02", T2, nodes2, edges2, ["rumelhart1986", "bengio2012"], "ep02_learning_rate.html"))

# ---------------- 3편 ----------------
if os.path.exists("tools/ep03.html"):
    r3 = json.load(open("data/run3.json", encoding="utf-8"))
    pre = r3["presets"]
    d3 = {"inits": {k: v["init"] for k, v in pre.items()}, "res": {k: {kk: v[kk] for kk in ("print", "final", "first", "ok", "err", "params")} for k, v in pre.items()},
          "p0": r3["p0"]}
    nodes3 = [
        ("lab:concept/layer", "Concept", "층(Layer) 부품", "Layer object", "#s1", "연결 표 W·편향 b를 갖고 앞으로·뒤로 계산을 스스로 하는 부품.", 2),
        ("lab:method/forward-layer", "Method", "층의 앞으로 계산", "Layer forward", "#s2", "입력 x를 기억해 두고 a = tanh(x·W + b)를 내보낸다.", 2),
        ("lab:method/backward-layer", "Method", "층의 뒤로 계산", "Layer backward", "#s3", "받은 몫 × (1 − a²) → 앞 층에 넘길 몫(back)을 먼저 구하고 → 자기 W·b를 고친다.", 2),
        ("lab:concept/chain", "Concept", "층 잇기", "Layer chaining", "#s4", "앞으로는 차례대로, 뒤로는 거꾸로(reversed) 층을 지나간다.", 2),
        ("lab:concept/architecture", "Concept", "신경망 모양(sizes)", "Architecture", "#s4", "sizes = [2, 8, 1]처럼 층마다 뉴런 수를 적은 목록.", 2),
        ("lab:concept/encapsulation", "Concept", "부품화", "Encapsulation", "#s1", "같은 일을 하는 코드를 한 번만 쓰고 여러 번 꺼내 쓰기.", 2),
        ("lab:metric/param-count", "Metric", "연결·편향 개수", "Parameter count", "#dash", "[2,8,1]은 33개, [2,8,8,1]은 105개.", 2),
        ("lab:metric/mean-abs-error", "Metric", "평균 오차", "Mean absolute error", "#dash", "점 4개의 |예측 − 정답| 평균.", 2),
        ("lab:simulation/layer-builder", "Simulation", "층 쌓기 대시보드", "Layer builder", "#dash", "층 모양·시드·보폭을 골라 브라우저에서 학습시킨다.", 2),
        ("lab:limitation/deeper-not-always", "Limitation", "깊다고 늘 빠르지 않음", "Deeper is not always faster", "#duel", "[2,8,8,1]은 시드 0·2에서 빨랐지만 시드 1에서는 2000걸음 안에 0.05 아래로 못 갔다.", 2),
        ("lab:question/softmax", "Question", "출력이 여러 개라면?", "Multiple outputs?", "#sum", "점을 세 무리 이상으로 나누려면 출력을 어떻게 바꿔야 할까 — 4편 소프트맥스.", 3),
    ]
    edges3 = [("lab:concept/layer", "hasPart", "lab:method/forward-layer"), ("lab:concept/layer", "hasPart", "lab:method/backward-layer"),
              ("lab:concept/encapsulation", "motivates", "lab:concept/layer"), ("lab:concept/chain", "uses", "lab:concept/layer"),
              ("lab:concept/architecture", "configures", "lab:concept/chain"), ("lab:concept/architecture", "measuredBy", "lab:metric/param-count"),
              ("lab:concept/chain", "evaluatedBy", "lab:metric/mean-abs-error"), ("lab:concept/chain", "demonstratedBy", "lab:simulation/layer-builder"),
              ("lab:concept/architecture", "hasLimitation", "lab:limitation/deeper-not-always"), ("lab:concept/architecture", "raises", "lab:question/softmax")]
    T3 = "신경망을 처음부터 3편 — 층을 부품으로 쌓기 (Layer 클래스)"
    a, b = pre["2-8-1_0"], pre["2-8-8-1_0"]
    build("tools/ep03.html", "ep03_layers.html", d3,
          {"__F281__": str(a["first"]), "__F2881__": str(b["first"])},
          kg_blocks("ep03_layers", "03", T3, nodes3, edges3, ["rumelhart1986", "glorot2010"], "ep03_layers.html"))
