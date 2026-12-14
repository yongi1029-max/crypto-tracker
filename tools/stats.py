# 用法：python3 -I tools/stats.py data.json　印出各幣報酬、均線、RSI、波動，寫解讀文字時參考
import json,datetime as D,math,statistics as st
import sys
d=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'data.json'))
for s,v in d['coins'].items():
    c=v['close'];n=len(c);start=D.date.fromisoformat(v['start'])
    ath=max(c);ai=c.index(ath);athd=start+D.timedelta(ai)
    def r(k): return (c[-1]/c[-1-k]-1)*100 if n>k else None
    ma=lambda k: sum(c[-k:])/k if n>=k else None
    # RSI14 wilder
    g=l=0
    for i in range(1,15): x=c[i]-c[i-1]; g+=max(x,0); l+=max(-x,0)
    g/=14;l/=14
    for i in range(15,n): x=c[i]-c[i-1]; g=(g*13+max(x,0))/14; l=(l*13+max(-x,0))/14
    rsi=100-100/(1+g/l) if l else 100
    rets=[math.log(c[i]/c[i-1]) for i in range(n-30,n)]
    vol=st.pstdev(rets)*math.sqrt(365)*100
    y=c[-366:];mx=0;pk=y[0]
    for p in y: pk=max(pk,p);mx=min(mx,p/pk-1)
    print(f"{s} last {c[-1]} ATH {ath} {athd} dd {(c[-1]/ath-1)*100:.1f}% 1d {r(1):.1f} 7d {r(7):.1f} 30d {r(30):.1f} 90d {r(90):.1f} 1y {r(365) if r(365) is None else round(r(365),1)} MA50 {ma(50):.4g} MA200 {ma(200):.4g} RSI {rsi:.0f} vol30 {vol:.0f}% maxDD1y {mx*100:.0f}% 52wH {max(c[-365:])} L {min(c[-365:])}")
