**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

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

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.vi.html) |
<!-- /i18n:langtable -->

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

---

<a id="en"></a>

**[한국어](#ko) · [English](#en)**

<a id="ko"></a>
# Neural networks from scratch · Part 1 — a first neural network in 15 lines of code

Watch a 15-line NumPy neural network learn, from a random starting point, to get the four points that one straight line can't separate (XOR) right.

- Pages: `index.html` (Part 1) · `ep02_learning_rate.html` (Part 2) · `ep03_layers.html` (Part 3) — GitHub Pages, one file each + `kg/kgx.js`
- **Animation**: 9 scenes. Stage art + Haru's speech bubbles + highlighting of the code line being explained
- **Dashboard**: the same calculation runs live in the browser — learning rate (0.05–20) · hidden neurons (1–16) · seed (0–2), decision map (flat/3D) · mean error curve · connection-weight diagram · table of the 4 points
- **Concept notes ①–④**: the limit of a straight line → forward pass → dividing backward → adjusting bit by bit (why this method / the assistant's formula questions / experiment panel / quiz)
- **Showdown**: will the network trained on 4 points get 200 new points right? Plus the unfounded confidence at the center (0.5, 0.5)
- Cast: Haru the assistant · AbaBot · the Fruit Fly Researcher · the Doctor (character pack [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/))

## Language

This series is available in the Korean original and six translations.

- To choose: use the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is supported, you are moved to that language's version. Opening a translation URL directly opens it as-is.
- Append `?lang=en` (and so on) to the URL to open a specific language directly.
- Translated files are named `name.language-code.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Series
| Part | Topic | Status |
|---|---|---|
| Part 1 | XOR from scratch (forward pass, error, backpropagation, update) | `index.html` |
| Part 2 | Learning rate — too small, just right, too large (step-size race and overview dashboard) | `ep02_learning_rate.html` |
| Part 3 | Stacking layers as building blocks (layer-stacking workbench dashboard) | `ep03_layers.html` |
| Part 4 | Softmax | Planned |
| Part 5 | Depth | Planned |

## Rebuilding
```
python3 tools/experiment.py    # 1편 data/run.json  (NumPy, 시드 0 · 대결 점 시드 42)
python3 tools/experiment2.py   # 2편 data/run2.json (보폭 0.05·1·20, 훑어보기)
python3 tools/experiment3.py   # 3편 data/run3.json (Layer 부품, 모양 8가지 × 시드 3개)
python3 tools/build.py         # index.html
python3 tools/build_eps.py     # ep02_learning_rate.html, ep03_layers.html (tools/lib.js 공용 도우미)
```
All numbers are the values from the runs above, and the dashboards on each page recompute the same way from the same starting point (Part 1 after 5000 steps: predictions 0.00 · 1.00 · 1.00 · 0.00; Part 2 mean error table 0.493 → 0.169 → … matches; Part 3 steps to reach 0.05 are 607 and 541, matching). Only in unstable zones such as the learning-rate-20 case of Part 2 can browser results differ slightly because of tiny differences in calculation order.

## Figure
The covers of all three parts are currently placeholders (`images/cover.webp`, `cover_02.webp`, `cover_03.webp`). The pixel-art cover prompts are in `docs/image_prompts.md`.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About](https://adminmrobo.github.io/who_am_i/who_am_i.html) · License CC BY-NC 4.0

---
<a id="en"></a>
# Neural Networks from Scratch · Part 1 — Your first neural network in 15 lines

Animated explainers with live dashboards. Part 1: a 2-8-1 network in 15 lines of NumPy learns XOR. Part 2: the same network with learning rates 0.05 / 1 / 20 (crawl, fit, overshoot and saturate). Part 3: a reusable `Layer` class, stacking layers by editing one `sizes` line. Scenes highlight each code line; dashboards re-run the same training in the browser. Korean page; author Ahn Sangsun (M-Robo). License CC BY-NC 4.0.

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en)**

<a id="ko"></a>
# 从零开始的神经网络 · 第1篇 — 用15行代码做出的第一个神经网络

看一个仅用 NumPy 写的15行神经网络，如何从糟糕的起点学会一条直线无法分开的4个点（XOR）。

- 页面：`index.html`（第1篇）· `ep02_learning_rate.html`（第2篇）· `ep03_layers.html`（第3篇）—— GitHub Pages，各为单个文件 + `kg/kgx.js`
- **动画**：9个场景。舞台画面 + Haru 的对话气泡 + 当前解说的代码行高亮
- **仪表盘**：在浏览器中直接运行同样的计算 —— 学习率（0.05~20）· 隐藏神经元数（1~16）· 种子（0~2），决策图（平面/立体）· 平均误差曲线 · 连接数值图 · 4个点的表格
- **概念整理 ①~④**：直线的局限 → 向前计算 → 逆向分配 → 一点点修正（为什么这个方法 / 助手的公式问题 / 实验面板 / 测验）
- **对决**：用4个点学会的神经网络，能答对200个从未见过的新点吗？+ 对中心 (0.5, 0.5) 没有依据的自信
- 角色：助手 Haru · 算盘宝 · 果蝇研究员 · 博士（角色包 [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/)）

## 语言

本系列提供韩语原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言为受支持的语言，会自动跳转到该语言版本。若以译文地址访问，则直接打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 系列
| 篇 | 主题 | 状态 |
|---|---|---|
| 第1篇 | 从零开始的 XOR（前向传播、误差、反向传播、更新） | `index.html` |
| 第2篇 | 学习率 — 太小、刚好、太大（步长赛跑 · 概览仪表盘） | `ep02_learning_rate.html` |
| 第3篇 | 把层作为组件堆叠（层堆叠工作台仪表盘） | `ep03_layers.html` |
| 第4篇 | softmax | 计划中 |
| 第5篇 | 深度 | 计划中 |

## 重新制作
```
python3 tools/experiment.py    # 1편 data/run.json  (NumPy, 시드 0 · 대결 점 시드 42)
python3 tools/experiment2.py   # 2편 data/run2.json (보폭 0.05·1·20, 훑어보기)
python3 tools/experiment3.py   # 3편 data/run3.json (Layer 부품, 모양 8가지 × 시드 3개)
python3 tools/build.py         # index.html
python3 tools/build_eps.py     # ep02_learning_rate.html, ep03_layers.html (tools/lib.js 공용 도우미)
```
所有数字均为上方的运行结果，页面中的仪表盘会以同样的起点、同样的公式重新计算（第1篇 5000 步后的预测 0.00 · 1.00 · 1.00 · 0.00，第2篇平均误差表 0.493 → 0.169 → … 一致，第3篇到达 0.05 的步数 607 · 541 一致）。仅在第2篇学习率 20 这种剧烈跳动的区间，由于计算顺序的极小差异，浏览器结果可能略有不同。

## 图
三篇的封面目前均为替代封面（`images/cover.webp`、`cover_02.webp`、`cover_03.webp`）。像素艺术封面的提示词见 `docs/image_prompts.md`。

作者 安相善（(株)M-Robo CEO）· [自我介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html) · 许可协议 CC BY-NC 4.0

---
<a id="en"></a>
# Neural Networks from Scratch · Part 1 — Your first neural network in 15 lines

Animated explainers with live dashboards. Part 1: a 2-8-1 network in 15 lines of NumPy learns XOR. Part 2: the same network with learning rates 0.05 / 1 / 20 (crawl, fit, overshoot and saturate). Part 3: a reusable `Layer` class, stacking layers by editing one `sizes` line. Scenes highlight each code line; dashboards re-run the same training in the browser. Korean page; author Ahn Sangsun (M-Robo). License CC BY-NC 4.0.

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en)**

<a id="ko"></a>
# ニューラルネットワークを一から · 第1話 — コード15行で作る最初のニューラルネットワーク

まっすぐな線1本では分けられない点4つ（XOR）を、NumPyのコード15行のニューラルネットワークが、でたらめな出発点から正解まで学んでいく過程を見ます。

- ページ：`index.html`（第1話）· `ep02_learning_rate.html`（第2話）· `ep03_layers.html`（第3話）— GitHub Pages、それぞれ1ファイル + `kg/kgx.js`
- **アニメーション**：場面9つ。舞台の絵 + ハルの吹き出し + いま説明しているコード行の強調
- **ダッシュボード**：同じ計算をブラウザで直接動かす — 学習率(0.05〜20)・隠れニューロン数(1〜16)・シード(0〜2)、判定マップ(平面/立体)・平均誤差の曲線・結合の数字の図・点4つの表
- **概念整理 ①〜④**：まっすぐな線の限界 → 前向きの計算 → 逆向きに分ける → 少しずつ直す（なぜこの方法 / 助手の数式の質問 / 実験パネル / クイズ）
- **対決**：点4つで学んだニューラルネットワークは、初めて見る新しい点200個も当てられるか？ + 中央(0.5,0.5)の根拠のない自信
- 進行：助手ハル · アバボット · ショウジョウバエ研究員 · 博士（キャラクターパック [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/)）

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方：画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移動します。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイル名は `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 今すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [今すぐ見る](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.html) |
| English | `index.en.html` | [今すぐ見る](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.en.html) |
| 中文 | `index.zh.html` | [今すぐ見る](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [今すぐ見る](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [今すぐ見る](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.uz.html) |
| Русский | `index.ru.html` | [今すぐ見る](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [今すぐ見る](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.vi.html) |
<!-- /i18n:langtable -->

## シリーズ
| 話 | テーマ | 状態 |
|---|---|---|
| 第1話 | XORを一から（順伝播・誤差・逆伝播・更新） | `index.html` |
| 第2話 | 学習率 — 小さすぎ、ちょうどよい、大きすぎ（歩幅レース・見渡すダッシュボード） | `ep02_learning_rate.html` |
| 第3話 | 層を部品（Layer）として積む（層積み作業台ダッシュボード） | `ep03_layers.html` |
| 第4話 | ソフトマックス | 予定 |
| 第5話 | 深さ | 予定 |

## 作り直し
```
python3 tools/experiment.py    # 1편 data/run.json  (NumPy, 시드 0 · 대결 점 시드 42)
python3 tools/experiment2.py   # 2편 data/run2.json (보폭 0.05·1·20, 훑어보기)
python3 tools/experiment3.py   # 3편 data/run3.json (Layer 부품, 모양 8가지 × 시드 3개)
python3 tools/build.py         # index.html
python3 tools/build_eps.py     # ep02_learning_rate.html, ep03_layers.html (tools/lib.js 공용 도우미)
```
すべての数字は上の実行値で、ページのダッシュボードは同じ出発点から同じ式で再計算します（第1話 5000歩後の予測 0.00 · 1.00 · 1.00 · 0.00、第2話の平均誤差表 0.493 → 0.169 → … と一致、第3話 0.05到達の歩数 607 · 541 一致）。第2話の学習率20のように振れる区間だけは計算順序のごくわずかな違いで、ブラウザの結果が少し変わることがあります。

## 図
3話すべての表紙は現在は代替の表紙です（`images/cover.webp`、`cover_02.webp`、`cover_03.webp`）。ピクセルアートの表紙の指示文は `docs/image_prompts.md`。

文 · Ahn Sangsun（(株)M-Robo 代表）· [紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · ライセンス CC BY-NC 4.0

---
<a id="en"></a>
# Neural Networks from Scratch · Part 1 — Your first neural network in 15 lines

Animated explainers with live dashboards. Part 1: a 2-8-1 network in 15 lines of NumPy learns XOR. Part 2: the same network with learning rates 0.05 / 1 / 20 (crawl, fit, overshoot and saturate). Part 3: a reusable `Layer` class, stacking layers by editing one `sizes` line. Scenes highlight each code line; dashboards re-run the same training in the browser. Korean page; author Ahn Sangsun (M-Robo). License CC BY-NC 4.0.

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en)**

<a id="ko"></a>
# Neyron tarmoqni noldan · 1-qism — 15 qatorli kod bilan birinchi neyron tarmoq

Bitta toʻgʻri chiziq bilan ajratib boʻlmaydigan 4 nuqtani (XOR), NumPy yordamida yozilgan 15 qatorli neyron tarmoqning nosoz boshlangʻich nuqtadan toʻgʻri javobgacha qanday oʻrganishini kuzatamiz.

- Sahifalar: `index.html` (1-qism) · `ep02_learning_rate.html` (2-qism) · `ep03_layers.html` (3-qism) — GitHub Pages, har biri bitta fayl + `kg/kgx.js`
- **Animatsiya**: 9 ta sahna. Sahna rasmi + Harunning nutq pufagi + hozir tushuntirilayotgan kod qatori ajratiladi
- **Boshqaruv paneli**: bir xil hisob brauzerda oʻzi ishlaydi — qadam (0.05~20) · yashirin neyronlar soni (1~16) · urugʻ (0~2), hukm xaritasi (tekis/hajmli) · oʻrtacha xato egri chizigʻi · ulanishlar rasmi · 4 nuqta jadvali
- **Tushunchalar ①~④**: toʻgʻri chiziqning chegarasi → oldinga hisoblash → teskari boʻlish → oz-ozdan tuzatish (nega bu usul / yordamchining formula savollari / tajriba paneli / viktorina)
- **Bellashuv**: 4 nuqtada oʻrgangan neyron tarmoq yangi 200 nuqtani ham topa oladimi? + markazdagi (0.5, 0.5) dagi asossiz ishonch
- Ishtirokchilar: yordamchi Haru · AbaBot · Meva pashshasi tadqiqotchisi · Doktor (xarakter toʻplami [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/))

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet tilidagi nashrda koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovchi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlangan boʻlsa, oʻsha tildagi nashrga oʻtiladi. Tarjima manzili orqali kirilsa, shu holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan-toʻgʻri ochiladi.
- Tilli nashr fayllari `nomi.tilkodi.html` koʻrinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Seriya
| Qism | Mavzu | Holat |
|---|---|---|
| 1-qism | XOR ni noldan (oldinga hisoblash, xato, teskari tarqalish, yangilash) | `index.html` |
| 2-qism | Oʻrganish tezligi — juda kichik, toʻgʻri va juda katta (qadam poygasi · umumiy koʻrinish paneli) | `ep02_learning_rate.html` |
| 3-qism | Qatlamlarni boʻlak (Layer) sifatida yigʻish (qatlam yigʻish stoli paneli) | `ep03_layers.html` |
| 4-qism | softmax | Rejalashtirilgan |
| 5-qism | Chuqurlik | Rejalashtirilgan |

## Qaytadan yasash
```
python3 tools/experiment.py    # 1편 data/run.json  (NumPy, 시드 0 · 대결 점 시드 42)
python3 tools/experiment2.py   # 2편 data/run2.json (보폭 0.05·1·20, 훑어보기)
python3 tools/experiment3.py   # 3편 data/run3.json (Layer 부품, 모양 8가지 × 시드 3개)
python3 tools/build.py         # index.html
python3 tools/build_eps.py     # ep02_learning_rate.html, ep03_layers.html (tools/lib.js 공용 도우미)
```
Barcha raqamlar yuqoridagi bajarilgan qiymatlar, sahifadagi panel esa xuddi shu boshlangʻich nuqtadan xuddi shu tarzda qayta hisoblaydi (1-qism 5000 qadamdan keyin bashorat 0.00 · 1.00 · 1.00 · 0.00, 2-qism oʻrtacha xato jadvali 0.493 → 0.169 → … bilan mos, 3-qism 0.05 ga yetgan qadam 607 · 541 bilan mos). 2-qismdagi 20 tezlik kabi sakrashli oraliqlarda hisoblash tartibidagi juda kichik farq tufayli brauzer natijasi biroz farq qilishi mumkin.

## Rasm
Uchala qismning muqovasi hozircha almashtiruvchi muqova (`images/cover.webp`, `cover_02.webp`, `cover_03.webp`). Piksel-art muqova koʻrsatmasi `docs/image_prompts.md` da.

Muallif Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html) · Litsenziya CC BY-NC 4.0

---
<a id="en"></a>
# Neural Networks from Scratch · Part 1 — Your first neural network in 15 lines

Animated explainers with live dashboards. Part 1: a 2-8-1 network in 15 lines of NumPy learns XOR. Part 2: the same network with learning rates 0.05 / 1 / 20 (crawl, fit, overshoot and saturate). Part 3: a reusable `Layer` class, stacking layers by editing one `sizes` line. Scenes highlight each code line; dashboards re-run the same training in the browser. Korean page; author Ahn Sangsun (M-Robo). License CC BY-NC 4.0.

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en)**

<a id="ko"></a>
# Нейросеть с нуля · Часть 1 — первая нейросеть в 15 строках кода

Смотрим, как нейросеть из 15 строк NumPy учится разделять четыре точки (XOR), которые не разделить одной прямой, — от нелепого старта до ответа.

- Страницы: `index.html` (часть 1) · `ep02_learning_rate.html` (часть 2) · `ep03_layers.html` (часть 3) — GitHub Pages, по одному файлу + `kg/kgx.js`
- **Анимация**: 9 сцен. Картинка сцены + реплики Хару + подсветка строки кода, которую сейчас объясняем
- **Дашборд**: та же самая вычисления прямо в браузере — шаг (0.05–20) · число скрытых нейронов (1–16) · семя (0–2), карта решений (плоская/объёмная) · кривая средней ошибки · рисунок связей · таблица 4 точек
- **Концепты ①–④**: предел одной прямой → прямой проход → обратное деление → постепенная правка (почему этот метод / вопрос ассистента о формулах / панель экспериментов / викторина)
- **Поединок**: угадает ли обученная на 4 точках сеть 200 новых точек? + беспочвенная уверенность в центре (0.5, 0.5)
- Герои: ассистент Хару · АбаБот · Исследователь-дрозофила · Доктор (набор персонажей [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/))

## Язык

Этот цикл доступен на корейском оригинале и 6 языках перевода.

- Как выбрать: в меню вверху страницы выберите язык в поле 🌐 или в баннере 🌐 справа внизу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы пришли по адресу переводной версии, она откроется как есть.
- Добавьте `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Цикл
| Часть | Тема | Статус |
|---|---|---|
| Часть 1 | XOR с нуля (прямой проход, ошибка, обратное распространение, обновление) | `index.html` |
| Часть 2 | Скорость обучения — слишком мала, в самый раз, слишком велика (гонка шагов, дашборд обзора) | `ep02_learning_rate.html` |
| Часть 3 | Сборка слоёв как деталей (Layer) (дашборд сборки слоёв) | `ep03_layers.html` |
| Часть 4 | софтмакс | Запланировано |
| Часть 5 | Глубина | Запланировано |

## Пересоздать
```
python3 tools/experiment.py    # 1편 data/run.json  (NumPy, 시드 0 · 대결 점 시드 42)
python3 tools/experiment2.py   # 2편 data/run2.json (보폭 0.05·1·20, 훑어보기)
python3 tools/experiment3.py   # 3편 data/run3.json (Layer 부품, 모양 8가지 × 시드 3개)
python3 tools/build.py         # index.html
python3 tools/build_eps.py     # ep02_learning_rate.html, ep03_layers.html (tools/lib.js 공용 도우미)
```
Все числа — это результаты запусков выше; дашборды на странице пересчитывают то же самое из того же старта по тем же формулам (часть 1, предсказания после 5000 шагов 0.00 · 1.00 · 1.00 · 0.00 совпадают; часть 2, таблица средней ошибки 0.493 → 0.169 → … совпадает; часть 3, шаг достижения 0.05: 607 · 541 совпадает). Только в «прыгающих» диапазонах, как шаг 20 во второй части, из-за крошечной разницы в порядке вычислений результат в браузере может немного отличаться.

## Рисунок
Все три части пока используют временные обложки (`images/cover.webp`, `cover_02.webp`, `cover_03.webp`). Инструкции для пиксель-арт обложек — в `docs/image_prompts.md`.

Автор: Ан Сансун (генеральный директор M-Robo) · [О себе](https://adminmrobo.github.io/who_am_i/who_am_i.html) · лицензия CC BY-NC 4.0

---
<a id="en"></a>
# Neural Networks from Scratch · Part 1 — Your first neural network in 15 lines

Animated explainers with live dashboards. Part 1: a 2-8-1 network in 15 lines of NumPy learns XOR. Part 2: the same network with learning rates 0.05 / 1 / 20 (crawl, fit, overshoot and saturate). Part 3: a reusable `Layer` class, stacking layers by editing one `sizes` line. Scenes highlight each code line; dashboards re-run the same training in the browser. Korean page; author Ahn Sangsun (M-Robo). License CC BY-NC 4.0.

---

<a id="vi"></a>

**[Tiếng Hàn](#ko) · [English](#en)**

<a id="ko"></a>
# Mạng nơ-ron từ đầu · Phần 1 — Mạng nơ-ron đầu tiên chỉ với 15 dòng mã

Xem một mạng nơ-ron 15 dòng NumPy học từ điểm xuất phát lộn xộn đến đáp án đúng cho 4 điểm (XOR) mà một đường thẳng không tách nổi.

- Trang: `index.html` (Phần 1) · `ep02_learning_rate.html` (Phần 2) · `ep03_layers.html` (Phần 3) — GitHub Pages, mỗi trang một file + `kg/kgx.js`
- **Hoạt hình**: 9 cảnh. Hình nền sân khấu + bong bóng lời của Haru + làm nổi bật dòng mã đang giải thích
- **Bảng điều khiển**: chạy trực tiếp cùng phép tính trên trình duyệt — bước học (0.05~20) · số nơ-ron ẩn (1~16) · hạt giống (0~2), bản đồ quyết định (phẳng/nổi) · đường cong sai số trung bình · hình các kết nối · bảng 4 điểm
- **Ghi nhớ ①~④**: giới hạn của đường thẳng → lan truyền xuôi → chia ngược → sửa dần (vì sao cách này / câu hỏi công thức của trợ lý / bảng thí nghiệm / câu hỏi trắc nghiệm)
- **Đối đầu**: mạng đã học 4 điểm có đoán đúng 200 điểm mới chưa từng thấy không? + sự tự tin không có căn cứ ở giữa (0.5, 0.5)
- Nhân vật: trợ lý Haru · AbaBot · Nhà nghiên cứu Ruồi giấm · Tiến sĩ (bộ biểu cảm [fruitfly-lab-expressions](https://adminmrobo.github.io/fruitfly-lab-expressions/))

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản tiếng nước ngoài.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu bạn vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- File bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/neural_net_from_scratch_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Loạt bài
| Phần | Chủ đề | Trạng thái |
|---|---|---|
| Phần 1 | XOR từ đầu (lan truyền xuôi · sai số · lan truyền ngược · cập nhật) | `index.html` |
| Phần 2 | Tốc độ học — quá nhỏ, vừa phải, quá lớn (đua bước · bảng điều khiển quan sát) | `ep02_learning_rate.html` |
| Phần 3 | Xếp lớp như linh kiện (Layer) (bảng điều khiển xếp lớp) | `ep03_layers.html` |
| Phần 4 | softmax | Dự kiến |
| Phần 5 | Chiều sâu | Dự kiến |

## Làm lại
```
python3 tools/experiment.py    # 1편 data/run.json  (NumPy, 시드 0 · 대결 점 시드 42)
python3 tools/experiment2.py   # 2편 data/run2.json (보폭 0.05·1·20, 훑어보기)
python3 tools/experiment3.py   # 3편 data/run3.json (Layer 부품, 모양 8가지 × 시드 3개)
python3 tools/build.py         # index.html
python3 tools/build_eps.py     # ep02_learning_rate.html, ep03_layers.html (tools/lib.js 공용 도우미)
```
Mọi con số là giá trị chạy phía trên, và bảng điều khiển trên trang tính lại với cùng điểm xuất phát và công thức (Phần 1 dự đoán sau 5000 bước 0.00 · 1.00 · 1.00 · 0.00, bảng sai số trung bình Phần 2 0.493 → 0.169 → … khớp, Phần 3 đạt 0.05 ở bước 607 · 541 khớp). Chỉ những đoạn dao động như bước 20 ở Phần 2 có thể khác chút ít trên trình duyệt do thứ tự tính toán.

## Hình
Cả ba phần hiện dùng bìa thay thế (`images/cover.webp`, `cover_02.webp`, `cover_03.webp`). Lời nhắc vẽ bìa pixel art nằm trong `docs/image_prompts.md`.

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giấy phép CC BY-NC 4.0

---
<a id="en"></a>
# Neural Networks from Scratch · Part 1 — Your first neural network in 15 lines

Animated explainers with live dashboards. Part 1: a 2-8-1 network in 15 lines of NumPy learns XOR. Part 2: the same network with learning rates 0.05 / 1 / 20 (crawl, fit, overshoot and saturate). Part 3: a reusable `Layer` class, stacking layers by editing one `sizes` line. Scenes highlight each code line; dashboards re-run the same training in the browser. Korean page; author Ahn Sangsun (M-Robo). License CC BY-NC 4.0.
