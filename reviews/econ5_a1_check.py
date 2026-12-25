"""Checks for the explicit game (4) in ECON-5-A1: Nash set, and constrained equilibria at perturbations."""
import numpy as np
rng=np.random.default_rng(4)
# payoffs: rows T,B ; cols L,R
U1=np.array([[1,1],[1,0]]); U2=np.array([[1,0],[1,0]])
# Nash set: player 2's L strictly dominant (1>0 in both rows) -> x2=L; player1 indifferent vs L.
print("player 2: L strictly dominant:",all(U2[:,0]>U2[:,1]),"; player 1 payoffs vs L:",U1[:,0])
# constrained equilibria by grid search over Sigma_1(eta) x Sigma_2(eta)
def eq_set(eta1B,eta1T,eta2L,eta2R,n=801):
    p=np.linspace(eta1T,1-eta1B,n)   # x1(T)
    q=np.linspace(eta2L,1-eta2R,n)   # x2(L)
    sols=[]
    for xT in p:
        # player 2 best response within constraint: payoff L - payoff R = 1 >0 always -> q = 1-eta2R
        xL=1-eta2R
        adv=U1[0]@[xL,1-xL]-U1[1]@[xL,1-xL]   # T minus B
        best=(1-eta1B) if adv>1e-15 else (eta1T if adv<-1e-15 else None)
        if best is None or abs(xT-best)<1e-12: sols.append((round(xT,6),round(xL,6)))
    return sols
bad=0
for k in range(2000):
    d=rng.uniform(1e-4,0.5); t1=rng.dirichlet([1,1]); t2=rng.dirichlet([1,1])
    eta1T,eta1B=d*t1; eta2L,eta2R=d*t2
    s=eq_set(eta1B,eta1T,eta2L,eta2R)
    if not (len(s)==1 and abs(s[0][0]-(1-eta1B))<1e-6 and abs(s[0][1]-(1-eta2R))<1e-6): bad+=1
print("interior perturbations: unique constrained equilibrium x1(T)=1-eta1(B), x2(L)=1-eta2(R) in 2000 draws; failures:",bad)
s=eq_set(0.1,0.1,0.2,0.0)
print("boundary perturbation with eta2(R)=0: constrained equilibria form a segment of",len(s),"grid points (player 1 indifferent), containing (6):",(0.9,1.0) in s)
