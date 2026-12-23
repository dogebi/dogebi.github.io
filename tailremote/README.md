# tailremote — 영상 해부 노트

`https://youtu.be/RIp1QtIywLQ` (코드깎는노인, 「컴퓨터 원격제어앱 끝판왕이 등장했습니다」) 4개 언어 해부 페이지.

- `index.html` ko, `en/` `zh/` `ja/` — `scripts/build.py` 한 곳에서 생성 (문구는 `scripts/texts.py`).
- 모든 그림은 인라인 SVG 재구성. 사진·영상 캡처 프레임 없음.
- `out/`, `src/` 는 작업 산출물이며 `.gitignore` 로 저장소에서 제외한다.
- 빌드: `python3 scripts/build.py` → 로컬 확인: `python3 -m http.server 8791`

원본 영상의 권리는 코드깎는노인에게 있다. 문제가 되면 요청 시 즉시 내린다.
