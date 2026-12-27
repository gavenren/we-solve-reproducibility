# Controls: k106 (AA') and k113 (A'/A''), both proven invariants, at the same orbits as screen_fail.py.
exec(open('/home/user/we-solve-reproducibility/elliptic-billiard-inversive/screen_fail.py').read().split("tests = {")[0])
for N in (4, 6, 8):
    os_ = orbits(N); print(N, "AA'", [f"{S(o[0])*S(o[1]):.12g}" for o in os_], "A'/A''", [f"{S(o[1])/S(o[2]):.12g}" for o in os_][:2])
