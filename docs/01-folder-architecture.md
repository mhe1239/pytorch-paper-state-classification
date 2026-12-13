# 1) 폴더 아키텍처

종이 상태 분류(crumpled vs flat) 프로젝트의 폴더 책임을 정의한다.

```txt
root
├─ AGENTS.md / CLAUDE.md          # 에이전트 작업 규약 (CLAUDE.md는 AGENTS.md를 가져옴)
├─ README.md                      # 프로젝트 소개·실행 방법
├─ setup.bat, requirements*.txt   # 환경 세팅
├─ notes/                         # 기존 문서: setup.md(환경 세팅), 수정사항.md
├─ tools/                         # 노트북과 독립인 보조 스크립트: notify_summary.py (summary.json 생성 시 Telegram 알림)
├─ docs/                          # ✅ AI 에이전트 컨텍스트 폴더 (Austin Docs Architecture)
│  ├─ 01-folder-architecture.md
│  ├─ 02-specs.md
│  ├─ 03-product-plan.md
│  ├─ lecture-report.md           # 강의 제출용 보고서 초안
│  ├─ presentation-guide.md       # 발표자료 제작자용 안내서
│  ├─ reports/                    # 완료 작업·결정사항 기록
│  └─ todo/                       # 지금 못 하는 후속 작업
└─ src
   ├─ data/custom/train/{crumpled,flat}   # 직접 촬영 이미지 (val은 코드가 분할)
   ├─ data/custom/test/{crumpled,flat}    # 촬영 세션 단위로 따로 뺀 최종 평가용(1회만 평가)
   ├─ data/custom/test_new/{crumpled,flat}  # 새로 촬영한 최종 평가용(학습·튜닝에 쓰지 않음, 1회만 평가)
   ├─ models/
   │  ├─ paper_transfer_learning.ipynb    # 학습·평가·비교 실험 노트북 (유일한 실행 진입점)
   │  └─ pythonlibs/torch_lib1/           # 학습 보조 함수 (git 추적됨)
   └─ log/
      ├─ training.log                     # 학습 로그 (이어쓰기)
      └─ runs/<시작시각>[_접미사]/        # 실행별 결과: run.json, cm_val.png, curve_*.png
```

- `notes/`(환경 세팅 등 기존 문서)와 `docs/`(에이전트용 맥락·기록)는 역할이 다르다. 새 맥락·기록 문서는 `docs/`에만 둔다.
- `src/log/runs/`의 실험 묶음 폴더: `<시각>_seeds`(VGG 범위 비교 seed 반복), `<시각>_models`(모델 비교).
- `venv/`, `pythonlibs/` 중 `torch_lib1` 밖의 파일, `*.pth`는 git에 올리지 않는다(`.gitignore`).
