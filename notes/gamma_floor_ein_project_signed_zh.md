# 负系数例子 \(P(X)=1-2X\) 的全部截断

沿用[截断组合](gamma_floor_ein_project_mix_zh.md)及[定位式](gamma_floor_ein_project_cross_zh.md)。对 \(m=2^k\) 和全部整数 \(L\ge0\)，充分大时有
\[
 |R_L(1-2X)-\gamma|\gg k e^{-m}/m .
\]

记 \(J=L+1,\ w_j=m^j/j!,\ t_j=D_j-\gamma,\ T_J=\sum_{j\ge J}t_jw_j\)，以及 \(A=\sum_{j\ge0}t_jw_j\sim(1+k/2)/m\)。把比值上下同时变号后分母为 \(S_L+2w_J\le 3e^m\)，误差分子为
\[
 A+W_J,\qquad W_J=2t_J w_J-T_J.
\]
在 \(J\le m+10k\) 时用[中心条带的负贡献](gamma_floor_ein_project_finite_zh.md)即可。额外一项 \(2t_Jw_J\) 即使为正，也只有 \(O(kw_m/m)\)。

只需排除存在 \(J>m+10k\) 满足 \(|A+W_J|<A/2\)。如有无穷多个这样的 \(k\)，取子列使 \(J/m\to\lambda\in[1,\infty]\)。

* 若 \(\lambda=1\)，则 \(t_J\gg k/m\)，前十项 \(t_{J+i}\) 与 \(t_J\) 的比值均至少 \(1/2\)（用 \(t_j=\log(j/m)+(-1)^j k/(2j)+O(1/j+k/j^2)\)），且 \(w_{J+i}/w_J\to1\)。故 \(W_J\le-t_Jw_J\)，其绝对值指数大。
* 若 \(1<\lambda<\infty\)，则 \(W_J/w_J\to\log\lambda\,(2-1/(1-1/\lambda))\)，由几何级数控制尾项。若 \(\lambda<2\)，此数为负且 \(w_J\) 指数大。若 \(\lambda>2\)，此数为正。
* 若 \(\lambda=\infty\)，则 \(T_J/(w_Jt_J)\to1\)，因为 \(w_{J+i}/w_J\le (m/J)^i\)，且 \(|t_{J+i}/t_J|\ll1+i\)。此时 \(W_J>0\)。

只剩 \(\lambda=2\)。令 \(x=m/J,\ U(x)=2-1/(1-x)\)，\(\sigma=(-1)^J\)。逐项展开到一次，
\[
 \frac{W_J}{w_J}=-\log x\,U(x)+\frac1J\left[
 xU'(x)+\frac{U(x)}2+\frac{\sigma k}2U(-x)
 +\frac{\log x}2(x^2U''(x)+2xU'(x))\right]+O(k/J^2).
\]
这是因为 \(t_{J+i}=-\log x+(i+1/2+\sigma(-1)^i k/2)/J+O((1+i)^2 k/J^2)\)，而 \(w_{J+i}/w_J=x^i(1-i(i+1)/(2J)+O((1+i)^4/J^2))\)。可先截在 \(i=20\log J\)，其余用几何级数界。

因 \(w_J\) 指数大，左侧必须指数小。首项有简单零点，故 \(s=J-2m=O(k)\)。代入 \(U(1/2)=0,\ U'(1/2)=-4,\ U''(1/2)=-16,\ U(-1/2)=4/3\)，乘以 \(m\) 得
\[
 (s+2)\log2-1+\sigma k/3=O(k^2 2^{-k}).
\]
若 \(s+2=0\) 显然不可能。其余情形与[对数的有限无理性度量](gamma_floor_ein_project_sparse_zh.md)矛盾，因为分母至多 \(O(k)\)。这完成全部截断的排除。
