from itertools import combinations, product
from random import Random

def potential(w, groups):
    triples=[[w[u][v] for u,v in combinations(t,2)] for t in groups]
    return (sum(t.count(2) for t in triples), sum(t.count(1) for t in triples),
            sum(all(t) for t in triples), sum(2 in t for t in triples))

def envy(w,i,ab,j,cd):
    return (sum(w[i][x] for x in cd)>sum(w[i][x] for x in ab)
            and all(w[x][i]>w[x][j] for x in cd))

def improve(w,i,ab,j,cd):
    a,b=sorted(ab,key=lambda x:-w[i][x])
    c,d=sorted(cd,key=lambda x:-w[i][x])
    swap=((j,a,b),(i,c,d))
    if potential(w,swap)>potential(w,((i,a,b),(j,c,d))):
        return swap,False
    return ((i,a,c),(j,b,d)),True

# Enumerate all relevant edges, including BOTH possible alternate partitions.
# The unused edge ij cannot enter either choice.
pairs=[(x,y) for x,y in combinations(range(6),2) if (x,y)!=(0,3)]
w=[[0]*6 for _ in range(6)]
n=0
alt=0
for ic,id,jc,jd in product(range(3),repeat=4):
    if ic<=jc or id<=jd: continue
    for ia,ib in product(range(3),repeat=2):
        if ia+ib>=ic+id: continue
        fixed={(0,4):ic,(0,5):id,(3,4):jc,(3,5):jd,(0,1):ia,(0,2):ib}
        for (x,y),v in fixed.items(): w[x][y]=w[y][x]=v
        es=[e for e in pairs if e not in fixed]
        for vs in product(range(3),repeat=len(es)):
            for (x,y),v in zip(es,vs): w[x][y]=w[y][x]=v
            assert envy(w,0,(1,2),3,(4,5))
            q,used=improve(w,0,(1,2),3,(4,5))
            assert potential(w,q)>potential(w,((0,1,2),(3,4,5)))
            assert sorted(sum(q,()))==list(range(6))
            n+=1
            alt+=used
print(f'{n:,} exhaustive local cases; {alt:,} needed a non-swap improvement')

r=Random(3475)
for k in range(2000):
    N=3*r.randrange(2,11)
    w=[[0]*N for _ in range(N)]
    for a,b in combinations(range(N),2): w[a][b]=w[b][a]=r.randrange(3)
    groups=[tuple(range(a,a+3)) for a in range(0,N,3)]
    while True:
        move=None
        for x,y in product(range(len(groups)),repeat=2):
            if x==y: continue
            for i,j in product(groups[x],groups[y]):
                ab=tuple(a for a in groups[x] if a!=i)
                cd=tuple(c for c in groups[y] if c!=j)
                if envy(w,i,ab,j,cd):
                    move=(x,y,*improve(w,i,ab,j,cd)[0])
                    break
            if move is not None: break
        if move is None: break
        x,y,A,B=move
        old=potential(w,groups)
        groups[x],groups[y]=A,B
        assert old<potential(w,groups)
    # Independent direct postcondition through hypothetical replacement.
    util=lambda i,T:sum(w[i][v] for v in T if v!=i)
    for T,U in product(groups, repeat=2):
        for i,j in product(T,U):
            if i!=j:
                assert util(i,[t for t in U if t!=j])<=util(i,T) or any(
                    w[t][i]<=w[t][j] for t in U if t!=j)
print('2,000 random full algorithms ended at a checked j-envy-free partition')
