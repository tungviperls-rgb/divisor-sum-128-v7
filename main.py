import os,math
P=2,3,5,7,11,13,17,19,23,29,31,37
def ip(n):
	d=n-1;s=0
	while d%2<1:d//=2;s+=1
	for a in P:
		if n%a<1:return n==a
		x=pow(a,d,n)
		if x in(1,n-1):continue
		for _ in[0]*~-s:
			x=x*x%n
			if x==n-1:break
		else:return 0
	return 1
def rho(n):
	for c in range(1,99):
		y=2;r=g=1
		while g<2:
			x=y;q=1
			for _ in[0]*r:y=(y*y+c)%n
			k=0
			while k<r and g<2:
				for _ in[0]*16:y=(y*y+c)%n;q=q*(x-y)%n
				g=math.gcd(q,n);k+=16
			r*=2
		if g<n:return g
def sig(n):
	f={}
	for p in P:
		while n%p<1:f[p]=f.get(p,0)+1;n//=p
	s=[n]*(n>1)
	while s:
		m=s.pop()
		if ip(m):f[m]=f.get(m,0)+1
		else:d=rho(m);s+=d,m//d
	return math.prod((p**-~e-1)//(p-1)for p,e in f.items())
def run(t):
	a=[*map(int,t.split())][1:]
	try:from multiprocessing import Pool;v=Pool().map(sig,a,2)if a[16:]else[*map(sig,a)]
	except:v=[*map(sig,a)]
	return'\n'.join(map(str,v))+'\n'
if'_'in __name__:
	d=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
	try:f=[x for x in os.listdir(d)if'.'in x]
	except:f=[]
	if f:
		os.makedirs(o,exist_ok=1)
		for x in f:open(o+'/'+x[:-3]+'.out','w').write(run(open(d+'/'+x).read()))
	else:print(run(open(0).read()),end='')
