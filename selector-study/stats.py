import statistics as st,csv,collections as c,sys,random
def report(file,base='unique'):
 d=c.defaultdict(dict)
 for x in csv.DictReader(open(file)):
  d[x['mode'],x['build']][x['group']]=float(x['us'])
 rng=random.Random(236)
 for (m,b),r in sorted(d.items()):
  a=d[m,base]
  g=[100*(v/a[i]-1) for i,v in r.items() if i in a]
  if g:
   boot=sorted(st.median(rng.choices(g,k=len(g))) for _ in range(3000))
   print(m,b,len(g),round(st.median(r.values()),3),*[round(y,2) for y in [st.median(g),boot[75],boot[-76]]])
if __name__=='__main__':report(*sys.argv[1:])
