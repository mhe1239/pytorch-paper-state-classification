# TODO - 정확도 외 분석 (Grad-CAM, 증강 ablation, reject)

- 등록 일시: 2026-12-12 10:55 (KST)
- 작성자: 사용자
- 에이전트: Claude Code
- 진행 시점: 모델 선정 후

## 목표
- (우선) test 오분류 이미지 Grad-CAM으로 시간대·조명 단서 의존 여부 확인(seed 100에서 crumpled 14장 오분류)
- 정확도 외 지표 비교, Grad-CAM, 증강 ablation, 불확실(reject) 임계값, 분포 밖 테스트
- 관찰: 모든 범위에서 crumpled recall이 0.67~0.77로 낮음(데이터·분할 문제 가능성)

## 참고
- todo-list 한 줄 요약: 목록 참고
