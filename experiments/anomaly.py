"""Isolation-Forest-style anomaly score, pure python, no deps.
Random isolation trees: anomalies isolate in fewer splits."""
import random, math
def _tree(data,depth,max_depth,rng):
    if len(data)<=1 or depth>=max_depth: return ('leaf',len(data))
    dim=rng.randrange(len(data[0])); vals=[r[dim] for r in data]
    lo,hi=min(vals),max(vals)
    if lo==hi: return ('leaf',len(data))
    cut=rng.uniform(lo,hi)
    left=[r for r in data if r[dim]<cut]; right=[r for r in data if r[dim]>=cut]
    if not left or not right: return ('leaf',len(data))
    return (dim,cut,_tree(left,depth+1,max_depth,rng),_tree(right,depth+1,max_depth,rng))
def _path(node,x,depth=0):
    if node[0]=='leaf':
        n=node[1]; return depth+(2*(math.log(n-1)+0.5772)-2*(n-1)/n if n>1 else 0)
    dim,cut,l,r=node; return _path(l if x[dim]<cut else r,x,depth+1)
class IsolationForest:
    def __init__(self,n_trees=100,seed=42): self.n=n_trees; self.rng=random.Random(seed)
    def fit(self,data):
        self.size=len(data); max_depth=math.ceil(math.log2(max(self.size,2)))
        self.trees=[_tree(data,0,max_depth,self.rng) for _ in range(self.n)]; return self
    def score(self,x):
        avg=sum(_path(t,x) for t in self.trees)/self.n
        c=2*(math.log(self.size-1)+0.5772)-2*(self.size-1)/self.size
        return 2**(-avg/c)  # near 1 = anomaly, ~0.5 = normal
