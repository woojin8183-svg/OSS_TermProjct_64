<<<<<<< HEAD
# Blackjack AI & Playstyle Analyzer

AI 프로그래밍 강의에서 random모듈을 배우고 가볍게 블랙잭파일을 만든적이 있습니다. 이번 기회에 퀄리티를 높이고 재대로 완성하고파 만들어봤습니다. 구조를 다시 정리하고 코드를 개선하는 일은 제가 직접하고 gui 부분에서는 ai의 도움을 받았습니다.

기존 콘솔 기반 블랙잭 실습 코드를 모듈화(`card_playing`, `blackjack`, `ai_analyzer`, `gui`, `operate`)하고, `tkinter` GUI와 플레이어 의사결정 분석(정확도·리스크 감수·수익 추구 지표 및 플레이 스타일 분류) 기능을 추가한 오픈소스 블랙잭 프로젝트입니다.

## 주요 기능
- **블랙잭 게임 로직 (`card_playing.py`, `blackjack.py`)**: 52장 카드 덱 구성 및 셔플, 에이스(1/11) 점수 계산, 버스트 판정, 딜러 턴(17 이상까지 드로우) 진행
- **GUI 화면 및 실행 (`gui.py`, `operate.py`)**: 초기 시드머니 설정, 라운드별 베팅 입력, `HIT` / `STAY` 조작, 카드·점수·잔액·전적 및 `Game Log` 표시
- **AI 지표 및 스타일 분석 (`ai_analyzer.py`)**:
  - **의사결정 정확도 (`Accuracy`)**: 기준 전략과 실제 선택의 일치율(%) 계산
  - **리스크 감수 정도 (`Risk Tolerance`)**: 위험 구간(12점 이상)에서의 `HIT` 비율과 잔액 대비 베팅 비율 반영(0~100)
  - **수익 추구 정도 (`Profit Pursuit`)**: 수익률과 베팅 적극성을 반영한 지수(0~100)
  - **플레이 스타일 (`Playstyle`)**: 계산된 지표를 바탕으로 성향 분류
  - **AI 코멘트 ON/OFF**: 플레이 도중 체크박스로 Hugging Face 기반 코멘트 기능을 켜고 끌 수 있으며, `transformers` 미설치 환경에서도 기본 게임과 수치 지표 기능은 정상 동작

## 프로젝트 구조
- `operate.py`: 실행 진입점
- `gui.py`: `tkinter` GUI 및 이벤트 처리
- `blackjack.py`: 라운드 진행 및 승패 판정
- `card_playing.py`: 덱 생성, 드로우, 점수 계산
- `ai_analyzer.py`: 추천 행동, 지표 계산, 플레이 스타일 분석 및 선택적 Hugging Face 코멘트
- `README.md`: 프로젝트 설명, 실행 안내, 출처 및 라이선스

## 실행 안내
1. **기본 환경 준비**: Python 3.10 이상 환경에서 실행합니다. `tkinter`, `statistics`, `random`은 Python 표준 라이브러리이므로 별도 설치 없이 사용할 수 있습니다.
2. **프로그램 실행**: 본인 프로젝트 폴더에서 아래 명령어를 실행합니다.


초기 시드머니를 설정한 뒤 `Bet` 입력 후 `Start Round`를 누르고, `HIT` / `STAY` 버튼으로 라운드를 진행하면 우측 영역에서 지표와 플레이 스타일을 확인할 수 있습니다.
3. **AI 코멘트 기능 사용 시 (선택)**: 플레이 도중 `AI Comment` 체크박스를 켜려면 `transformers` 및 백엔드 프레임워크(`torch` 등)가 설치되어 있어야 합니다. 미설치 상태에서도 게임과 수치 지표 분석은 그대로 동작합니다.


## 출처 및 라이선스

* **Python 표준 라이브러리** (Python Software Foundation License, https://docs.python.org/3/license.html)

* **외부 오픈소스 라이브러리 및 모델 (선택적 AI 코멘트 기능)**
* Hugging Face `transformers`: https://huggingface.co/docs/transformers (Apache-2.0 License, https://github.com/huggingface/transformers/blob/main/LICENSE)
* 기본 설정 모델 `gpt2`: https://huggingface.co/openai-community/gpt2 (MIT License, https://huggingface.co/openai-community/gpt2/blob/main/LICENSE)
=======
# OSS_TermProjct_64

심우진:기존 콘솔 블랙잭 코드를 card_playing, blackjack, ai_analyzer, gui, operate로 모듈화해 tkinter GUI와 의사결정 정확도·리스크 감수·수익 추구 지표 분석을 구현했으며, 플레이 도중 Hugging Face 기반 AI 코멘트 기능을 ON/OFF 할 수 있다.

이현채

김상호

홍지민
>>>>>>> ec4af421fb0b98388cd727cfad496676ff861807
