# TODO - 스케줄러 비교 및 증강 맛보기 (튜닝 순서 후속)

- 등록 일시: 2026-12-12 14:25 (KST)
- 작성자: 사용자
- 에이전트: Claude Code
- 진행 시점: 옵티마이저·LR 비교 완료 후(기준선 sgd_base 확정)

## 목표
- 스케줄러 비교: sgd_base 기준, 에폭 10·스케줄러 없음 대비 효과 확인(seed 3개, val만, 선정 규칙은 옵티마이저 비교와 동일하게 결과 전 고정)
- 조명·배경 증강 맛보기(효과만 확인) → 증강 후 LR이 크게 흔들릴 때만 LR 재확인 → 증강 본 비교는 맨 끝
- 참고: adamw_b가 mean 최고(0.778)였으나 1 std 안이라 기각. 필요하면 seed를 늘려 재확인

## 참고
- 결과: `docs/reports/261212-1425-01-optimizer-compare-result.md`
- 증강 ablation 상세는 `extra-analysis.md`
