# TODO - 정확도 외 분석 (Grad-CAM, 증강 ablation, reject)

- 등록 일시: 2026-12-12 10:55 (KST)
- 작성자: 사용자
- 에이전트: Claude Code
- 진행 시점: 모델 선정 후

## 목표
- (셀 추가됨, GPU에서 실행 필요) test 오분류 이미지 Grad-CAM으로 시간대·조명 단서 의존 여부 확인(seed 100에서 crumpled 14장 오분류)
- 정확도 외 지표 비교, Grad-CAM, 증강 ablation, 불확실(reject) 임계값, 분포 밖 테스트
- 관찰: 모든 범위에서 crumpled recall이 0.67~0.77로 낮음(데이터·분할 문제 가능성)

## 참고
- todo-list 한 줄 요약: 목록 참고

## 추가(2026-12-12)
- 두 클래스를 같은 장소·조명에서 새로 촬영해 새 test 구성(현 test는 이미 한 번 평가해 튜닝에 쓰면 오염됨). 세션 분할 후에도 train/val 조명이 비슷한 한계가 남음
