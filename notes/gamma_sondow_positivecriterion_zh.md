# 仅用有理线性规划的奇数下标判据

令 \(L_n=B_n(1)\)，由[有理线性规划](gamma_sondow_balancecone_zh.md)给出。取奇数 \(q\ge3\)，
\[
 n(q)=\left\lceil q^2/\sqrt{\lfloor\log_2 q\rfloor}\right\rceil .
\]
以下三个命题等价。

1. \(\gamma\) 无理。
2. 无穷多个奇数 q 满足 \(1/3<q\{q L_{n(q)}\}<13\)。
3. 无穷多个奇数 q 在次数 \(n(q)\) 上存在两个非负整数 Bernstein 表示，逐整数对数系数为零，质量分别为 \(q,-q\)。具体地，存在整数 b 和分母整除 \(\operatorname{lcm}(1,\ldots,n(q))\) 的有理数 r，表示的两个严格正值为 \(q\gamma-b,\ r-q\gamma\)，且 \(r-b<14/q\)。

## 推导

设 \(\gamma\) 无理。取无穷多个下侧连分数渐近分数 \(p_j/q_j\)。在 \(d=2,3\) 中选一个使 \(q=d q_j-q_{j-1}\) 为奇数，这由相邻分母互素得到。令 \(b=d p_j-p_{j-1}\)。则 \(q_j<q<3q_j\)，且
\[
 1/(2q_j)<q\gamma-b<4/q_j
\]
由相邻误差异号及标准渐近分数界得到。又由[实数规划误差](gamma_sondow_realrate_zh.md)，
\(q^2(\gamma-L_{n(q)})=O((\log q)^{-1/2})\)，故第二条成立。

若第二条成立，取 \(b=\lfloor q L_{n(q)}\rfloor\)。则 \(B_n(q)-b>1/(3q)\)，足以用[整数舍入](gamma_sondow_balancecone_zh.md)恢复第一个积分。此时 \(q\gamma-b<(13+o(1))/q\)。取 \(r=b+27/(2q)\)，其分母整除指定最小公倍数，因为充分大时 \(2q\le n\)。由实数规划上界 \(B_n(-q)+q\gamma=O(q/(n\log n))=o(1/q)\)，第二个积分的可用舍入余量至少 \(1/(3q)\)，得第三条。

若 \(\gamma\) 有固定分母 d，第三条中的第一个正值至少 \(1/d\)，与两个正值之和小于 \(14/q\) 矛盾。因此第三条推出第一条。

上述判据尚需一个独立于无理性假设的无穷性证明。两个证书均采用绝对值为 q 的质量，若让第二个质量固定为 \(-1\) 再乘 q，[奇数质量下界](gamma_sondow_positivebound_zh.md)会超过所需余量。
