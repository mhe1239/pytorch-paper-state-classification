# 종이 상태 분류 (crumpled vs flat)

구겨진 종이(`crumpled`)와 펼쳐진 종이(`flat`)를 구분하는 2클래스 이미지 분류 프로젝트입니다(컴퓨터비전응용 강의 프로젝트).
ImageNet 사전학습 모델을 전이학습·파인튜닝하고, 직접 촬영한 사진으로 학습·평가합니다.

## 최종 구성과 결과

| 항목 | 값 |
|------|----|
| 모델 | `convnext_tiny` (ImageNet 사전학습), 전체 파인튜닝(`all`) |
| 옵티마이저 | SGD momentum 0.9, 학습률 헤드 1e-3 / 몸통 1e-4, weight decay 0 |
| 학습 | 10에폭, batch 10, 스케줄러 없음, 마지막 에폭 모델로 평가 |
| 입력·증강 | 224×224, ImageNet 정규화 / `RandomResizedCrop(0.6~1.0)`, 좌우·상하 뒤집기, `ColorJitter` |
| 세션 분리 test (n=76) | 0.846 ± 0.033 (seed 3개) |
| 새로 촬영한 test_new (n=73) | **0.653 ± 0.070** (seed 3개, Wilson 95% [0.543, 0.756]) — 최종 성능 |

- 뚜렷한 구김은 잘 잡지만 약한 구김·접힘을 flat으로 보는 경향이 있어 새 촬영 데이터에서 성능이 떨어집니다. seed에 따라 편향 정도가 크게 다릅니다.
- 밝기 차이는 주원인이 아님을 확인했고, 나머지 원인(약한 구김, 글씨 질감 의존, 그림자·반사, 라벨 노이즈)은 가설 단계입니다.
- 옵티마이저는 사전 규칙(기준선보다 3%p 이상 높고 1위의 1 std 밖일 때만 교체)에 따라 SGD를 유지했습니다. 한때 AdamW로 교체했다가 규칙과 다른 판단이어서 되돌렸고, 그 구성의 test_new 0.630 ± 0.027은 참고로 남겼습니다. test_new는 이 때문에 두 번 평가했습니다.
- 스케줄러(cosine, StepLR)는 none과 차이가 없어 사용하지 않고, 에폭도 40에폭 탐색에서 10에폭을 유지했습니다. 증강 후보 `jit_gray_blur`는 val에서 규칙을 넘었지만 test_new 재평가 없이 채택하지 않았습니다.
- 평가 원칙: 촬영 세션 단위 분할, 결과를 보기 전에 판정 규칙 고정, seed 반복 mean ± std, test·test_new는 학습·선택에 쓰지 않음.

자세한 과정과 수치는 [docs/lecture-report.md](docs/lecture-report.md), 규칙·설정은 [docs/02-specs.md](docs/02-specs.md), 작업 기록은 [docs/reports/](docs/reports/)에 있습니다.

## 폴더 구조

```
src/
├── data/
│   ├── custom/train/{crumpled,flat}/    # 직접 촬영한 학습 이미지 (val은 코드가 세션 단위로 분할)
│   ├── custom/test/{crumpled,flat}/     # 촬영 세션 단위로 분리한 test
│   ├── custom/test_new/{crumpled,flat}/ # 새로 촬영한 최종 평가용 (학습·튜닝에 쓰지 않음)
│   └── external/                        # 외부 데이터 (선택)
├── models/
│   ├── paper_transfer_learning.ipynb    # 학습·평가·비교 실험 노트북 (실험 진입점)
│   ├── paper_state_check_new.ipynb      # 저장한 모델로 추가 사진을 예측·Grad-CAM하는 노트북 (CPU 가능)
│   └── pythonlibs/torch_lib1/           # 학습 보조 함수
└── log/
    ├── training.log                     # 학습 로그 (이어쓰기)
    └── runs/<시각>[_접미사]/            # 실행별 결과 (run.json, 혼동행렬, 학습 곡선 등)
docs/                                    # 사양·계획·보고서·TODO (AI 에이전트 컨텍스트 겸용)
tools/notify_summary.py                  # 요약 결과 알림 보조 스크립트
notes/setup.md                           # 개발 환경 초기 세팅
```

모델 가중치(`*.pth`)와 가상환경(`venv/`)은 git에 올리지 않습니다.

## 환경 세팅

Windows + PyTorch 환경 구축 방법은 [notes/setup.md](notes/setup.md)를 참고하세요.

```powershell
.\setup.bat
```

NVIDIA GPU가 있으면 `requirements.txt`(CUDA 12.8), 없으면 `requirements-cpu.txt`로 설치합니다.
학습·비교 실험은 GPU(cuda/xpu)가 있어야 현실적인 시간에 끝납니다. CPU에서는 저장한 가중치의 추론·검증만 권장합니다.

## 실행

1. `src/models/paper_transfer_learning.ipynb`를 열고 커널을 `CV_venv`로 선택합니다.
2. 위에서부터 셀을 차례로 실행합니다.
   - 첫 실행 시 보조 함수 저장소 [`wikibook/pythonlibs`](https://github.com/wikibook/pythonlibs)를 자동으로 클론합니다.
   - `src/data/custom/train`의 이미지를 촬영 세션 단위·seed 고정으로 train/val로 나눕니다.
3. 뒤쪽 셀은 비교 실험(범위·모델·옵티마이저·스케줄러·증강·에폭·정규화)과 최종 평가입니다. 각 마크다운 셀에 설계와 판정 규칙이 적혀 있고, 앞의 `make_split`, `build_model` 정의 셀을 먼저 실행해야 합니다.
4. 결과는 `src/log/runs/`와 `src/log/training.log`에 쌓입니다.

## 문서 읽는 순서

`docs/01-folder-architecture.md`(폴더 책임) → `docs/02-specs.md`(규칙·설정·결정) → `docs/03-product-plan.md`(범위) → `docs/todo/00-todo-list.md`(후속 작업).
작업을 마치면 결정사항과 변경 범위를 `docs/reports/`에 남깁니다.

## Git 커밋 규칙

> **한 커밋당 변경사항은 한 가지만 합니다.**

형식: `타입: 변경 내용` (예: `feat: 학습 셀에 Epoch 로그 출력 추가`)

| 타입 | 이름 | 내용 |
|------|------|------|
| `feat` | 새로운 기능 | 새로운 기능 추가에 대한 커밋 |
| `fix` | 버그 수정 | 버그 수정에 대한 커밋 |
| `build` | 빌드 시스템 | 빌드 관련 파일 수정 / 모듈 설치 또는 삭제에 대한 커밋 |
| `chore` | 기타 자잘한 수정 | 그 외 자잘한 수정에 대한 커밋 |
| `docs` | 문서 수정 | 문서 수정에 대한 커밋 |
| `data` | 실험 결과 | `src/log/runs/` 등 실험 결과 추가에 대한 커밋 |
| `style` | 코드 스타일 | 코드 스타일 혹은 포맷 등에 관한 커밋 (코드 내용 변경 X) |
| `refactor` | 리팩토링 | 코드 리팩토링 (기능 변경 X)에 대한 커밋 |
| `test` | 테스트 코드 | 테스트 코드 수정에 대한 커밋 |
| `perf` | 성능 개선 | 성능 개선에 대한 커밋 |
