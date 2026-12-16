from fractions import Fraction as Q
for u in map(Q,('0','0.00001','0.3','1')):
    a,b = 1-u/3,-2*u/3
    gamma_minus_one = b/(a-b)
    assert gamma_minus_one==-2*u/(3+u)
    assert -b==-gamma_minus_one*(a-b)
    if u:
        assert b<0 and -b>0 and gamma_minus_one<0
    print(u,'signed ratio',gamma_minus_one,'printed alternative',(-b/(a+b) if a+b else 'singular'))
assert gamma_minus_one==Q(-1,2) and a+b==0
limit = 2.12e-6*2.3e-5
assert format(limit,'.1e')=='4.9e-11'
print('absolute first-order limit',limit)
