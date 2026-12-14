# 작업 기록 - 저장 모델 2개의 data/custom/new 검증 노트북

> 파일명: `261214-1700-01-new-check-notebook.md`

- 일시: 2026-12-14 17:00 (KST)
- 작성자: mhe1239
- 에이전트: Claude Code
- 작업 유형: 기능 추가/실험

## 요약
- `20261213_205107_export`의 SGD·AdamW 모델(convnext_tiny, seed 42)을 `data/custom/new` 14장(crumpled 7, flat 7)으로 평가하는 노트북을 추가했다. CPU로 실행했다.
- 결과: SGD 8/14(0.571), AdamW 11/14(0.786). 두 모델 모두 crumpled 7/7, flat은 SGD 1/7, AdamW 4/7.

## 결정사항
- 학습 노트북과 분리해 `paper_state_check_new.ipynb`를 따로 두었다. 모델 로드·추론만 하므로 GPU 없이 돌고, 학습 노트북 상태에 영향을 주지 않는다.
- 전처리는 학습 노트북의 `test_transform`(Resize 256, CenterCrop 224, ImageNet 정규화)을 그대로 썼다. 학습 때와 입력이 달라지면 비교가 무의미해지기 때문이다.
- Grad-CAM 타깃은 crumpled 점수로 했다. 오분류 flat에서 "어디를 보고 crumpled라 했는지"를 보기 위해서다.

## 변경 범위
- 노트북 셀 5개: 모델·데이터 로드, 예측·혼동행렬·표, 전체 예측 이미지, 오분류 flat Grad-CAM.
- 산출 이미지(`predictions.png`, `gradcam_wrong.png`)는 `src/log/runs/20261213_205107_export/check_new/`에 저장했다. 커밋하지 않았다(untracked).

## 주요 변경 파일
- `src/models/paper_state_check_new.ipynb` (신규)

## 리스크/이슈
- 표본이 14장(flat 7장)이라 SGD/AdamW 차이는 우연일 수 있다.
- 두 모델 공통 오분류: flat 111335, 111417, 111428(111428은 둘 다 crumpled 0.98 이상).
- Grad-CAM 관찰(추정): 일부는 종이 밖·가장자리, 일부는 필기 밀집 영역에 반응했다. 필기 밀도를 주름으로 본 것으로 보이나 확인하지 않았다.
- 노트북을 Jupyter로 직접 열어 실행하지는 않았다(환경에 jupyter 없음). 셀 코드를 파이썬으로 실행해 확인했다.

## 다음 작업
- 오분류 원인 확인(필기 밀도, 밝기), 필기 많은 flat을 train에 추가한 재학습, class weight, 임계값 조정 중 방향 결정.

## 참고
- 관련 문서: `docs/todo/fold-data-retest.md`, `docs/todo/extra-analysis.md`
