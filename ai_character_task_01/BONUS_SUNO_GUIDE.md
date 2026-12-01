# [부록 · 보너스] 캐릭터 테마송 만들기 — Suno 음악 생성 가이드

> **과제가 아닌 보너스입니다.** MISSION 1~3을 마친 뒤, 내가 만든 캐릭터에게 '소리'를 붙여 봅니다.
> 퀘스트 배정실에서 학번을 넣으면 **BONUS 카드**(곡 용도 · 장르 · 템포 · 보컬 · 길이)가 함께 나옵니다.
> 세나·모미·노바 프롬프트와 같은 생각 — **"설계표를 먼저 쓰고, 항목별로 채운다"** — 을 음악에 옮깁니다.

---

## 1. 왜 캐릭터에 음악을 붙이나

- 5장의 브랜딩 자산은 그림만이 아닙니다. 광고 징글, 방송 오프닝 음악처럼 **소리도 브랜드를 기억하게 하는 자산**입니다.
- 패션몰 모델에게는 런웨이 BGM, 마스코트에게는 짧은 광고 징글, 버튜버에게는 방송 오프닝·엔딩 테마가 어울립니다.
- 그림 프롬프트에서 배운 원칙이 그대로 통합니다. **낱말 하나("신나는 노래")보다 항목별 숫자와 구조(장르·BPM·악기·곡 구성)**를 적으면 다시 만들어도 같은 분위기가 나옵니다.

## 2. Suno 기본 (2026년 12월 기준 · 화면 이름은 바뀔 수 있음)

| 항목 | 내용 |
|---|---|
| 접속 | suno.com (구글 계정 등으로 로그인) |
| 모델 | v6 계열 — v6 · v6-wild(유료 플랜), v6-mini(모든 플랜) |
| 간단 입력 | 한 줄 설명만 넣으면 가사·멜로디·편곡을 알아서 만든다 |
| 직접 입력(Custom/Advanced) | **Title**(곡 제목) · **Style**(장르·분위기·악기·BPM) · **Lyrics**(가사 + 구조 태그) 세 입력란을 따로 채운다 — **이번 보너스는 이 방식으로** |
| 구조 태그 | 가사 안에 `[Intro]` `[Verse]` `[Pre-Chorus]` `[Chorus]` `[Bridge]` `[Outro]`, 연주곡이면 `[Instrumental]` |
| 이용 권리 | 무료 플랜으로 만든 곡은 **개인·비상업적 용도만** 가능(곡의 소유권은 Suno). 직접 쓴 가사는 내 것 |

> 수업 제출·발표는 비상업적 이용입니다. 유튜브 수익 창출, 판매처럼 돈을 버는 데 쓰려면 유료 플랜 조건을 따로 확인하세요.

## 3. 곡 설계표 → 세 입력란

그림의 JSON 모듈처럼, 먼저 **곡 설계표**를 채우고 그 내용을 Suno의 세 입력란으로 옮깁니다.

```json
{
  "song_for": "MISSION 3 버튜버 '노바'의 방송 오프닝 테마",
  "character_link": "달 궤도 정거장의 심야 라디오 DJ, 차분하고 다정한 성격",
  "genre": "City Pop",
  "tempo_bpm": 104,
  "mood": ["warm", "nostalgic", "night-time", "cozy"],
  "instruments": ["electric piano", "slap bass", "soft synth pads", "clean guitar"],
  "vocal": "soft female vocal, gentle and breathy",
  "length": "1분",
  "structure": ["Intro", "Verse", "Chorus", "Outro"],
  "must_avoid": ["실존 가수·곡 이름", "다른 노래 가사 베끼기", "과한 효과음"]
}
```

| 설계표 항목 | Suno 입력란 | 적는 법 |
|---|---|---|
| genre · tempo_bpm · mood · instruments · vocal | **Style** | 쉼표로 이어 쓰기. 장르를 맨 앞에, BPM은 숫자로 |
| structure + 가사 | **Lyrics** | 구조 태그 아래 가사. 짧은 곡일수록 태그 수를 줄인다 |
| song_for | **Title** | 캐릭터 이름이 들어간 짧은 제목 |
| must_avoid | (입력하지 않음) | 스스로 지키는 규칙. 실존 가수 이름은 Style에 쓰지 않는다 |

## 4. 예시 ① — 노바의 방송 오프닝 테마 (보컬 · 1분)

**Title**
```
Moonlight Frequency (Nova's Opening)
```

**Style**
```
city pop, 104 bpm, warm nostalgic night-time mood, electric piano, slap bass, soft synth pads, clean guitar, soft female vocal, gentle and breathy, radio show opening
```

**Lyrics** (예시로 새로 쓴 가사)
```
[Intro]
(soft synth pads, radio static fades in)

[Verse]
달빛 주파수 맞춰 둔 밤
오늘 하루도 수고했어요
작은 정거장 창가에 앉아
너의 이야기 기다릴게

[Chorus]
노바 노바, 문라이트 라디오
지친 마음 내려놓고 쉬어 가요
노바 노바, 문라이트 라디오
오늘 밤도 함께 있어 줄게

[Outro]
(electric piano fades out)
```

## 5. 예시 ② — 세나의 런웨이 BGM (연주곡 · 30초)

**Title** `Sena Runway Walk`
**Style**
```
minimal house, 122 bpm, clean modern fashion runway mood, deep bass, crisp hi-hats, soft plucked synth, no vocals
```
**Lyrics**
```
[Intro]
[Instrumental]
[Drop]
[Instrumental]
[Outro]
```

## 6. 예시 ③ — 모미의 카페 광고 징글 (보컬 · 30초 이하)

**Title** `Momi Coffee Jingle`
**Style**
```
cute acoustic jingle, 112 bpm, bright warm cafe mood, ukulele, glockenspiel, hand claps, cheerful female vocal, short catchy hook
```
**Lyrics**
```
[Intro]
(ukulele)

[Chorus]
모미 모미, 따뜻한 한 잔
오늘도 웃게 하는 커피 한 잔

[Outro]
모미!
```

## 7. 고칠 때도 '부분 수정'

그림처럼 음악도 **통째로 다시 만들기보다 한 항목씩** 고칩니다.

| 들어 보니 | 고칠 곳 | 예 |
|---|---|---|
| 너무 빠르다·느리다 | Style의 BPM 숫자 | `104 bpm` → `92 bpm` |
| 분위기가 다르다 | Style의 mood 낱말 | `energetic` → `calm, cozy` |
| 가사 발음이 뭉개진다 | Lyrics 줄 길이 | 한 줄을 짧게, 반복 후렴 넣기 |
| 곡이 길다 | Lyrics 구조 태그 | `[Verse]` 하나 빼기 |
| 목소리가 안 맞는다 | Style의 vocal | `soft female vocal` → `bright male vocal` |

## 8. 보너스 제출 (선택)

| 파일 | 내용 |
|---|---|
| `학번_BONUS_theme.mp3` | Suno에서 내려받은 곡 |
| `학번_BONUS_song.md` | BONUS 퀘스트 조건 → 곡 설계표 → Title·Style·Lyrics(최종) → 고친 내용 한두 줄 |

## 9. 조건끼리 어긋나 보일 때

학번으로 뽑힌 조건이 서로 어울리지 않아 보일 수 있습니다. 조건을 버리지 말고 **둘 다 살리는 방법**을 찾습니다. 이것도 설계 연습입니다.

| 예 | 이렇게 |
|---|---|
| 런웨이 BGM(연주 위주) + 남녀 듀엣 | 연주 중심에 짧은 후렴 한 줄이나 허밍만 두 목소리로 |
| 30초 + 시네마틱 오케스트라 | `[Intro]` 없이 바로 큰 소리로 시작해 `[Outro]`로 짧게 끝내기 |
| 광고 징글 + 느린 템포 | 느려도 이름이 들어간 후렴을 두 번 반복 |

## 10. 꼭 지킬 것

- **실존 가수·그룹·곡 이름을 Style이나 Title에 넣지 않습니다.** "○○ 스타일로"가 아니라 장르·악기·BPM으로 적습니다.
- **다른 노래 가사를 붙여 넣지 않습니다.** 가사는 직접 쓰거나, AI가 쓴 초안을 내 말로 고쳐 씁니다.
- 무료 플랜으로 만든 곡은 수업·개인 용도로만 씁니다.
- 퀘스트의 캐릭터와 이어지게 만드세요. 곡만 따로 노는 테마송은 브랜드 자산이 되지 않습니다.

---

참고: Suno 공식 안내(suno.com 도움말 Rights & Ownership, 2026), Suno v6 발표(2026-09-09)
