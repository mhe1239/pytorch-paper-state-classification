# 2) 기술 스펙·구현 규칙

## 스택
- Python, PyTorch, torchvision, 노트북 커널 `CV_venv`(Windows, `setup.bat`로 구성)
- 모델: torchvision 사전학습(ImageNet) 모델 전이학습. 기준선은 VGG19-BN. 사전학습 데이터는 ImageNet 유지로 결정됨
- 학습은 GPU 컴퓨터에서 사용자가 직접 실행한다. **GPU(cuda/xpu)가 없으면 노트북을 실행하지 않는다**(정적 확인으로 대체하고 미실행을 보고)

## 학습·평가 규칙
- 입력 224×224. 평가 전처리 Resize(256)+CenterCrop(224), 학습은 RandomResizedCrop(224, 0.6~1.0)+좌우/상하 뒤집기+ColorJitter
- 분할: 세션 단위로 클래스당 30장 val(동수), 나머지 train. seed로 고정
- test: `data/custom/test`는 촬영 세션(파일명 타임스탬프, 1분 이상 간격이면 새 세션) 단위로 train/val과 분리한 것(crumpled 39, flat 37). 모델 선정이 끝난 뒤 선정 모델로 한 번만 평가하고, test 점수로 모델·에폭을 다시 고르지 않는다. val도 같은 세션 기준으로 나눈다(`group_split`: 세션 통째로 val에 넣고 클래스당 30장을 맞춤, 타임스탬프 없는 파일은 각각 1세션)
- 공통 설정: SGD momentum 0.9, 새 헤드 lr 0.001, 풀린 층 lr 1e-4, batch 10, 10에폭
- convnext_tiny|all 옵티마이저(2026-12-14 확정, 사전 규칙대로): SGD momentum 0.9, 헤드 lr 1e-3, 풀린 층 lr 1e-4, wd 0(sgd_base, 5 seed val 0.743 ± 0.085). adamw_b(5e-4/5e-5, wd 0.01)는 0.787 ± 0.061로 +4.3%p지만 1위 std(0.061) 안이라 규칙상 교체가 아니다. 2026-12-12에는 평균·최저·std를 보고 AdamW로 교체했으나 규칙과 다른 판단이어서 2026-12-14에 되돌렸다. 이후 튜닝(스케줄러·증강·에폭)의 기준선은 sgd_base
- 최종 점수는 **마지막 에폭 모델**의 val acc. val로 에폭·모델을 고르고 같은 val 점수를 최종 성능으로 쓰지 않는다
- val이 60장이라 3%p 안쪽 차이는 우연일 수 있다 → seed 반복(분할 seed 포함) mean ± std로 판단
- 옵티마이저·LR 비교(convnext_tiny|all, 노트북 마지막 셀): SGD/AdamW와 헤드·몸통 lr을 묶어 4설정(sgd_base, sgd_10x, adamw_a, adamw_b) x seed 3개, val만 사용. 튜닝 순서: 옵티마이저·LR → 스케줄러 → 조명·배경 증강 맛보기(효과만 확인) → (LR이 크게 흔들릴 때만 LR 재확인) → 증강 본 비교. 규칙(결과 전 고정): mean 최고가 기준선(sgd_base)보다 3%p 이상 높을 때만 교체, 1위와 1 std 안이면 기준선에 가까운 쪽
- 증강·정규화 맛보기(노트북 셀 28~29, AdamW 5e-4/5e-5 기준): base/jit/jit_gray_blur/jit_wd05 x seed 3개, val만 사용. 규칙(결과 전 고정): 1위가 base보다 3%p 이상이고 base가 1위의 1 std 밖일 때만 채택
- 스케줄러 비교(2026-12-13 설계, 결과 전 고정; 노트북 마지막 셀): convnext_tiny|all, AdamW 5e-4/5e-5, wd 0.01, 현재 증강, 10에폭 기준. 후보 none(기준선, 기존 `20261212_134852_optim`의 adamw_b run 재사용)/cosine(CosineAnnealingLR T_max=10, 에폭마다 step)/step(StepLR step_size=5, gamma=0.1) 3개만, 후보 추가 없음. seed 42/100/2026/7/777 5개(분할·학습 seed 동일, 기준선과 같은 분할·초기값). 스케줄러는 옵티마이저의 두 param group(헤드·몸통) lr 모두에 적용. val만 사용, test·test_new 사용 안 함. 규칙: 1위가 none보다 mean 3%p 이상 높고 none이 1위의 1 std 밖일 때만 "효과 있음", 아니면 "나아진다는 근거 없음, 스케줄러 없음 유지"(나빠졌다고 단정하지 않음). 결과가 효과 있음이어도 최종 모델(`adamw_s42/model.pth`)과 최종 성능(test_new 0.630)은 사용자가 정할 때까지 바꾸지 않는다. 채택해 재학습해도 test_new는 이미 최종 평가에 쓴 데이터라 독립 test가 아니다. val 60장이라 3%p 안쪽은 우연과 구분되지 않는다
- 최종 구성(2026-12-14 갱신, 사전 규칙대로 SGD 복귀): convnext_tiny|all, **SGD momentum 0.9, 헤드 1e-3 / 풀린 층 1e-4, wd 0**, 현재 증강, 스케줄러 없음. (2026-12-12에는 평균·최저·std를 보고 AdamW 5e-4/5e-5, wd 0.01로 교체했으나 규칙과 다른 판단이어서 되돌렸다. AdamW 결과는 참고용으로 남긴다.) 모바일 전용 백본은 따로 고르지 않는다(서비스 배포는 범위 밖). 모바일 비교(아래 셀 30~31)는 GPU에서 이미 돌린 것만 마무리하고 선택 사항으로 둔다
- 모바일 백본 비교(노트북 셀 30~31): mobilenet_v3_small/large, efficientnet_b0, regnet_y_400mf x {sgd_base, adamw_b} x seed 3개, all, val만 사용. 모델별로 두 옵티마이저 중 mean 높은 쪽을 점수로 하고 1위와 1 std 안이면 FLOPs가 작은 쪽. 모바일 예산: fp32 크기 20MB 이하(사용자 확정, 초과 모델은 규칙 전에 제외; resnet18은 약 45MB라 제외). 지연은 실기기에서 별도 측정, PC 추론 ms는 참고용
- 새 test(`data/custom/test_new`, 2026-12-12 촬영, crumpled 37·flat 36, 같은 기종 3:4): 최종 구성으로 train만 학습하고 마지막 에폭 모델로 평가(AdamW 구성으로 1회, SGD 복귀 후 1회로 총 2회)(노트북 마지막 셀, seed 3개, Wilson 95% 구간, 세로/가로별). 학습·모델 선택에 쓰지 않으며 이 점수가 최종 성능
- 라벨 정책(2026-12-13 사용자 결정): **한 번 접었다 편 종이(접힘선만 있고 불규칙한 구김이 없는 것)도 crumpled**로 본다. flat은 접힘·구김이 없이 펴진 종이(약한 말림·휨은 flat). 이전 촬영 가이드의 "접힘선 최대 1개는 flat"은 이 정책으로 대체됨. test_new 라벨은 바꾸지 않았다
- 새 test 구성(2026-12-13 사용자 결정, 라벨 정책 보완): 접힘선이 사진에서 안 보이는 사진은 어느 폴더에도 쓰지 않는다(test_new 육안 확인에서 접힘선이 안 보이는 사진이 섞여 해석이 어려웠음). train에는 완전히 구겨진 것·접힘선이 분명한 것·완전히 펴진 것을 넣는다. 새 test(`test_new2`)는 완전히 구겨진 것과 완전히 펴진 것만 넣고 최종 성능으로 쓴다. 접힘선이 분명한 종이는 별도 `test_new2_fold/crumpled`에 두고 recall만 보는 설명용 보조 평가로 쓴다(최종 성능에 합치지 않음). 폴더는 촬영 후 생성(`01-folder-architecture.md`는 그때 갱신). 상세는 `docs/todo/fold-data-retest.md`
- 모델 선정 규칙(결과 보기 전 고정): mean 최고를 고르되, 1위와 차이가 1 std 안이면 학습 파라미터·추론 ms가 작은 쪽
- 최종 옵티마이저 SGD 재평가 계획(2026-12-14 사용자 결정, 사전 규칙상 SGD 유지가 원래 결과): 노트북 마지막 셀 5쌍(test_new 최종 평가·스케줄러 비교·증강 맛보기·test_new Grad-CAM 진단·밝기 진단을 SGD momentum 0.9, 1e-3/1e-4, wd 0 기준으로 반복). 설계·판정 규칙은 AdamW 셀(33·41·29)과 같고 결과 전 고정. 기준선은 `20261212_134852_optim`의 `sgd_base` run 재사용. 결과가 나오기 전까지 최종 성능(test_new 0.630, AdamW)·슬라이드는 바꾸지 않는다. test_new는 두 번째 최종 평가라 결과로 모델을 다시 고르지 않는다

- SGD 재실행 결과(2026-12-14, GPU, 보고서 `261214-1500-01-sgd-result.md`): test_new **0.653 ± 0.070**(0.671/0.712/0.575, 평균 Wilson 95% [0.543, 0.756]) = 최종 성능. 스케줄러 none 0.743 ± 0.085, cosine 0.743 ± 0.032, step 0.737 ± 0.056(스케줄러 없음 유지). 증강 base 0.700 ± 0.076, jit_gray_blur 0.794 ± 0.025 등(jit_gray_blur는 규칙상 후보이나 test_new를 세 번째로 쓰지 않으려고 미채택, 현재 증강 유지). 밝기 진단 +0.0%p(주원인 아님). 이전 AdamW 최종 성능은 test_new 0.630 ± 0.027(참고)
- 2026-12-14 결정(사용자): jit_gray_blur를 test_new로 재평가하지 않는다(B안). 발표·보고서에서는 "val 규칙 충족, test_new 재평가 없음, 후속 과제"로 밝힌다
- 에폭 수 탐색(2026-12-14 사용자 요청, 노트북 마지막 셀, GPU): SGD 최종 구성으로 seed 5개(42/100/2026/7/777) x 40에폭, 에폭마다 val acc·loss 기록(val만 사용, test·test_new 사용 안 함). 규칙(결과 전 고정): 에폭 e(11~40)의 5 seed 평균 val acc가 10에폭 평균보다 3%p 이상 높고 10에폭 평균이 e의 (평균 − 1 std) 이하인 에폭이 연속 3개 이상이면 '에폭 변경 후보'(그 구간의 첫 에폭), 아니면 10에폭 유지. val 곡선 최고점을 그냥 고르지 않는다. 평균 val loss 최소 에폭과 train acc 0.99 첫 에폭은 참고로만 기록한다. 후보가 나와도 최종 구성은 사용자 결정 전까지 바꾸지 않으며, 바꾸면 test_new는 세 번째 평가로 밝힌다
- 2026-12-14 결정(사용자): 에폭 탐색을 **4 seed(42/100/2026/7)로 고정**한다. 규칙 조건은 그대로 두고 seed 수만 5→4로 줄인다. 후보가 나오면 seed 777을 추가해 5 seed로 같은 규칙을 다시 적용하고, 후보 확정은 5 seed 결과로 한다. 후보가 없으면 "10에폭 유지(4 seed 기준)"로 적는다. 이 변경은 seed 42·100·2026의 곡선을 본 뒤에 정했으므로 사후 결정임을 보고서에 밝힌다
- 에폭 수 탐색 결과(2026-12-14, 4 seed 42/100/2026/7, 40에폭): **판정 "10에폭 유지"(규칙을 만족하는 구간 없음)**. 에폭별 5 seed가 아닌 4 seed 평균 val acc는 10에폭 0.7375 ± 0.0975, 20에폭 0.7875, 30에폭 0.7125, 40에폭 0.8042. 규칙을 개별로 만족한 에폭은 19와 38뿐이고 연속 3개가 아니라 후보가 없어 seed 777 추가 확인은 하지 않았다. 규칙에 가까웠지만 못 미친 에폭: 20(+5.0%p, 1 std 기준 0.005 부족), 40(+6.7%p, 0.007 부족). 관찰: train acc는 16에폭쯤 평균 0.99(seed 42는 7에폭쯤)에 도달하고, val은 한 run 안에서도 에폭마다 ±0.1~0.15 흔들림(val loss 튀는 에폭 있음). 에폭 11~40 평균 val(0.755)이 1~10 평균(0.733)보다 조금 높지만 곡선이 단조롭지 않아 "에폭을 늘리면 오른다"고도 "소용없다"고도 말하기 어렵다. 결과는 train 정리 전 기준이라 에폭 결정에 쓰지 않는다. 상세: `reports/261214-1255-01-epoch-search-result.md`
- 정규화 비교(2026-12-14 사용자 요청, 노트북 마지막 셀, GPU, 실행 완료, 결과는 다음 항목): SGD 최종 구성에 stochastic depth(최대 0.1)·헤드 `Dropout(0.3)` 추가 설정 sd01/drop03/sd01_drop03 vs base(`sgd_base` 3 seed 재사용), seed 42/100/2026, 10에폭, 스케줄러 없음, val만 사용. 규칙(결과 전 고정)은 증강 맛보기와 같다: 1위가 base보다 3%p 이상이고 base가 1위의 1 std 밖일 때만 채택, 1 std 안이 여럿이면 base에 가까운 쪽(sd01 → drop03 → sd01_drop03). 지금 구성에는 dropout이 없다(이 항목의 "torchvision 기본 stochastic depth도 0"은 틀렸다: 실행 후 확인하니 convnext_tiny 기본이 이미 최대 0.1이다)
- 정규화 비교 결과(2026-12-14, seed 42/100/2026, 10에폭, 마지막 에폭 val acc, 설정 변경 없이 실행): drop03 0.7167 ± 0.0882, sd01_drop03 0.7056 ± 0.0255, base 0.7000 ± 0.0764, sd01 0.7000 ± 0.0764. **판정 "base 유지(효과 없음)", 정규화 추가 안 함**(1위 drop03이 base보다 +1.7%p로 3%p 미달). 주의: sd01은 base와 같은 설정(기본 stochastic depth 0~0.1 선형)이라 3 seed 결과가 base와 소수점까지 같다(0.617/0.717/0.767). drop03·sd01_drop03은 코드상 stochastic depth를 0으로 덮어쓴 설정이라 drop03은 "기본 SD 제거+dropout", sd01_drop03만 "기본 SD 유지+dropout"이다. 판정은 바뀌지 않지만 sd01 비교는 정보가 없다. 결과: `src/log/runs/20261214_145037_reg_sgd/`. 상세: `reports/261214-1500-01-reg-result.md`

## 로그·재현 규칙
- 모든 `run.json`은 공통 정보 `run_meta`(env: torch/torchvision/git 커밋·dirty, augmentation, class_counts)와 `momentum`(optimizer에서 읽음), `seed`를 담는다
- 필드는 추가만 하고 기존 필드 이름은 바꾸지 않는다(비교표용)
- 노트북 JSON을 스크립트로 고칠 때는 `json.dumps(nb, ensure_ascii=False, indent=1) + '\n'` 라운드트립이 원본과 일치하는지 먼저 확인한다
- `torch_seed`는 `torch.manual_seed`, `cuda.manual_seed`, `cudnn.deterministic`만 설정한다. `use_deterministic_algorithms`는 연산량 증가를 피하려고 켜지 않기로 함(2026-12-12 결정)
