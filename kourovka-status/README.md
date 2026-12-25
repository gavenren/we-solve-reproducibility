# Kourovka Notebook status check for We-Solve

`parse.py` reads the text of the Kourovka Notebook (arXiv:1401.0300v52, 14 Dec 2026) and lists the problems
that carry the solved marker ∗ and whose We-Solve catalogue entries have no contributions. `build.py` writes one
literature-report draft per problem (`reports.json`), including checks that each cited arXiv/Zenodo record exists.
Apache-2.0.
