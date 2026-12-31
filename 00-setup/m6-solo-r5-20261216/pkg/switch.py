from styles import slides
def run(V):
    def best(j):
        return max(slides(V,j),key=lambda z:(z[3]-z[2],-z[2]))
    z=best(len(V)-1)
    if z[4]:return
    L,R=z[2:4];N=len(V)+1
    J=[i for i,x in enumerate(V[:-1]) if x*L%1*N==1 or -x*R%1*N==1]
    assert J
    if any(best(j)[4] for j in J):return
    print('failed switch',V,'endpoints',[V[i] for i in J])
    for j,x in enumerate(V):print('omit',x,*best(j))
    return True
if __name__=='__main__':
    for line in open('narrow.txt'):
        if line[0].isdigit() and run(tuple(map(int,line.split()))):break
    else:print('no failure observed')
