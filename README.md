**[한국어](#ko) · [English](#en)**

<a id="ko"></a>
# 신경망을 처음부터 · 1편 — 코드 15줄로 만드는 첫 신경망

곧은 선 하나로는 못 가르는 점 4개(XOR)를, NumPy 코드 15줄짜리 신경망이 엉터리 출발점에서 정답까지 배워 가는 과정을 봅니다.

- 페이지: `index.html`(1편) · `ep02_learning_rate.html`(2편) · `ep03_layers.html`(3편) — GitHub Pages, 각각 한 파일 + `kg/kgx.js`
- **애니메이션**: 장면 9개. 무대 그림 + 하루의 말풍선 + 지금 설명하는 코드 줄 강조
- **대시보드**: 같은 계산을 브라우저에서 직접 돌림 — 보폭(0.05~20) · 숨은 뉴런 수(1~16) · 시드(0~2), 결정 지도(평면/입체) · 평균 오차 곡선 · 연결 숫자 그림 · 점 4개 표
- **개념정리 ①~④**: 곧은 선의 한계 → 앞으로 계산 → 거꾸로 나누기 → 조금씩 고치기 (왜 이 방법 / 조수의 수식 질문 / 실험 패널 / 퀴즈)
- **대결**: 점 4개로 배운 신경망이 처음 보는 새 점 200개도 맞힐까? + 가운데 (0.5, 0.5)의 근거 없는 자신감
- 진행: 조수 하루 · 주판봇 · 초파리 연구원 · 박사 (캐릭터 팩 [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/))

## 시리즈
| 편 | 주제 | 상태 |
|---|---|---|
| 1편 | XOR를 처음부터 (순전파·오차·역전파·업데이트) | `index.html` |
| 2편 | 학습률 — 너무 작게, 알맞게, 너무 크게 (보폭 경주·훑어보기 대시보드) | `ep02_learning_rate.html` |
| 3편 | 층을 부품(Layer)으로 쌓기 (층 쌓기 작업대 대시보드) | `ep03_layers.html` |
| 4편 | 소프트맥스 | 예정 |
| 5편 | 깊이 | 예정 |

## 다시 만들기
```
python3 tools/experiment.py    # 1편 data/run.json  (NumPy, 시드 0 · 대결 점 시드 42)
python3 tools/experiment2.py   # 2편 data/run2.json (보폭 0.05·1·20, 훑어보기)
python3 tools/experiment3.py   # 3편 data/run3.json (Layer 부품, 모양 8가지 × 시드 3개)
python3 tools/build.py         # index.html
python3 tools/build_eps.py     # ep02_learning_rate.html, ep03_layers.html (tools/lib.js 공용 도우미)
```
모든 숫자는 위 실행값이고, 페이지의 대시보드는 같은 출발점에서 같은 식으로 다시 계산합니다(1편 5000걸음 뒤 예측 0.00 · 1.00 · 1.00 · 0.00, 2편 평균 오차 표 0.493 → 0.169 → … 와 일치, 3편 0.05 도달 걸음 607 · 541 일치). 2편의 보폭 20처럼 튀는 구간만 계산 순서의 아주 작은 차이로 브라우저 결과가 조금 다를 수 있습니다.

## 그림
세 편 모두 표지는 지금 대체 표지입니다(`images/cover.webp`, `cover_02.webp`, `cover_03.webp`). 픽셀아트 표지 지시문은 `docs/image_prompts.md`.

글 · 안상선 ((주)M-Robo 대표) · [소개](https://adminmrobo.github.io/who_am_i/who_am_i.html) · 라이선스 CC BY-NC 4.0

---
<a id="en"></a>
# Neural Networks from Scratch · Part 1 — Your first neural network in 15 lines

Animated explainers with live dashboards. Part 1: a 2-8-1 network in 15 lines of NumPy learns XOR. Part 2: the same network with learning rates 0.05 / 1 / 20 (crawl, fit, overshoot and saturate). Part 3: a reusable `Layer` class, stacking layers by editing one `sizes` line. Scenes highlight each code line; dashboards re-run the same training in the browser. Korean page; author Ahn Sangsun (M-Robo). License CC BY-NC 4.0.
