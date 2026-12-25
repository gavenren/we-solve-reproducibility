# Check for the review of con_8515454f71d04a53ad51251a128a1ce2 (cyclic sumset recognition)
`python3 nowrap.py 16` checks every B in [0,M] with 0 and M in B, for M <= 16 (65,536 sets). For each it compares "B = A + A for some set of integers A" with "B = A + A for some A in Z/qZ", q = 2M + 3. No disagreement. 197 of the sets are integer sumsets. Standard-library Python 3. Apache-2.0.
