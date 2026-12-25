"""SPC p-chart + EWMA anomaly detection for IQMRS reject windows."""
import math
def p_chart_limits(p_bar,n,k=3):
    se=math.sqrt(max(p_bar*(1-p_bar),0)/n) if n else 0
    return max(0,p_bar-k*se), min(1,p_bar+k*se)
def ewma(values,lam=0.2):
    out=[]; s=values[0] if values else 0
    for v in values: s=lam*v+(1-lam)*s; out.append(s)
    return out
def flag_windows(windows):
    """windows: list of (inspected,rejected). Returns flags with reason."""
    tot_i=sum(i for i,_ in windows); tot_r=sum(r for _,r in windows)
    p=tot_r/tot_i if tot_i else 0; flags=[]
    rates=[r/i if i else 0 for i,r in windows]; smooth=ewma(rates)
    for idx,((i,r),rate,s) in enumerate(zip(windows,rates,smooth)):
        lo,hi=p_chart_limits(p,i)
        if rate>hi: flags.append((idx,'p-chart',round(rate,4),round(hi,4)))
        elif idx>=3 and s>p+3*math.sqrt(p*(1-p)/max(i,1))*math.sqrt(0.2/1.8):
            flags.append((idx,'ewma-drift',round(s,4),round(p,4)))
    return {'p_bar':round(p,4),'flags':flags}
