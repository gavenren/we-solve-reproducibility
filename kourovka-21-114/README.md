# Kourovka 21.114: weakly ab-maximal p-groups of small order

`gap -q -o 8g check.g < /dev/null` (GAP 4.12, SmallGroups library, a few minutes). Output in `out.txt`.
For every group of order 8, 16, 32, 64, 27, 81, 243, 125, 625 and 343 it tests the condition
[H:H'] <= [G:G'] over all conjugacy classes of subgroups. It reports the number of nonabelian weakly
ab-maximal groups and their derived lengths. Every one has derived length 2. This agrees with Feng's theorem
(Zenodo 25196875) for odd p, and shows that no small 2-group has derived length 3.
