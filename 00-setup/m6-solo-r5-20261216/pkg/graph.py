from styles import slides
def check(V):
    N=len(V)+1
    queue=[len(V)-1];seen={}
    for i in queue:
        if i in seen:continue
        z=max(slides(V,i),key=lambda z:(z[3]-z[2],-z[2]))
        if z[4]:return
        L,R=z[2:4]
        J=[j for j,x in enumerate(V) if i!=j and (x*L%1*N==1 or -x*R%1*N==1)]
        seen[i]=J
        queue.extend(J)
    print(V, {V[i]:[V[j] for j in J] for i,J in seen.items()})
    return True
if __name__=='__main__':
    for line in open('narrow.txt'):
        if line[0].isdigit() and check(tuple(map(int,line.split()))):break
    else:print('no failure observed')
