#!/bin/bash
# check.sh <pine file> <response file>: TradingView public compiler check (no login, does not run the script)
MSYS_NO_PATHCONV=1 MSYS2_ARG_CONV_EXCL="*" curl -s -m 60 -X POST "https://pine-facade.tradingview.com/pine-facade/translate_light?user_name=Guest&pine_id=00000000-0000-0000-0000-000000000000&v=3" \
  -H "Referer: https://www.tradingview.com/" -F "source=<$1" -o "$2" -w "" 
python -I - "$2" <<'P'
import json,sys
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open(sys.argv[1],encoding='utf-8'))
r=d.get('result') or {}
e=r.get('errors') or []; w=r.get('warnings') or []
print(sys.argv[1].split('/')[-1], '| success', d.get('success'), '| reason', d.get('reason'), '| errors', len(e), '| warnings', len(w))
for x in e: print('   E', x.get('code'), (x.get('start') or {}).get('line'), x.get('message'))
for x in w: print('   W', x.get('code'), (x.get('start') or {}).get('line'), x.get('message'))
P
