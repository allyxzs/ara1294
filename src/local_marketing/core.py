"""Core simulation for ARA 1294. Stdlib only, deterministic, offline."""
import math

DEMO_DATE="2026-12-17"
DEMO={"scenarios":[
 {"name":"Base","budget":1500,"cpc":2.5,"conversion_rate":0.08,"close_rate":0.35,"ticket":220,"margin":0.45,"months":3},
 {"name":"Efficient","budget":1000,"cpc":1.8,"conversion_rate":0.12,"close_rate":0.40,"ticket":240,"margin":0.50,"months":3},
 {"name":"Aggressive","budget":3000,"cpc":3.2,"conversion_rate":0.06,"close_rate":0.30,"ticket":200,"margin":0.40,"months":3},
]}
DISCLAIMER="Simulation only: it does not guarantee results and is not financial advice."

def _num(s,k):
    v=s.get(k)
    if isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v):
        raise ValueError(f"{k} must be a finite number")
    return float(v)

def _calc(s):
    name=s.get("name")
    if not isinstance(name,str) or not name.strip(): raise ValueError("name must be a non-empty string")
    budget=_num(s,"budget"); cpc=_num(s,"cpc"); conv=_num(s,"conversion_rate")
    close=_num(s,"close_rate"); ticket=_num(s,"ticket"); margin=_num(s,"margin")
    months=s.get("months")
    if isinstance(months,bool) or not isinstance(months,int) or not 1<=months<=36:
        raise ValueError("months must be an integer between 1 and 36")
    if budget<0: raise ValueError("budget must be >= 0")
    if cpc<=0: raise ValueError("cpc must be > 0")
    if not 0<=conv<=1: raise ValueError("conversion_rate must be in [0,1]")
    if not 0<=close<=1: raise ValueError("close_rate must be in [0,1]")
    if ticket<0: raise ValueError("ticket must be >= 0")
    if not 0<=margin<=1: raise ValueError("margin must be in [0,1]")
    clicks=budget/cpc; leads=clicks*conv; sales=leads*close
    revenue=sales*ticket; gross=revenue*margin; net=gross-budget
    roi=net/budget if budget>0 else 0.0
    cac=budget/sales if sales>0 else None
    be=budget/(ticket*margin) if ticket*margin>0 else None
    r=lambda x: round(x,2)
    series=[{"month":m,"cumulative_spend":r(budget*m),"cumulative_revenue":r(revenue*m),
             "cumulative_net":r(net*m)} for m in range(1,months+1)]
    def sens(**over):
        t=dict(s); t.update(over); c=_raw(t)
        return {"sales":r(c[0]),"net":r(c[1]),"roi":round(c[2],4),"net_delta":r(c[1]-net)}
    return {"name":name.strip(),"budget":r(budget),"cpc":cpc,"conversion_rate":conv,
      "close_rate":close,"ticket":r(ticket),"margin":margin,"months":months,
      "clicks":r(clicks),"leads":r(leads),"sales":r(sales),"revenue":r(revenue),
      "gross_profit":r(gross),"net_profit":r(net),"roi":round(roi,4),
      "cac":r(cac) if cac is not None else None,
      "breakeven_sales":r(be) if be is not None else None,
      "totals":{"spend":r(budget*months),"revenue":r(revenue*months),
                "gross_profit":r(gross*months),"net_profit":r(net*months),"sales":r(sales*months)},
      "cumulative":series,
      "sensitivity":{"cpc_plus_20":sens(cpc=cpc*1.2),
                     "conversion_minus_20":sens(conversion_rate=conv*0.8)}}

def _raw(s):
    sales=s["budget"]/s["cpc"]*s["conversion_rate"]*s["close_rate"]
    net=sales*s["ticket"]*s["margin"]-s["budget"]
    return sales,net,(net/s["budget"] if s["budget"]>0 else 0.0)

def simulate(data):
    if not isinstance(data,dict) or not isinstance(data.get("scenarios"),list) or not data["scenarios"]:
        raise ValueError("input must be {\"scenarios\":[...]} with at least one scenario")
    if len(data["scenarios"])>50: raise ValueError("at most 50 scenarios")
    out=[]
    for s in data["scenarios"]:
        if not isinstance(s,dict): raise ValueError("each scenario must be an object")
        out.append(_calc(s))
    ranking=[x["name"] for x in sorted(out,key=lambda x:(-x["roi"],x["name"]))]
    return {"date":DEMO_DATE,"scenarios":out,"ranking_by_roi":ranking,"disclaimer":DISCLAIMER}

def demo(): return simulate(DEMO)

def grafico_svg(result=None):
    result=result or demo(); sc=result["scenarios"]
    W,H=900,520; base=420; mx=max([abs(x["net_profit"]) for x in sc]+[1])
    bars=[]
    for i,x in enumerate(sc):
        h=abs(x["net_profit"])/mx*280; y=base-h if x["net_profit"]>=0 else base
        cx=150+i*240; col="#e8a87c" if x["net_profit"]>=0 else "#e05d5d"
        bars.append(f'<rect x="{cx-70}" y="{y:.1f}" width="140" height="{h:.1f}" rx="10" fill="{col}"/>'
          f'<text x="{cx}" y="452" fill="#f3e7dd" font-size="18" text-anchor="middle">{x["name"]}</text>'
          f'<text x="{cx}" y="{max(30,y-12):.1f}" fill="#f3e7dd" font-size="17" text-anchor="middle">{x["net_profit"]:.2f} · ROI {x["roi"]*100:.1f}%</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="520" viewBox="0 0 900 520">'
      '<rect width="900" height="520" fill="#171210"/>'
      '<text x="48" y="56" fill="#f6c39a" font-size="30" font-family="sans-serif" font-weight="bold">ARA 1294 — Monthly net profit by scenario</text>'
      '<text x="48" y="88" fill="#c9b3a4" font-size="16" font-family="sans-serif">Deterministic demo · 2026-12-17 · simulation, not a guarantee</text>'
      f'<line x1="60" y1="{base}" x2="850" y2="{base}" stroke="#8a6a58" stroke-width="2"/>'
      + "".join(bars) + "</svg>\n")
