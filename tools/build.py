"""index.html 만들기 — 틀(tools/page.html)에 실험 기록·캐릭터 그림·지식 색인을 넣는다.

순서 (저장소 맨 위 폴더에서)
  1) python3 tools/experiment.py   # data/run.json (NumPy, 시드 0 · 대결 점 시드 42)
  2) python3 tools/build.py        # index.html
캐릭터 그림 data/sprites.json 은 캐릭터 팩 fruitfly-lab-expressions 에서 가져온 것이다.
"""
import json

run = json.load(open("data/run.json", encoding="utf-8"))
sprites = json.load(open("data/sprites.json", encoding="utf-8"))
KEEP = ["neutral", "happy", "point", "surprise", "think", "cheer", "wink", "sparkle",
        "fly_neutral", "fly_think", "fly_surprise", "fly_point", "fly_proud", "fly_happy",
        "jup_neutral", "jup_point", "jup_proud", "jup_sparkle", "jup_sweat", "jup_happy", "jup_think",
        "doc_neutral", "doc_point", "doc_proud", "f_haru", "f_fly", "f_jup", "f_doc"]
sprites = {k: sprites[k] for k in KEEP if k in sprites}
# 페이지에 필요한 것만: 출발점(H×시드), 결과 확인용 값, 대결 점
page_run = {k: run[k] for k in ("inits", "duel", "mid")}
page_run["inits"] = {k: v for k, v in run["inits"].items()}

PAGE = "index"
URL = "https://adminmrobo.github.io/neural_net_from_scratch_lab/"
TITLE = "신경망을 처음부터 1편 — 코드 15줄로 만드는 첫 신경망 (XOR)"
DATE = "2026-12-10"


def node(i, t, ko, en, anchor, d, dom=("ai", "dl"), level=2, cov="explained"):
    return {"id": i, "type": t, "label": {"ko": ko, "en": en}, "page": PAGE, "anchor": anchor, "level": level,
            "status": "known", "confidence": "high", "coverage": cov, "domain": list(dom), "match": [],
            "definition": {"ko": d}}


N = [
    node("lab:dataset/xor-4", "Dataset", "XOR 점 4개", "XOR four points", "#s1", "두 입력이 다를 때만 정답 1인 점 (0,0)·(0,1)·(1,0)·(1,1). 설명용 예시."),
    node("lab:method/perceptron", "Method", "퍼셉트론", "Perceptron", "#s1", "곱해 더한 점수가 문턱을 넘으면 1을 내는 뉴런 하나. 판에 곧은 선 하나를 긋는다."),
    node("lab:concept/hidden-layer", "Concept", "숨은 층(은닉층)", "Hidden layer", "#s1", "입력과 출력 사이의 뉴런들. 각자 선을 긋고 출력이 합쳐 판을 접는다. 이 페이지에서는 8개."),
    node("lab:method/forward-propagation", "Method", "순전파(앞으로 계산)", "Forward propagation", "#s2", "입력에서 출력 쪽으로 곱하고 더하고 tanh·시그모이드로 누르는 계산."),
    node("lab:concept/tanh", "Concept", "tanh", "Hyperbolic tangent", "#s2", "어떤 수든 −1~1로 누르는 활성화 함수. 기울기는 1 − h²."),
    node("lab:concept/sigmoid", "Concept", "시그모이드", "Sigmoid", "#s2", "1 / (1 + e^(−z)). 점수를 0~1 확률로 바꾼다. z = 0이면 0.5."),
    node("lab:concept/weights", "Concept", "가중치(연결 숫자)", "Weights", "#s2", "뉴런 사이 연결마다 곱하는 숫자. 이 신경망은 24개 + 편향 9개."),
    node("lab:concept/output-error", "Concept", "출력 오차", "Output error", "#s3", "예측에서 정답을 뺀 값을 점 개수로 나눈 d2. 플러스면 너무 높게 부른 것."),
    node("lab:method/backpropagation", "Method", "역전파(거꾸로 나누기)", "Backpropagation", "#s3", "출력 오차를 연결을 따라 거꾸로 보내 숨은 뉴런마다 몫 d1 = d2 × 연결 × (1 − h²)를 구한다."),
    node("lab:method/gradient-descent", "Method", "경사하강", "Gradient descent", "#s4", "기울기의 반대 방향으로 연결 숫자를 조금씩 옮겨 오차를 줄인다."),
    node("lab:concept/learning-rate", "Concept", "학습률(보폭)", "Learning rate", "#s4", "한 걸음의 크기. 이 코드에서는 1. 너무 크면 튀어 나가고 너무 작으면 느리다."),
    node("lab:metric/mean-abs-error", "Metric", "평균 오차", "Mean absolute error", "#dash", "점 4개의 |예측 − 정답| 평균. 대시보드의 오차 곡선."),
    node("lab:metric/new-point-accuracy", "Metric", "새 점 정확도", "Accuracy on unseen points", "#duel", "학습에 쓰지 않은 새 점 200개를 맞힌 비율."),
    node("lab:simulation/dashboard", "Simulation", "학습 대시보드", "Training dashboard", "#dash", "보폭·숨은 뉴런 수·시드를 바꿔 브라우저에서 같은 계산을 다시 돌린다."),
    node("lab:limitation/overconfident-extrapolation", "Limitation", "배우지 않은 곳의 근거 없는 자신감", "Overconfident extrapolation", "#dash",
         f"정답이 정해지지 않은 (0.5, 0.5)에도 {run['mid']:.3f}처럼 한쪽으로 자신 있게 답한다."),
    node("lab:limitation/linear-separability", "Limitation", "곧은 선 하나의 한계", "Linear separability limit", "#s1", "곧은 선 하나로는 XOR 점 4개 중 최고 3개만 맞힌다."),
    node("lab:question/why-lr-1", "Question", "보폭은 왜 1이었을까?", "Why learning rate 1?", "#s4", "보폭을 바꾸면 무엇이 달라지나 — 2편에서 다룬다.", level=3, cov="mentioned"),
    node("lab:question/what-hidden-learn", "Question", "숨은 뉴런 8개는 각각 무엇을 맡았나?", "What do the hidden units learn?", "#s2", "학습 뒤 각 숨은 뉴런이 긋는 선은 사람이 정하지 않는다. 뉴런마다 어떤 선인지는 열린 질문.", level=3, cov="mentioned"),
]
E = [
    ("lab:method/perceptron", "hasLimitation", "lab:limitation/linear-separability"),
    ("lab:limitation/linear-separability", "addressedBy", "lab:concept/hidden-layer"),
    ("lab:method/perceptron", "evaluatedOn", "lab:dataset/xor-4"),
    ("lab:concept/hidden-layer", "partOf", "lab:method/forward-propagation"),
    ("lab:concept/tanh", "partOf", "lab:method/forward-propagation"),
    ("lab:concept/sigmoid", "partOf", "lab:method/forward-propagation"),
    ("lab:concept/weights", "partOf", "lab:method/forward-propagation"),
    ("lab:method/forward-propagation", "prerequisiteOf", "lab:concept/output-error"),
    ("lab:concept/output-error", "prerequisiteOf", "lab:method/backpropagation"),
    ("lab:method/backpropagation", "prerequisiteOf", "lab:method/gradient-descent"),
    ("lab:concept/learning-rate", "partOf", "lab:method/gradient-descent"),
    ("lab:method/gradient-descent", "evaluatedBy", "lab:metric/mean-abs-error"),
    ("lab:method/gradient-descent", "demonstratedBy", "lab:simulation/dashboard"),
    ("lab:method/backpropagation", "hasLimitation", "lab:limitation/overconfident-extrapolation"),
    ("lab:limitation/overconfident-extrapolation", "measuredBy", "lab:metric/new-point-accuracy"),
    ("lab:concept/learning-rate", "raises", "lab:question/why-lr-1"),
    ("lab:concept/hidden-layer", "raises", "lab:question/what-hidden-learn"),
]
kg_raw = {"version": "1.0", "page": PAGE, "nodes": N,
          "edges": [{"s": s, "p": "lab:" + p, "o": o, "anchor": next(n["anchor"] for n in N if n["id"] == s), "confidence": "high"} for s, p, o in E]}

ctx = {"@vocab": "urn:lab:", "lab": "urn:lab:", "skos": "http://www.w3.org/2004/02/skos/core#", "schema": "https://schema.org/",
       "dct": "http://purl.org/dc/terms/", "prov": "http://www.w3.org/ns/prov#", "rdfs": "http://www.w3.org/2000/01/rdf-schema#"}
graph = [{"@id": "urn:lab:page/nnfs-01", "@type": ["schema:LearningResource", "schema:WebPage"], "schema:name": TITLE, "schema:dateCreated": DATE,
          "schema:version": "1.0", "dct:isPartOf": "신경망을 처음부터", "schema:about": [{"@id": n["id"]} for n in N[:10]],
          "schema:educationalLevel": "입문", "dct:source": [{"@id": "urn:lab:work/rumelhart1986"}, {"@id": "urn:lab:work/minsky1969"}]}]
for n in N:
    g = {"@id": n["id"], "@type": ["lab:" + n["type"], "skos:Concept"],
         "skos:prefLabel": [{"@value": n["label"]["ko"], "@language": "ko"}, {"@value": n["label"]["en"], "@language": "en"}],
         "skos:definition": [{"@value": n["definition"]["ko"], "@language": "ko"}],
         "lab:level": n["level"], "lab:status": n["status"], "lab:confidence": n["confidence"], "lab:coverage": n["coverage"],
         "lab:page": PAGE, "lab:anchor": n["anchor"]}
    for s, p, o in E:
        if s == n["id"]:
            g.setdefault("lab:" + p, []).append({"@id": o})
    graph.append(g)
kg_ld = {"@context": ctx, "@graph": graph}
refs = [
    {"id": "rumelhart1986", "type": "article-journal", "title": "Learning representations by back-propagating errors",
     "author": [{"family": "Rumelhart", "given": "David E."}, {"family": "Hinton", "given": "Geoffrey E."}, {"family": "Williams", "given": "Ronald J."}],
     "container-title": "Nature", "volume": "323", "issue": "6088", "page": "533-536", "issued": {"date-parts": [[1986]]}, "DOI": "10.1038/323533a0",
     "lab": {"verified": "doi", "anchor": "#s3"}},
    {"id": "minsky1969", "type": "book", "title": "Perceptrons: An Introduction to Computational Geometry",
     "author": [{"family": "Minsky", "given": "Marvin"}, {"family": "Papert", "given": "Seymour"}],
     "publisher": "MIT Press", "issued": {"date-parts": [[1969]]}, "lab": {"verified": "catalog", "anchor": "#s1"}},
]
meta = {"title": TITLE, "number": "01", "series": "신경망을 처음부터", "date": DATE, "version": "1.0",
        "creator": [{"name": "안상선", "role": "author"}], "contributor": [{"name": "AI 보조 제작", "role": "assistant"}],
        "about": [n["id"] for n in N[:6]], "basedOn": [], "educationalLevel": "입문", "license": "CC BY-NC 4.0", "url": URL,
        "registry": "KG_00_registry 0.3", "seeAlso": "https://adminmrobo.github.io/deep_learning_00_neural_net_learns/",
        "suggestedCitation": f"안상선 (2026). {TITLE}. 신경망을 처음부터, v1.0. {URL}"}

dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
s = open("tools/page.html", encoding="utf-8").read()
I = run["snap"]
rep = {"__RUN__": dump(page_run), "__SPRITES__": dump(sprites), "__KGRAW__": dump(kg_raw), "__KGLD__": dump(kg_ld),
       "__REFS__": dump(refs), "__META__": dump(meta),
       "__P0_11__": f"{I['0']['p'][3]:.2f}", "__PF_11__": f"{I['4999']['p'][3]:.2f}", "__MID__": f"{run['mid']:.3f}"}
for k, v in rep.items():
    assert k in s, k
    s = s.replace(k, v)
import sys; sys.path.insert(0, "tools"); from i18n_keep import inject
s = inject("index.html", s)
open("index.html", "w", encoding="utf-8").write(s)
print("index.html", len(s.encode()), "bytes")
