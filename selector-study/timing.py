from profile import *
import itertools
def measure(out,bins,cases,groups):
 rng=random.Random(137)
 with open(out,'w') as stream:
  w=csv.writer(stream)
  w.writerow(['mode','shape','size','group','position','build','us'])
  for i in range(groups):
   if i%len(bins)==0:
    perm=rng.sample(bins,len(bins))
    orders=[perm[j:]+perm[:j] for j in range(len(bins))]
    rng.shuffle(orders)
   rng.shuffle(cases)
   for m,s,n in cases:
    for j,b in enumerate(orders[i%len(bins)]):
     t=run(b,m,s,n,1000 if n else 15000)
     w.writerow([m,s,n,i,j,b,t])
   stream.flush()
   print(i,flush=True)
if __name__=='__main__':
 measure(sys.argv[1],sys.argv[3:],[(m,'normal',8000) for m in ['dup','cls']],int(sys.argv[2]))
