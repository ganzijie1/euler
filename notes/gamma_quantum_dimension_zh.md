# 一个整数的逼近指数与集合大小

用[单项判据](gamma_quantum_single_zh.md)的整数 \(b_j\)。对 \(\alpha\ge0\)，令
\[
 S_\alpha=\{t\in[0,1]:\|tb_j\|_{\mathbb Z}=o(j^{-\alpha})\}.
\]
则其 Hausdorff 维数等于 \(\max(1-\alpha/2,0)\)。当 \(\alpha\ge2\) 时该集合至多可数。因而希望仅由此条件恢复三维递推时，指数至少为 2。[七项消元](gamma_quantum_seven_zh.md)给出的充分指数为 6。

## 相邻项比值

记 \(A_j=(j+h)!/h!\)。由[三列估计](gamma_quantum_balancedbasis_zh.md)，第三行第三项的绝对值为 \(\asymp A_j^2\)，第二行减去第三行的 \(1/e\) 倍后余项为 \(o(A_j^2)\)。更精确地，归一化矩阵末项 \(W_2\) 的绝对值趋于 \(e^{-1/4}\)。这是因为零点余项交错，起始次数 \(k=j+h+2\)，取两次 \(\theta\) 后绝对值第 m 项为
\[
 \frac{(k+m)^2}{(k-1)^2 m!}
 \prod_{l=1}^{m}\left(\frac{h+l}{k-1+l}\right)^2 .
\]
逐项趋于 \(4^{-m}/m!\)，且被可求和列控制。按末列展开归一化行列式，余下两项趋于零。因此
\[
 |b_j|\sim e^{-3/4}A_j^2,\qquad
 |b_{j+1}/b_j|/j^2=
 \begin{cases}4+o(1)&\delta=0,\\16+o(1)&\delta=1.\end{cases}
\]
特别地 \(\log|b_j|=2j\log j+O(j)\)。

## 区间计数

令 \(q_j=|b_j|\)。对满足 \(\|tb_j\|\le\epsilon_j\) 的 t，考虑以 \(z/q_j\) 为中心、半径 \(\epsilon_j/q_j\) 的区间。若 \(\epsilon_j\to0\)，每个区间相交的下一层区间数至多为
\(1+2\epsilon_j q_{j+1}/q_j+2\epsilon_{j+1}\)。
若 \(j^2\epsilon_j\to0\)，则最终每个区间至多有一个后代。同样，对全部 \(\alpha\ge2\) 可以统一用 \(\epsilon_j=1/(40j^2)\) 给出至多可数的结论，只需对起始层取可数并。

对 \(0<\alpha<2\) 取 \(\epsilon_j=j^{-\alpha}\)，从固定层到第 n 层所需区间数至多为
\(\exp((2-\alpha)n\log n+O(n))\)，得到维数上界。零指数的上界由环境维数得到。

对 \(0\le\alpha<2\) 取 \(\epsilon_j=j^{-\alpha}/\log j\)，从充分大层开始，每个区间至少完整包含 \(c j^{2-\alpha}/\log j\) 个下一层区间，其中 c 是正常数。每层均分质量，得到支撑于所求集合的概率测度。第 n 层任一区间的质量至多为
\(\exp(-(2-\alpha+o(1))n\log n)\)。若一个区间长度 r 介于 \(1/q_{n+1}\) 与 \(1/q_n\) 之间，则它至多碰到三个第 n 层区间。故对每个 \(d<1-\alpha/2\)，质量至多为 \(O_d(r^d)\)。对任意覆盖求和即得下界。
