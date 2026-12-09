"""영상과 같은 15줄 신경망(XOR, 2-8-1, tanh·sigmoid, 보폭 1, 5000걸음)을 시드 0으로 돌려 data/run.json에 남긴다."""
import json, numpy as np
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])
rng = np.random.default_rng(0)
W1, b1 = rng.normal(size=(2, 8)), np.zeros(8)
W2, b2 = rng.normal(size=(8, 1)), np.zeros(1)
init = dict(W1=W1.tolist(), b1=b1.tolist(), W2=W2.tolist(), b2=b2.tolist())
sigmoid = lambda z: 1 / (1 + np.exp(-z))
snap, curve = {}, []
keep = {0, 1, 10, 50, 100, 200, 354, 500, 1000, 2000, 3000, 4999}
for step in range(5000):
    h = np.tanh(X @ W1 + b1)
    p = sigmoid(h @ W2 + b2)
    loss = float(np.mean((p - y) ** 2))
    ce = float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))
    if step % 25 == 0 or step == 4999: curve.append([step, round(loss, 5), round(ce, 5), [round(float(v), 4) for v in p.ravel()]])
    if step in keep: snap[step] = dict(p=[round(float(v), 4) for v in p.ravel()], h=h.round(4).tolist())
    d2 = (p - y) / len(X)
    d1 = d2 @ W2.T * (1 - h ** 2)
    W2 -= h.T @ d2; b2 -= d2.sum(0)
    W1 -= X.T @ d1; b1 -= d1.sum(0)
print(p.round(2).ravel())
# 첫 걸음 손계산용: 점 (1,1)
h0 = np.tanh(np.array([1, 1]) @ np.array(init["W1"]))
z0 = h0 @ np.array(init["W2"]).ravel()
out = dict(init=init, final=dict(W1=W1.tolist(), b1=b1.tolist(), W2=W2.tolist(), b2=b2.tolist()),
           snap=snap, curve=curve, h11=h0.round(4).tolist(), z11=round(float(z0), 4), p11=round(float(sigmoid(z0)), 4))
for lr in (0.05, 1, 20):
    rng = np.random.default_rng(0); A, a = rng.normal(size=(2, 8)), np.zeros(8); B, bb = rng.normal(size=(8, 1)), np.zeros(1)
    for s in range(2001):
        h = np.tanh(X @ A + a); p = sigmoid(h @ B + bb); d2 = (p - y) / 4; d1 = d2 @ B.T * (1 - h ** 2)
        B -= lr * h.T @ d2; bb -= lr * d2.sum(0); A -= lr * X.T @ d1; a -= lr * d1.sum(0)
    out[f"lr_{lr}"] = [round(float(v), 4) for v in p.ravel()]
    print(lr, np.round(p.ravel(), 3), float(np.mean(np.abs(p - y))))
json.dump(out, open("data/run.json", "w"), ensure_ascii=False)
for k in (0, 354, 1000, 4999): print(k, snap[k]["p"])
print("h11", out["h11"], "z", out["z11"], "p", out["p11"])
print(np.array(init["W1"]).round(2), np.array(init["W2"]).ravel().round(2))

# ---- 대시보드용 출발점: 숨은 뉴런 수 H × 시드 (모두 NumPy default_rng) ----
inits = {}
for H in (1, 2, 3, 8, 16):
    for sd in (0, 1, 2):
        r = np.random.default_rng(sd)
        inits[f"{H}_{sd}"] = dict(W1=r.normal(size=(2, H)).round(10).tolist(), W2=r.normal(size=(H, 1)).ravel().round(10).tolist())
out["inits"] = inits

def train(H, sd, lr, steps):
    r = np.random.default_rng(sd); A, a = r.normal(size=(2, H)), np.zeros(H); B, bb = r.normal(size=(H, 1)), np.zeros(1)
    for s in range(steps):
        h = np.tanh(X @ A + a); p = sigmoid(h @ B + bb); d2 = (p - y) / 4; d1 = d2 @ B.T * (1 - h ** 2)
        B -= lr * h.T @ d2; bb -= lr * d2.sum(0); A -= lr * X.T @ d1; a -= lr * d1.sum(0)
    h = np.tanh(X @ A + a); p = sigmoid(h @ B + bb).ravel()
    return p, int(((p > .5) == y.ravel()).sum()), float(np.abs(p - y.ravel()).mean())
check = {}
for H in (1, 2, 3, 8, 16):
    for lr in (0.05, 0.3, 1, 5, 20):
        for sd in (0, 1, 2):
            p, ok, e = train(H, sd, lr, 5000)
            check[f"{H}_{lr}_{sd}"] = [ok, round(e, 4)]
out["check"] = check
for k, v in check.items(): print(k, v)

# ---- 대결: 모서리 근처에 흔들린 새 점 200개 (학습에 쓰지 않음) ----
r = np.random.default_rng(42)
corner = r.integers(0, 4, 200)
pts = X[corner] + r.normal(scale=0.15, size=(200, 2))
lab = y.ravel()[corner]
W1f, b1f, W2f, b2f = [np.array(out["final"][k]) for k in ("W1", "b1", "W2", "b2")]
pp = sigmoid(np.tanh(pts @ W1f + b1f) @ W2f + b2f).ravel()
acc = float(((pp > .5) == lab).mean())
out["duel"] = dict(pts=pts.round(4).tolist(), lab=lab.tolist(), acc=acc)
mid = sigmoid(np.tanh(np.array([.5, .5]) @ W1f + b1f) @ W2f + b2f).item()
out["mid"] = round(mid, 4)
print("duel acc", acc, "mid", mid)
json.dump(out, open("data/run.json", "w"), ensure_ascii=False)
