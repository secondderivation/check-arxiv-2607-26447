from math import sqrt
# At equality y = 1. Numerator N of p = N/(10 y^3) and its derivatives.
n = 16*sqrt(2)+9+2-8-16
dn = 8/sqrt(2)+27+4-8
ddn = -4/(2**1.5)+54+4
p,dp,ddp = n/10,(dn-3*n)/10,(ddn-6*dn+12*n)/10
q = 3-2*p
for name,x,d,dd,h,l in [('p',p,dp,ddp,0,-3/8),('q',q,-2*dp,-2*ddp,3/4,0)]:
    constraint = 2*d+2*x+7/8*(4*x-6)
    printed = 2*dd+(4+7/2)*d-x/4
    print(name,x,'constraint',constraint,'equation (5.13)',printed)
    assert abs(constraint-h)<1e-10 and abs(printed-l)<1e-10
assert round(p,6)==0.962742 and round(q,6)==1.074517
print('relative difference (%)',100*(q/p-1))
