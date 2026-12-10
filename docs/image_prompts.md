# 그림 지시문 — 신경망을 처음부터 1편

지금 페이지의 표지는 **대체 표지**(캔버스로 그린 접힌 판 + 캐릭터 얼굴)입니다. 아래 지시문으로 픽셀아트 표지를 받으면 `images/cover.webp`를 바꾸고, `index.html`의 `.cover` 안 캔버스를 `<img src="images/cover.webp">`로 바꿉니다.

## 규격
- 16:9, 가로 1600 이상에서 직접 그린 **16비트 RPG 픽셀아트**. 픽셀이 작고 촘촘하게(얼굴·손·소품이 세밀하게). 작은 격자로 그린 뒤 확대한 큰 네모 블록 그림은 받지 않는다.
- 배경은 **흰색에 가까운 밝은 연구실**. 그림 안에 글자·숫자·로고를 넣지 않는다.
- 반영: LANCZOS 1600×900 WebP, 220 KB 이하.
- 참고 그림: 캐릭터 팩 `fruitfly-lab-expressions`의 하루·초파리 연구원·주판봇·박사 기본 그림 4장을 함께 올린다.

## cover_01 — 표지
```
A 16:9 detailed 16-bit RPG pixel art illustration, drawn natively at 1600px width or more with small, dense pixels (faces, hands and props finely detailed). Bright white daytime laboratory. In the center, a large floating translucent board shaped like a folded saddle: two opposite corners glow blue and rise up, the other two corners glow orange and sink down, with four small glowing orbs sitting on the four corners. Below the board, a thin holographic panel shows fifteen short glowing horizontal bars (abstract lines of code, no readable text). On the left, Haru (pink twin-bun hair with a dark-blue streak, purple hoodie, white lab coat) points cheerfully at the board. Next to her, a small boxy robot with an abacus belly (Jupanbot) raises its arms proudly. On the right, a fruit-fly researcher in a white coat with big red compound eyes holds a coffee cup and squints doubtfully at the orange corner. Behind them, the Professor (black-and-white spiky hair, glasses, white coat, black tie) smiles with arms crossed. No text, no numbers, no logos. Keep each character's design consistent with the attached reference images.
```

## (선택) outro_01 — 마무리 장면
```
Same style and characters as the cover. The four characters stand around a small table where the folded blue-and-orange board now rests neatly. Haru cheers, Jupanbot looks slightly embarrassed, the fruit-fly researcher gives a satisfied nod, the Professor holds up a small glowing dial (hinting at "learning rate" for the next episode). Bright white lab, no text.
```

## cover_02 — 2편 표지 (학습률)
반영: `images/cover_02.webp`, `ep02_learning_rate.html`의 `.cover` 캔버스를 그림으로 교체.
```
A 16:9 detailed 16-bit RPG pixel art illustration, drawn natively at 1600px width or more with small, dense pixels (faces, hands and props finely detailed). Bright white laboratory. Three identical translucent folded boards float side by side on short pedestals, each with a different glowing dial in front: the left dial barely turned, the middle dial at a moderate setting, the right dial cranked all the way. The left board is still almost flat, the middle board is neatly folded into a saddle (two blue corners up, two orange corners down), the right board is jagged and frozen with one corner glowing red. Haru (pink twin-bun hair with a dark-blue streak, purple hoodie, white lab coat) points at the middle board happily; Jupanbot (small boxy robot with an abacus belly) is pushing the right dial too far and sweating; the fruit-fly researcher (white coat, big red compound eyes, coffee cup) squints at the right board; the Professor (black-and-white spiky hair, glasses, white coat, black tie) holds a clipboard comparing the three. No text, no numbers, no logos. Keep each character consistent with the attached reference images.
```

## cover_03 — 3편 표지 (층 쌓기)
반영: `images/cover_03.webp`, `ep03_layers.html`의 `.cover` 캔버스를 그림으로 교체.
```
A 16:9 detailed 16-bit RPG pixel art illustration, drawn natively at 1600px width or more with small, dense pixels (faces, hands and props finely detailed). Bright white workshop-laboratory. On a long workbench, identical glowing translucent building blocks (each block shows a tiny grid of colored dots inside) are being snapped together in a row like toy bricks; a small conveyor belt in the back produces more identical blocks from a single blueprint sheet pinned on the wall (blueprint with abstract lines, no readable text). Haru (pink twin-bun hair with a dark-blue streak, purple hoodie, white lab coat) clicks a new block into the middle of the row with a cheerful face; Jupanbot (small boxy robot with an abacus belly) carries a tall stack of blocks proudly; the fruit-fly researcher (white coat, big red compound eyes, coffee cup) inspects the joint between two blocks with a magnifying glass; the Professor (black-and-white spiky hair, glasses, white coat, black tie) points at the blueprint. No text, no numbers, no logos. Keep each character consistent with the attached reference images.
```
