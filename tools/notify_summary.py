"""src/log/runs 아래에 새 summary.json이 생기면 Telegram으로 알린다 (노트북과 독립 실행).

사용: TG_TOKEN, TG_CHAT_ID 환경변수 설정 후
  python tools/notify_summary.py [--last _optim] [--interval 30] [--test]
시작 시점 이후에 생성/수정된, 폴더명이 --last로 끝나는(기본 _optim = 노트북 마지막 셀) summary.json만 알린 뒤 종료한다.
"""
import argparse, glob, json, os, time, urllib.parse, urllib.request

ROOT = os.path.join(os.path.dirname(__file__), '..', 'src', 'log', 'runs')


def send(text):
    token, chat = os.environ['TG_TOKEN'], os.environ['TG_CHAT_ID']
    data = urllib.parse.urlencode({'chat_id': chat, 'text': text}).encode()
    urllib.request.urlopen(f'https://api.telegram.org/bot{token}/sendMessage', data, timeout=15).read()


def describe(path):
    name = os.path.basename(os.path.dirname(path))
    try:
        s = json.load(open(path, encoding='utf-8'))
    except Exception as e:
        return f'[완료] {name}\n(summary.json 읽기 실패: {e})'
    lines = [f'[완료] {name}']
    if isinstance(s, dict):
        if 'test_acc' in s:  # 최종 테스트 요약
            lines.append(f"{s.get('model')} / {s.get('scope')}: test_acc={s['test_acc']}")
        for k, v in s.items():
            if isinstance(v, dict) and 'mean' in v:
                lines.append(f"{k}: mean={v['mean']:.4f} std={v['std'] if v.get('std') is None else format(v['std'], '.4f')}")
    return '\n'.join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--interval', type=int, default=30)
    ap.add_argument('--last', default='_optim', help='이 접미사로 끝나는 폴더의 summary.json만 알림')
    ap.add_argument('--test', action='store_true', help='테스트 메시지만 보내고 종료')
    a = ap.parse_args()
    if a.test:
        return send('notify_summary 테스트 메시지')
    pattern = os.path.join(ROOT, f'*{a.last}', 'summary.json')
    seen = {p: os.path.getmtime(p) for p in glob.glob(pattern)}
    print(f'감시 시작: 기존 {len(seen)}개 무시, 마지막 그룹({a.last}) summary.json 대기 중')
    while True:
        time.sleep(a.interval)
        for p in glob.glob(pattern):
            m = os.path.getmtime(p)
            if seen.get(p) != m:
                seen[p] = m
                time.sleep(2)  # 쓰기 완료 대기
                try:
                    send(describe(p))
                    print('알림 전송:', p)
                    return
                except Exception as e:
                    print('전송 실패:', e)


if __name__ == '__main__':
    main()
