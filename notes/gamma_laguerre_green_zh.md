# 对数权 Jacobi 矩阵的预解式与加权列和

沿用[对数权的微分系统](gamma_laguerre_ladder_zh.md)。在 \(w=w_1\) 的正交基 \(e_j=(-1)^j p_j\) 中，乘 \(x\) 记为 \(J\)，其相邻项为 \(-b_j\)，\(b_j=j+O(1)\)。令
\[
 G(s)=(J+sI)^{-1},\qquad s>0.
\]
则矩阵元非负，且一致有
\[
 \sum_{j=0}^m(j+1)^{-1/4}G(s)_{jm}\ll \frac{(m+1)^{-1/4}}s.
\]

## 零点处的正解

记 \(h_j=e_j(0)>0\)，三项递推给 \(Jh=0\)。对有限序列 \(v\) 有恒等式
\[
 \langle Jv,v\rangle=\sum_{j\ge1}b_j h_jh_{j-1}
 |v_j/h_j-v_{j-1}/h_{j-1}|^2 .
\]
可先对 \(J\) 的有限主块使用零延拓。其加 \(sI\) 后的逆逐项非负，因为正定且非对角元非正，或由取绝对值不增能量得到。有限逆的矩阵元趋于 \(G(s)\)，因为多项式在 \(L^2((x+s)w)\) 中稠密，有限维解是能量投影。有限主块乘截断的 \(h\) 在最后一项多出非负数，故
\[
 \sum_{i\ge0}G(s)_{ji}h_i\le h_j/s.
\]

用 \(D=x\partial_x\) 及 \(\alpha=x\psi'/\psi\) 的记号，
\[
 1+\alpha(x)=\frac1{\log x}-\frac1{x-1}
 =\int_0^\infty \frac{ds}{(x+s)(\log^2s+\pi^2)}=:g(x).
\]
沿负实轴作钥匙孔围道，1 处奇点可去，零点有界，大圆上函数趋于零，跳跃给所列密度。因 \(g(0)=1\)，\(g(J)\) 元素非负且 \(g(J)h\le h\)。

将 \(De_j\) 的[展开](gamma_laguerre_ladder_zh.md)代入 \(x=0\)，得到
\[
 jh_j=b_jh_{j-1}+\sum_{i<j}g(J)_{ji}h_i .
\]
和式在 \([0,h_j]\) 内，故 \(h_{j-1}/h_j=1+O(1/j)\)，从而在 \([m/2,m]\) 上各 \(h_j\asymp h_m\)。

## 对角线与列衰减

以下令 \(m\ge4\)，取 \(\ell=\min(m,\max(1,\sqrt{m/s}))\)。若 \(\ell>1\)，在 \(m\) 左边取约 \(\ell/2\) 个相邻点（包括 \(m\)），对 \(v_j/h_j\) 从平均值到端点作差并使用柯西不等式，得
\[
 |v_m|^2\ll\ell^{-1}\|v\|_2^2+(\ell/m)\langle Jv,v\rangle .
\]
因 \(\ell^2s\le m\) 得 \(G_{mm}(s)\ll 1/(s\ell)\)。当 \(\ell=1\) 直接用算子范数。

对有限主块中的第 \(m\) 列 \(u\)，取 \(d_j=\exp(\epsilon(m-j)_+/\ell)\)。当 \(s\ge1/m\)，
\[
 \langle (J+sI)du,du\rangle=u_m+\sum_{j\ge1} b_j(d_j-d_{j-1})^2 u_j u_{j-1}
 \le u_m+C\epsilon^2 s\|du\|_2^2 .
\]
因为变化只在 \(j\le m\) 且 \(m/\ell^2\le s\)。取固定小的 \(\epsilon\)，让主块趋于无穷得 \(\|du\|_2\ll1/(s\sqrt\ell)\)。当 \(s<1/m\) 权一致有界，由无权估计亦成立。最后
\[
 \sum_{j\le m}(j+1)^{-1/2}d_j^{-2}\ll \ell/\sqrt m
\]
由在 \(m/2\) 处分段求和得到。柯西不等式即得所需结论，小 \(m\) 由算子范数直接处理。
