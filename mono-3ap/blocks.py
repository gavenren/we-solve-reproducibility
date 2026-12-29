"""Fraction of monochromatic 3-APs in the 12-block colouring of Parrilo-Robertson-Saracino / Butler-Costello-Graham
(block sizes 28,6,28,37,59,116,116,59,37,28,6,28 over 548, as quoted by Greenwood-Kariv-Williams arXiv:2301.00336),
exact count via FFT for large N; limit should be 117/548 = 0.213504 (random: 1/4)."""
import numpy as np
from numpy.fft import rfft, irfft
w=[28,6,28,37,59,116,116,59,37,28,6,28]
def frac(N):
    cuts=np.cumsum(w)/548*N; idx=np.arange(1,N+1); blk=np.searchsorted(cuts,idx-0.5,side='right'); col=blk%2
    total=sum(N-2*d for d in range(1,(N-1)//2+1))
    mono=0
    for cval in (0,1):
        S=(col==cval).astype(float); L=1<<(2*N).bit_length()
        conv=np.rint(irfft(rfft(S,L)**2,L)).astype(np.int64)  # conv[k] = #(x,z) ordered with x+z=k (0-based)
        mid=conv[2*np.arange(N)]  # x+z = 2y
        mono+=int(((mid-1)*S).sum()//2)
    return mono,total
for N in (548,5480,54800,548000,2000000):
    m,t=frac(N); print(f"N={N}: mono={m}, total={t}, fraction={m/t:.6f}  (117/548={117/548:.6f}, random 0.25)")
