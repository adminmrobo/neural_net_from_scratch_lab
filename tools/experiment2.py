"""2편: 보폭(학습률) 비교 — 영상 nn02 코드와 같은 식 (시드 0, 2001걸음)."""
import json, numpy as np
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]]); y = np.array([[0], [1], [1], [0]])
sigmoid = lambda z: 1 / (1 + np.exp(-z))
def run(lr, steps=2001, seed=0, H=8, log=False):
    rng = np.random.default_rng(seed)
    W1, b1 = rng.normal(size=(2, H)), np.zeros(H); W2, b2 = rng.normal(size=(H, 1)), np.zeros(1)
    pr = []
    for step in range(steps):
        h = np.tanh(X @ W1 + b1); p = sigmoid(h @ W2 + b2)
        if not step % 500: pr.append([step, round(float(abs(p - y).mean()), 3)])
        d2 = (p - y) / len(X); d1 = d2 @ W2.T * (1 - h ** 2)
        W2 -= lr * h.T @ d2; b2 -= lr * d2.sum(0); W1 -= lr * X.T @ d1; b1 -= lr * d1.sum(0)
    h = np.tanh(X @ W1 + b1); p = sigmoid(h @ W2 + b2)
    return pr, p.ravel(), h
out = {}
for lr in (0.05, 1, 20):
    pr, p, h = run(lr)
    sat = float((np.abs(h) > 0.99).mean())
    out[str(lr)] = dict(print=pr, final=[round(float(v), 4) for v in p], sat=round(sat, 3))
    print(lr, pr, p.round(3), "saturated share", sat)
# 처음 0.05 아래로 내려가는 걸음
def first_below(lr, thr=0.05, steps=5001):
    rng = np.random.default_rng(0)
    W1, b1 = rng.normal(size=(2, 8)), np.zeros(8); W2, b2 = rng.normal(size=(8, 1)), np.zeros(1)
    for step in range(steps):
        h = np.tanh(X @ W1 + b1); p = sigmoid(h @ W2 + b2)
        if abs(p - y).mean() < thr: return step
        d2 = (p - y) / 4; d1 = d2 @ W2.T * (1 - h ** 2)
        W2 -= lr * h.T @ d2; b2 -= lr * d2.sum(0); W1 -= lr * X.T @ d1; b1 -= lr * d1.sum(0)
    return None
sweep = {}
for lr in (0.05, 0.1, 0.3, 0.5, 1, 2, 3, 5, 8, 10, 20):
    pr, p, h = run(lr)
    sweep[str(lr)] = [round(float(abs(p - y.ravel()).mean()), 4), first_below(lr)]
    print("sweep", lr, sweep[str(lr)], p.round(2))
out["sweep"] = sweep
# 보폭 20의 첫 몇 걸음: 연결 숫자가 얼마나 튀나
rng = np.random.default_rng(0); W1, b1 = rng.normal(size=(2, 8)), np.zeros(8); W2, b2 = rng.normal(size=(8, 1)), np.zeros(1)
jumps = []
for step in range(6):
    h = np.tanh(X @ W1 + b1); p = sigmoid(h @ W2 + b2); d2 = (p - y) / 4; d1 = d2 @ W2.T * (1 - h ** 2)
    g = h.T @ d2; jumps.append([step, round(float(W2[3, 0]), 3), round(float(g[3, 0]), 4), round(float(abs(p - y).mean()), 3)])
    W2 -= 20 * g; b2 -= 20 * d2.sum(0); W1 -= 20 * X.T @ d1; b1 -= 20 * d1.sum(0)
out["jumps20"] = jumps; print("jumps", jumps)
json.dump(out, open("data/run2.json", "w"), ensure_ascii=False)
