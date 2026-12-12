# 3) 제품·연구 범위

## 목표
구겨진 종이(`crumpled`)와 펼쳐진 종이(`flat`)를 구분하는 2클래스 이미지 분류. 강의(컴퓨터비전) 과제·실험 프로젝트이며 사용자는 작성자 본인.

## 범위
- 포함: 전이학습 fine-tuning 범위 비교(head/last_block/all), 모델 비교(ResNet, DenseNet, ConvNeXt, Swin, MobileNet vs VGG19-BN), 평가 지표(accuracy, 혼동행렬, 클래스별 P/R/F1), 재현 가능한 실행 기록
- 제외(현재): 서비스 배포, 모델 직접 설계, ImageNet 외 사전학습 데이터

## 후속 방향 (`todo/` 참고)
- 촬영 세션 단위 group split과 별도 test 폴더(마지막 1회 평가)
- Grad-CAM, 증강 ablation, 불확실(reject) 임계값, 분포 밖 테스트
