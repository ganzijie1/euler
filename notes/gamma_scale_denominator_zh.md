# 两尺度有理修正的约分后分母下界

沿用[有理修正](gamma_rational_control_zh.md)，固定 \(j=5\)，写
\[
 R(u,1)=A(u)H(u)^C,\quad A(u)=\prod_x(1+ux/T)^{b_x},\quad
 H(u)=\prod_x(1+kux/T)^{b_x}.
\]
对整个取样区间充分大的 \(m\) 有
\[
 \log\operatorname{den}R(u,1)\ \ge\ C\log(C/(3u))-O(D\log C)
 \ \ge\ (2/3-o(1))C\log C .
\]
事实上，由求导公式和 \(k/T=(1-1/T)/C\)，有 \(\log H(u)=(1+o(1))u/C\)，故 \(0<H(u)-1<3u/C\)。若 \(H=p/q\) 既约，则 \(q>C/(3u)\)。将 \(H^C\) 与 \(A\) 相乘再约分，\(q^C\) 至多损失 \(A\) 的分子。后者的对数至多为 \(O(D\log C)\)，因为节点分子分母至多 \(D\)，权重绝对值和至多 \(D\)，且 \(T=(C+1)^5\)。

假设 \(\gamma=a/b\) 为正有理数。记 \(P/Q=R(u,1)^a\) 既约，则
\[
 |B_*(u)^b-P/Q|\ge \exp(-O(m\log m))>Q^{-\varepsilon}
\]
对任意固定 \(\varepsilon>0\) 和充分大的 \(m\) 成立。第一步用 \(\log(B_*^b/R^a)\sim bE(u)>0\) 和 \(R^a>1\)。若对倒数作比较，则另损失 \(O(u)\) 的对数精度，依然是 \(o(C\log C)\)。

[Litsey 预印本](https://hexagonmath.org/pdf/2612.01831v1)讨论固定 Gamma 乘积的无理性指数。上面的计算说明，即使额外假定在此序列上统一有 \(Q^{-2-\varepsilon}\) 的下界，仍然与 \(\gamma=a/b\) 的假设相容。该计算独立于预印本的结论。

