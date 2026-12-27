# Independent SnapPy check of Ren, arXiv:2604.02672, Section 4 (Theorem 1.5).
# PD code copied from the paper. Uses SnapPy 3.3.2 from PyPI.
import warnings; warnings.filterwarnings("ignore")
import snappy
PD=[(94,60,95,59),(21,48,22,49),(80,58,81,57),(95,64,96,33),(86,18,87,17),(74,28,75,27),(28,76,29,75),(83,12,84,13),(85,26,86,27),(90,40,91,39),(88,8,89,7),(76,14,77,13),(63,32,64,1),(43,18,44,19),(73,14,74,15),(4,42,5,41),(8,88,9,87),(36,70,37,69),(15,72,16,73),(22,62,23,61),(33,96,34,65),(71,16,72,17),(42,4,43,3),(9,70,10,71),(11,82,12,83),(40,6,41,5),(67,54,68,55),(62,24,63,23),(2,52,3,51),(92,38,93,37),(10,78,11,77),(58,66,59,65),(81,34,82,35),(55,66,56,67),(56,80,57,79),(31,46,32,47),(93,52,94,53),(38,92,39,91),(29,84,30,85),(53,68,54,69),(19,50,20,51),(35,78,36,79),(45,30,46,31),(24,48,25,47),(44,26,45,25),(49,20,50,21),(1,60,2,61),(6,90,7,89)]
L=snappy.Link(PD)
print("components", len(L.link_components), "crossings", len(L.crossings))
print("linking matrix", L.linking_matrix())
for drop in range(3):  # Brunnian: each 2-component sublink is an unlink
    sub=L.sublink([i for i in range(3) if i!=drop])
    E=sub.exterior()
    print("sublink without", drop, "pi1 gens/rels", E.fundamental_group().num_generators(), len(E.fundamental_group().relators()))
N=L.exterior()
print("N solution type", N.solution_type(), "vol", N.volume())
print("N symmetry group (unverified)", N.symmetry_group())
import sys, time
q=int(sys.argv[1]) if len(sys.argv)>1 else 10
for e2, e3 in [(1,1),(1,-1),(-1,1),(-1,-1)]:
    t=time.time()
    M=N.copy(); M.dehn_fill([(0,0),(1,e2*q),(1,e3*q)])
    M=M.filled_triangulation()   # exterior of K = image of L1 after 1/(e2 q), 1/(e3 q) surgery on L2, L3
    A=M.copy(); A.dehn_fill((1,q)); B=M.copy(); B.dehn_fill((1,-q))
    va, vb = float(A.volume()), float(B.volume())
    print(f"q={q} L2,L3 slopes 1/{e2*q},1/{e3*q}: H1(M)={M.homology()} M:{M.solution_type()} vol(M)={float(M.volume()):.10f} "
          f"vol M(1/q)={va:.12f} vol M(-1/q)={vb:.12f} M(1/q):{A.solution_type()} M(-1/q):{B.solution_type()}", flush=True)
    if abs(va-vb) > 1e-9: continue
    try:
        isos = A.is_isometric_to(B, return_isometries=True)
        dets = sorted(set(int(round(float(m.cusp_maps()[0].det()))) for m in isos)) if isos else []
        print("   isometries M(1/q)->M(-1/q) of the drilled pair: cusp-map determinants", dets, flush=True)
    except Exception as ex: print("   isometry test failed:", str(ex)[:80], flush=True)
    for name, X in [("M(1/q)",A),("M(-1/q)",B)]:
        try: print("   ", name, "closed: isometric to the other:", snappy.Manifold(X.filled_triangulation()).is_isometric_to(snappy.Manifold((B if X is A else A).filled_triangulation())), flush=True); break
        except Exception as ex: print("    closed test failed:", str(ex)[:80], flush=True)
    for tries in range(4):
        try:
            G=M.symmetry_group(); print("   symmetry group of S^3\\K (unverified):", G, "amphicheiral:", G.is_amphicheiral(), flush=True); break
        except Exception as ex:
            M.randomize()
    print("   seconds", round(time.time()-t), flush=True)
