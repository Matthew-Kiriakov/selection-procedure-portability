from pathlib import Path
import numpy as np,pandas as pd
root=Path(__file__).parent
rows=[]
for file in sorted((root/'data').glob('*.csv')):
 d=pd.read_csv(file,float_precision='round_trip')
 x,y,t=d.IS,d.OOS,d.trades
 n=len(x);k=round(n/10); order=np.argsort(x.to_numpy(),kind='stable')
 a=order[-k:];h=order[-1]
 def pct(s):return (s.rank(method='first')-1)*100/len(s)
 p=pct(y)
 g=np.searchsorted(np.quantile(t,np.linspace(0,1,11))[1:-1],t,side='right')
 q=y.groupby(g).transform(pct)
 ic=x.rank(method='first').corr(y.rank(method='first'))
 u=(y.rank(method='average')-1)*100/n
 assert np.isfinite(d.values).all()
 rows.append([file.stem,n,k,y.mean(),100*(y>0).mean(),y[h],p[h],y[a].mean(),p[a].median(),ic,q[h],q[a].median(),(y-y.groupby(g).transform('mean'))[a].mean()/y.std(ddof=0),x.rank().corr(y.rank()),u[h],u[a].median(),*[y[j].mean() for j in np.array_split(order,10)[::-1]]])
r=pd.DataFrame(rows,columns='Window N TopN Mean PositivePct Champion Rank TopMean TopRank IC MatchedRank MatchedTop MatchedExcessSD IC_mid Rank_mid Top_mid'.split()+['D'+str(j) for j in range(1,11)])
assert len(r)==89 and 'A1_3' not in set(r.Window)
w=r.Window
r['Set']=np.select([w.str.startswith(x) for x in ('B30','D_','F_')],['gap30','control','fees'],default='primary')
r['Unit']=np.select([w.str.startswith(x) for x in ('A','B','D_')],['USD','USD','excess_R'],default='R')
r['ISUnit']=np.where(r.Set=='control','excess_R_per_day',r.Unit)
r['WinnerSign']=np.sign(r.Champion).astype(int)
r['MeanSign']=np.sign(r.Mean).astype(int)
for col in ['Mean','Champion','TopMean']:
 r[col+'_Rbudget']=(r[col]/500).where(w.str.startswith('A'))
primary=r[r.Set=='primary']
assert len(primary)==37 and primary.N.sum()==107746
r.to_csv(root/'results.csv',index=False,float_format='%.8f')
primary['Window N TopN PositivePct MeanSign WinnerSign Rank TopRank IC MatchedRank MatchedTop MatchedExcessSD'.split()].to_csv(root/'primary37.csv',index=False,float_format='%.8f')
for file in sorted((root/'data').glob('A*.csv')):
 d=pd.read_csv(file,float_precision='round_trip')
 for x in ('IS','OOS'):
  values=d[x].to_numpy()
  assert np.array_equal(np.argsort(values,kind='stable'),np.argsort(values/500,kind='stable'))
  assert len(np.unique(values))==len(np.unique(values/500))
print(r.groupby('Set').N.agg(['size','sum']))
