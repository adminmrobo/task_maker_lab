# 「과제 실습 연구실 — AI 캐릭터 3종 퀘스트」 이미지 제작 명세서

> 대상 페이지: `guide.html` · **2026-12-01 표지 받음·반영 완료** (`assets/img/cover_task01.webp` 1600×900, 212 KB · og 미리보기도 교체).
> 받은 그림은 `assets/img/cover_task01.webp`(1600×900, 220 KB 이하)로 넣고, `build/build_guide.py`의 `cover()`에서 그림을 쓰도록 바꾼다.

## 1. 그림체와 고정 외형

- 그림체: **16비트 RPG 픽셀아트.** 가로 1600 이상에서 직접 그린, 픽셀이 작고 촘촘한 그림(얼굴·손·소품이 세밀하게). 작은 격자로 그린 뒤 확대한 큰 네모 블록 그림은 쓰지 않는다.
- 배경: 밝은 낮의 연구실, 흰색 위주. 어두운 밤 분위기는 쓰지 않는다.
- 캐릭터 외형은 연구실 식구 표정 라이브러리의 기본형을 그대로 따른다(아래 참고 그림 첨부).
- 등장인물은 모두 성인 연구원이다. 글자·로고·워터마크는 넣지 않는다.

## 2. 필요한 그림 전체

| 키 | 비율 | 용도 | 상태 |
|---|---|---|---|
| `cover_task01` | 16:9 | 페이지 맨 위 글 표지, 공유 미리보기(og)도 여기서 자른다 | 새로 그림 |
| 캐릭터 얼굴 96px | 1:1 | 말풍선·등장인물 | 캐릭터 팩 재사용(`assets/chars/`) |

## 3. 새로 그릴 그림 — `cover_task01`

**첨부할 참고 그림**: 박사·조수 하루·인턴 시아·인턴 모아·초파리 연구원·주판봇 기본형 시트 각 1장 (저장소 `adminmrobo/fruitfly-lab-expressions`의 `refs/original/`, `images/_sheets/`)

```
16:9 horizontal illustration, 16-bit RPG pixel art drawn directly at 1600px width or more,
small dense pixels with fine detail on faces, hands and props (not upscaled chunky blocks).
Bright daytime research lab with white walls and a large whiteboard.
In the center, three easels or display boards show three character design sheets side by side:
left board (teal frame) a fashion model turnaround sheet, middle board (orange frame) a simple flat cute mascot,
right board (purple frame) an anime-style streamer character sheet with small expression faces.
The doctor stands on the left pointing at the boards like a quest officer;
the abacus robot (Jupanbot) holds a glowing abacus calculating; the fruit-fly researcher holds a clipboard checking.
Assistant Haru stands in front of the teal board, intern Sia in front of the orange board, intern Moa in front of the purple board,
each giving a thumbs-up. Keep all six characters exactly as in the attached reference sheets.
All characters are adults. No text, no letters, no logos, no watermark.
```

## 4. 일관성 지침

- 세 보드의 색은 페이지의 미션 색과 같게: MISSION 1 청록 `#028090`, MISSION 2 주황 `#D9822B`, MISSION 3 보라 `#7B61C9`.
- 보드 위의 캐릭터 시트는 예시 캐릭터(세나·모미·노바)를 그대로 그리지 않고 단순한 실루엣 수준으로 둔다(학생이 따라 그리지 않게).

## 5. 넘겨받은 뒤 처리

1. `LANCZOS`로 1600×900 WebP(220 KB 이하)로 줄여 `assets/img/cover_task01.webp`에 넣는다.
2. 공유 미리보기는 표지에서 1200×630으로 잘라 `assets/og/guide.jpg`를 바꾼다.
3. 페이지에는 px-fix v1 보정 코드가 이미 있으므로 `image-rendering`을 직접 지정하지 않는다.

## 6. 체크리스트

- [ ] 2배로 확대해도 얼굴·손·소품이 세밀하다(큰 네모 블록이 아니다)
- [ ] 여섯 캐릭터가 참고 그림과 같은 외형이다
- [ ] 글자·로고가 없다
- [ ] 1600×900 WebP 220 KB 이하
