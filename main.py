import sys
sys.setrecursionlimit(10000)
def solve_one(U,sets):
    full=(1<<U)-1
    sets=list(dict.fromkeys(s for s in sets if s))
    if not sets or __import__('functools').reduce(int.__or__,sets,0)!=full: return -1
    # remove dominated
    sets=[s for s in sets if not any(t!=s and s|t==t for t in sets)]
    sets.sort(key=lambda s:-bin(s).count('1'))
    # greedy upper bound
    cov=0; ub=0; rem=sets[:]
    while cov!=full:
        s=max(rem,key=lambda x:bin(x&~cov).count('1')); cov|=s; ub+=1
    best=[ub]
    # subsets per element
    by=[[] for _ in range(U)]
    for s in sets:
        m=s
        while m:
            b=m&-m; by[b.bit_length()-1].append(s); m-=b
    for lst in by: lst.sort(key=lambda s:-bin(s).count('1'))
    maxsz=max(bin(s).count('1') for s in sets)
    seen={}
    def dfs(cov,depth):
        if cov==full:
            if depth<best[0]: best[0]=depth
            return
        unc=full&~cov; cnt=bin(unc).count('1')
        if depth+(cnt+maxsz-1)//maxsz>=best[0]: return
        if seen.get(cov,999)<=depth: return
        seen[cov]=depth
        # element with fewest covering subsets (branching)
        cand=None; m=unc
        while m:
            b=m&-m; e=b.bit_length()-1; m-=b
            lst=by[e]
            if cand is None or len(lst)<len(cand): cand=lst
            if len(lst)<=2: break
        for s in sorted(cand,key=lambda x:-bin(x&unc).count('1')):
            dfs(cov|s,depth+1)
    dfs(0,0)
    return best[0]
def main():
    data=list(map(int,sys.stdin.buffer.read().split()))
    if not data: return
    i=0; T=data[i]; i+=1; out=[]
    for _ in range(T):
        U,M=data[i],data[i+1]; i+=2; sets=[]
        for _ in range(M):
            k=data[i]; i+=1; s=0
            for e in data[i:i+k]: s|=1<<e
            i+=k; sets.append(s)
        out.append(str(solve_one(U,sets)))
    sys.stdout.write('\n'.join(out))
main()
