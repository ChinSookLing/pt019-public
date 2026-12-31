import sys
sys.path[:0]=['/tmp/pt019a/02-m2/q029/q132/cl7chain_v4','/tmp/pt019a/02-m2/q029/srczip/Q058/A/q058','/tmp/pt019a/02-m2/q029/srczip/Q058/A/q058/src']
import g2cl7, math
for e in (55,60,100,30):
    Q=2**e; A=[[1,0,0],[0,1,0],[Q,1,0],[Q+1,1,0],[0,0,1],[1,0,1]]
    a2=math.atan2(1,Q); a3=math.atan2(1,Q+1)
    try: g2cl7.umn_r7(A); out='ok'
    except AssertionError as ex: out='AssertionError '+str(ex)
    except Exception as ex: out=type(ex).__name__+' '+str(ex)[:80]
    print(e, a2==a3, out)
