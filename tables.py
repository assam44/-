# توزيع الجداول الأربعة والمسابقات على أي عدد: كل شخص ياخذ من كل جدول، والفرق بين أي اثنين داخل الجدول مرة وحدة بالكثير
# المسابقات (المجموعة الخامسة): شخص لكل يوم، وتنحسب ضمن مجموع مهامه
import random
DAYS=['الجمعة','السبت','الأحد','الاثنين','الثلاثاء']
STOPS=['الفجر','الظهر والعصر','المغرب والعشاء']
# (يوم، وقفة): من مغرب الجمعة إلى مغرب الثلاثاء في الطريق
PR=[(0,2)]+[(d,s) for d in(1,2,3) for s in range(3)]+[(4,0),(4,1),(4,2)]
def slots(n):
    def sized(ev,lo,hi):
        opts=[k*n for k in range(1,9) if lo*len(ev)<=k*n<=hi*len(ev)]
        tot=min(opts,key=lambda t:abs(t-2.4*len(ev))) if opts else max(n,lo*len(ev))
        q,r=divmod(tot,len(ev));order=sorted(range(len(ev)),key=lambda i:ev[i][0]!='العشاء')
        big=set(order[:r]);return [e for i,e in enumerate(ev) for _ in range(q+(i in big))]
    e1=[(k,d,-1) for d in(1,2,3) for k in('الغداء','التسبيع بعد الغداء')]+[(k,d,-1) for d in range(4) for k in('العشاء','التسبيع بعد العشاء')]
    e2=[('القهوة والشاهي الصباحية',d,-1) for d in(1,2,3,4)]+[(k,d,-1) for d in range(4) for k in('القهوة والشاهي المسائية','الحلى')]
    t2=sized(e2,2,3)
    e4=[('كلمة',d,s) for d,s in PR]
    return [sized(e1,2,3),t2,[(k,d,s) for d,s in PR for k in('إمام','مؤذن')],e4+[e4[i*len(e4)//max(1,n-len(e4))] for i in range(max(0,n-len(e4)))],[('المسابقة',d,-1) for d in range(5)]]
FOOD={'الغداء','التسبيع بعد الغداء','العشاء','التسبيع بعد العشاء'}
BAD=[{'الغداء','التسبيع بعد الغداء'},{'العشاء','التسبيع بعد العشاء'},{'القهوة والشاهي المسائية','الحلى'}]
def cost(it):
    c=0;L=[0]*5
    for i,(k,d,s) in enumerate(it):
        L[d]+=1
        for (k2,d2,s2) in it[:i]:
            if d==d2:
                if s==s2>=0:c+=100                          # دورين بنفس الوقفة
                if k!=k2 and {k,k2} in BAD:c+=100              # يطبخ ويسبّع لنفس الوجبة، أو قهوة وحلى بنفس الوقت
                elif {k,k2}<=FOOD:c+=20
            if k==k2:c+=6                                   # تنويع
    return c+sum(x*x for x in L)
def assign(n,seed=1):
    S=slots(n);best=None
    for sd in range(seed,seed+6):
        R=random.Random(sd);ptr=0;own=[];sl=[]
        for T in S:
            T=T[:];R.shuffle(T);own+=[(ptr+i)%n for i in range(len(T))];sl+=T;ptr=(ptr+len(T))%n
        g=[i for i,T in enumerate(S) for _ in T];P=[[] for _ in range(n)]
        for i,p in enumerate(own):P[p].append(i)
        by=[[i for i in range(len(sl)) if g[i]==k] for k in range(5)]
        C=[cost([sl[i] for i in p]) for p in P]
        for step in range(25000):
            i=R.randrange(len(sl));j=R.choice(by[g[i]]);p,q=own[i],own[j]
            if p==q or sl[i]==sl[j]:continue
            a=[x for x in P[p] if x!=i]+[j];b=[x for x in P[q] if x!=j]+[i]
            ca,cb=cost([sl[x] for x in a]),cost([sl[x] for x in b])
            if ca+cb<=C[p]+C[q]:own[i],own[j]=q,p;P[p],P[q]=a,b;C[p],C[q]=ca,cb
        if best is None or sum(C)<best[0]:best=(sum(C),[[sl[i]+(g[i],) for i in p] for p in P])
    return best[1]
def check(A):
    n=len(A)
    for t in range(4):
        c=[sum(x[3]==t for x in p) for p in A];assert min(c)>=1 and max(c)-min(c)<=1,(n,t,c)
    tot=[len(p) for p in A];assert max(tot)-min(tot)<=1,(n,tot)
    for p in A:
        for i,x in enumerate(p):
            for y in p[:i]:
                if x[1]==y[1]:
                    assert not(x[2]==y[2]>=0),n
                    assert {x[0],y[0]} not in BAD,(n,x,y)
    return min(tot),max(tot)
if __name__=='__main__':
    for n in range(8,19):
        A=assign(n);print(n,check(A),[len(t) for t in slots(n)],'أكثر حمل باليوم',max(sum(x[1]==d for x in p) for p in A for d in range(5)))
