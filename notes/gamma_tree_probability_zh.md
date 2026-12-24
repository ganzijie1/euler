# 质量为一的有理权重与两个输出的实端大小

沿用[伸缩概率](gamma_tree_dilation_zh.md)的 \(W_m,T_d\)。对 \(n\ge2\) 存在有理权重
\[
 V_n=\sum_{m=n}^{2n} a_m W_m,\qquad
 \sum a_m=1,\quad \sum |a_m|=O(\log n),
\]
使全部素数对数消去。因此 \(\sum a_m S_m\) 为有理数，逼近 \(\gamma\) 的误差至多 \(O(|\rho|^{-n}(\log n)/\sqrt n)\)。这是实端估计，不含清分母代价。

## 直接构造

对正整数 \(j\)，[逆变换](gamma_tree_index_zh.md)给出
\[
 e_j=\sum_{m=1}^j b_m(1/j)W_m,\qquad
 b_m(X)=mX\prod_{1\le i<m}(1-iX).
\]
这些系数非负且和为 1。置
\[
 c_m=\sum_{l=0}^\infty b_m(2^{-l}),\quad
 Z=\sum_{m<n}c_m(W_m-W_n),\qquad V_n=e_1+(T_2-I)Z.
\]
因 \(b_m\) 是无常数项的整系数多项式，\(c_m\) 是分母整除 \(\operatorname{lcm}_{1\le r\le m}(2^r-1)\) 的有理数。又
\(\sum_{m<n} b_m(2^{-l})\le\min(1,n^2 2^{-l})\)，故 \(\sum_{m<n} c_m=O(\log n)\)。由伸缩的正性，\(V_n\) 的 \(W\) 基系数绝对值之和亦为 \(O(\log n)\)。

由 \(Z\) 质量为零，伸缩作差不会留下 \(\log2\) 或其他素数对数。对 \(1\le r<n\)，\(W_m\) 的第 \(r\) 个倒数矩在 \(m>r\) 时为零，故 \(Z\) 的第 \(r\) 个倒数矩正好为 \(\sum_{l\ge0}2^{-lr}\)。乘以 \(2^{-r}-1\) 后抵消 \(e_1\) 的矩。因此 \(V_n\) 的 \(W_m\) 展开没有 \(m<n\) 的项，而最大下标不超过 \(2n\)。

## 第二个方向

令 \(L\) 为 \(W_n,\ldots,W_{2n+4}\) 权重坐标中所有对数消去的实子空间。用欧氏范数。令 \(A\) 为质量，\(B\) 为对调和数的作用。则
\[
 \log\|(A\wedge B)|_L\|=-n\log|\rho|+O(\log n).
\]
上界由 \(B-\gamma A\) 的实误差给出。为证下界，设
\[
 q_k(d)=\frac{1}{(k-1)!}\sum_{j=1}^k(-1)^{k-j}\binom kj j^{k-1}(H_{dj}-\log(dj)).
\]
按[系数积分](gamma_tree_coefficients_zh.md)，把核 \(B(s)\) 换为 \(B(s/d)/d\)，得到 \(q_k(2)=O((4\pi)^{-k})\)。由[复鞍点](gamma_tree_radius_zh.md)，\(k=n+1,n+2\) 中至少有一个满足 \(|q_k(1)|\gg|\rho|^{-n}/\sqrt n\)。令 \(U=(T_2-I)(W_k-W_{k-1})\)，它在 \(L\) 中，质量为零，系数绝对值之和至多 4，且 \(B(U)=q_k(2)-q_k(1)\)。取 \(U,V_n\) 两行便得到所需下界。

## 误差的两个连续项

记 \(R_n=B(V_n),\ C_k=\sum_{m\le k} c_m\)。由定义作差得
\[
 R_{k+1}-R_k=C_k(q_{k+1}(1)-q_{k+1}(2)),\qquad
 C_k=\sum_{l\ge0}\left(1-\prod_{i=1}^k(1-i/2^l)\right).
\]
对 \(2^l\ge k\) 乘积在 \([0,\exp(-k(k+1)/2^{l+1})]\) 中，且差至多 \(k(k+1)/2^{l+1}\)。其余乘积为零。因此
\(C_k=2\log_2 k+O(1)\)。由此和鞍点估计，
\[
 \max(|R_n-\gamma|,|R_{n+1}-\gamma|,|R_{n+2}-\gamma|)
 \asymp (\log n)|\rho|^{-n}/\sqrt n.
\]
[有理递推脚本](verify_gamma_tree_probability.py)计算了这些值。
