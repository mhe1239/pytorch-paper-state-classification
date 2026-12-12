# 작업 기록 - GPU 결과 정리와 모델 선정

- 일시: 2026-12-12 13:30 (KST)
- 작성자: 사용자
- 에이전트: Claude Code
- 작업 유형: 결정

## 요약
- GPU 실행 결과(`src/log/runs/20261212_104844_seeds`, `20261212_111324_models`)로 선정 규칙을 적용해 **convnext_tiny + all(전체 fine-tuning)** 을 선정했다.

## 결정사항
- 승자: convnext_tiny|all, val acc 0.944 ± 0.025 (seed 42/100/2026: 0.917/0.950/0.967). 2위 swin_t|head 0.856과 8.8pp 차이로 1 std(2.5pp) 밖이라 파라미터·추론 ms 기준으로 바꾸지 않는다.
- VGG19-BN 범위 비교(seed 3개): head 0.783±0.017, last_block 0.822±0.035, all 0.872±0.035.
- convnext_tiny|all의 crumpled recall은 세 seed 모두 0.933(30장 중 28장). VGG19-BN은 0.67~0.77이었다.
- 10개 조합 mean: convnext|head 0.844, densenet121|all 0.833(±0.076), swin_t|all 0.828, densenet121|head 0.811, resnet18|all 0.800, mobilenet_v3_small|all 0.778, resnet18|head 0.778, mobilenet_v3_small|head 0.772.

## 변경 범위
- 문서만 변경(보고서 추가, TODO 완료 처리). 코드 변경 없음.

## 주요 변경 파일
- `docs/reports/261212-1330-01-model-selection-convnext.md`, `docs/todo/00-todo-list.md`, `docs/todo/gpu-run-seed-model.md`(삭제)

## 리스크/이슈
- val 60장, 최종 에폭 모델 기준. 같은 촬영 세션이 train/val에 섞였을 수 있어 점수가 높게 나왔을 가능성이 있다.
- 추론 ms는 GPU PC 기준. test 평가는 아직 하지 않았다.
- convnext_tiny|all이 매 분할마다 crumpled 2장을 놓쳤다. 같은 샘플인지는 미확인.

## 다음 작업
- `group-split-test-set.md`: group split과 test 1회 평가(convnext_tiny|all로)
- `extra-analysis.md`: Grad-CAM, 증강 ablation, reject 임계값, 분포 밖 테스트

## 참고
- 관련 문서: `docs/02-specs.md` 모델 선정 규칙
