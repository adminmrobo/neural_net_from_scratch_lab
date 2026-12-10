"""3편: 층을 부품(Layer)으로 쌓기 — 영상 nn03 코드와 같은 식 (마지막 층도 tanh, 보폭 1, 2001걸음)."""
import json, numpy as np
class Layer:
    def __init__(self, n_in, n_out, rng):
        self.W = rng.normal(size=(n_in, n_out))
        self.b = np.zeros(n_out)
    def forward(self, x):
        self.x = x
        self.a = np.tanh(x @ self.W + self.b)
        return self.a
    def backward(self, d, lr):
        d = d * (1 - self.a ** 2)
        back = d @ self.W.T
        self.W -= lr * self.x.T @ d
        self.b -= lr * d.sum(0)
        return back
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]]); y = np.array([[0], [1], [1], [0]])
def train(sizes, seed=0, lr=1, steps=2001, keep=False):
    rng = np.random.default_rng(seed)
    net = [Layer(a, b, rng) for a, b in zip(sizes, sizes[1:])]
    init = [l.W.tolist() for l in net]
    pr, first = [], None
    for step in range(steps):
        p = X
        for layer in net: p = layer.forward(p)
        e = float(abs(p - y).mean())
        if not step % 500: pr.append([step, round(e, 3)])
        if first is None and e < 0.05: first = step
        d = (p - y) / len(X)
        for layer in reversed(net): d = layer.backward(d, lr)
    p = X
    for layer in net: p = layer.forward(p)
    return dict(init=init, print=pr, final=[round(float(v), 4) for v in p.ravel()], first=first,
                ok=int(((p.ravel() > .5) == y.ravel()).sum()), err=round(float(abs(p - y).mean()), 4),
                params=sum(l.W.size + l.b.size for l in net))
PRESETS = [[2, 8, 1], [2, 8, 8, 1], [2, 2, 1], [2, 4, 1], [2, 16, 1], [2, 4, 4, 1], [2, 8, 8, 8, 1], [2, 1, 1]]
out = {"presets": {}}
for s in PRESETS:
    for seed in (0, 1, 2):
        r = train(s, seed)
        out["presets"][f"{'-'.join(map(str, s))}_{seed}"] = r
        print(s, seed, r["print"], r["final"], "first<0.05:", r["first"], "ok", r["ok"], "params", r["params"])
# 1편 출발점과 같은지: [2,8,1] 시드 0의 연결 숫자
ep1 = json.load(open("data/run.json"))["init"]
print("same init as ep1:", np.allclose(out["presets"]["2-8-1_0"]["init"][0], ep1["W1"]), np.allclose(np.array(out["presets"]["2-8-1_0"]["init"][1]).ravel(), np.array(ep1["W2"]).ravel()))
# 손계산: 첫 걸음 (1,1) 출력
r = out["presets"]["2-8-1_0"]; W1 = np.array(r["init"][0]); W2 = np.array(r["init"][1])
h = np.tanh(np.array([1, 1]) @ W1); z = float((h @ W2)[0]); print("z", round(z, 4), "tanh", round(np.tanh(z), 4), "sigmoid", round(1 / (1 + np.exp(-z)), 4))
P0 = np.tanh(np.tanh(X @ W1) @ W2).ravel(); print("first preds tanh-out", P0.round(4))
out["p0"] = [round(float(v), 4) for v in P0]
json.dump(out, open("data/run3.json", "w"), ensure_ascii=False)
