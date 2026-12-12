# 종이 상태 분류 (crumpled vs flat)

구겨진 종이(`crumpled`)와 펼쳐진 종이(`flat`)를 구분하는 이미지 분류 프로젝트입니다.
ImageNet으로 학습된 **VGG-19-BN**을 전이학습(transfer learning)해 2클래스 분류기로 사용합니다.

## 폴더 구조

```
src/
├── data/
│   ├── custom/train/{crumpled,flat}/    # 직접 촬영한 학습 이미지
│   └── external/{train,val}/            # 외부 데이터 (선택)
├── models/
│   └── paper_transfer_learning.ipynb    # 학습·평가 노트북
└── log/training.log                     # 학습 로그 (실행 시 생성)
_docs/
└── setup.md                             # 개발 환경 초기 세팅
```

## 환경 세팅

Windows + PyTorch 환경 구축 방법은 [_docs/setup.md](_docs/setup.md)를 참고하세요.

```powershell
.\setup.bat
```

## 실행

1. `src/models/paper_transfer_learning.ipynb`를 열고 커널을 `CV_venv`로 선택합니다.
2. 위에서부터 셀을 차례로 실행합니다.
   - 첫 실행 시 보조 함수 저장소 [`wikibook/pythonlibs`](https://github.com/wikibook/pythonlibs)를 자동으로 클론합니다.
   - `src/data/custom/train`의 이미지를 seed 고정으로 train/val(8:2)로 나눕니다.
3. 학습이 끝나면 가중치가 `vgg19_bn_paper.pth`로 저장됩니다.

## 모델

| 항목 | 값 |
|------|----|
| 백본 | `torchvision.models.vgg19_bn` (ImageNet 가중치) |
| 학습 범위 | 마지막 출력층 `classifier[6]`만 학습, 나머지 고정 |
| 입력 | 224×224, ImageNet 평균/표준편차 정규화 |
| 증강 | `RandomResizedCrop(scale=0.6~1.0)`, 좌우·상하 뒤집기, `ColorJitter` |
| 손실 / 최적화 | `CrossEntropyLoss` / SGD (`lr=0.001`) |

## Git 커밋 규칙

> 최종 모델 선정 이후부터 적용합니다.
> **한 커밋당 변경사항은 무조건 한 가지만!**

형식: `타입: 변경 내용` (예: `feat: 학습 셀에 Epoch 로그 출력 추가`)

| 타입 | 이름 | 내용 |
|------|------|------|
| `feat` | 새로운 기능 | 새로운 기능 추가에 대한 커밋 |
| `fix` | 버그 수정 | 버그 수정에 대한 커밋 |
| `build` | 빌드 시스템 | 빌드 관련 파일 수정 / 모듈 설치 또는 삭제에 대한 커밋 |
| `chore` | 기타 자잘한 수정 | 그 외 자잘한 수정에 대한 커밋 |
| `docs` | 문서 수정 | 문서 수정에 대한 커밋 |
| `style` | 코드 스타일 | 코드 스타일 혹은 포맷 등에 관한 커밋 (코드 내용 변경 X) |
| `refactor` | 리팩토링 | 코드 리팩토링 (기능 변경 X)에 대한 커밋 |
| `test` | 테스트 코드 | 테스트 코드 수정에 대한 커밋 |
| `perf` | 성능 개선 | 성능 개선에 대한 커밋 |
