# Orders of the zeros of the side function h(v) = |Q(v+delta)-Q(v)|^2 used in Step 3:
# billiard P at v = alpha (order 4 expected); outer P' at v = alpha (coincidence, order 2) and v = alpha -/+ delta/2 (isotropic, order 1).
import sys; sys.path.insert(0,'.')
sys.argv=[sys.argv[0],'','8']
exec(open('k50x_generic.py').read())
def hval(Q0,Q1,rho2):
    D=(Q1[0]-Q0[0],Q1[1]-Q0[1]); h=D[0]*D[0]+rho2*D[1]*D[1]; h=Ser(h.val,list(h.co)).norm(); return h.val,h.top()
r=(-1)*kp2*kp2
print('P  at v=alpha        :', hval(point('A',-1,d/c,A.w(1)/c),point('A',1,d/c,A.w(1)/c),r))
X2,Y2=d*d/(c*c),A.w(1)/(c*c)
print("P' at v=alpha        :", hval(point('A',-1,X2,Y2),point('A',1,X2,Y2),r))
print("P' at v=alpha-delta/2:", hval(point('A',-2,X2,Y2),point('A',0,X2,Y2),r))
print("P' at v=alpha+delta/2:", hval(point('A',0,X2,Y2),point('A',2,X2,Y2),r))
