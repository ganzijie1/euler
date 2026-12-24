# 两个精确插值系统消去对导子在素数处的增长假设

在 \(K=\mathbb Q(\gamma,\log p:p\text{ 为素数})\) 中，对 \(s=1,2\) 分别定义
\[
 \gamma+\log(m+s)-f_{m+s}
   =\sum_{k=1}^m c_k^{(s)}L_k(m+s),\qquad m\ge1.
\]
则 \(\gamma\) 超越于素数对数域当且仅当存在非零 \(\mathbb Q\) 导子 \(D:K\to\mathbb C\)，满足
\[
 Dc_m^{(1)}=o(m\log^2m),\qquad
 \limsup |Dc_m^{(2)}|^{1/m}<3.
\]
这里无须预先限制 \(D\log p\) 的大小。

## 两组系数

由[一阶渐近](gamma_bernoulli_tangent_zh.md)的证明，写 \(h_s=1/12-c_1^{(s)}>0\)，则
\[
 b_m^{(s)}=(-1)^m c_m^{(s)}
 \sim-\frac{2^s h_s}{\Gamma(s)}m^{s-2}\log(2m).
\]
确实，固定偏移时 \(u_k(m+s)/u_k(k+s)\le((k+s)/(m+s))^{2k}\)。用[固定偏移](gamma_bernoulli_rigid_zh.md)的逐项极限，对 \(k\ge2\) 加权 \((m/k)^2\) 后非对角行和仍趋零，证明与偏移 1 相同。

## 在有限截断上控制未知赋值

令 \(d(n)=D\log n,\ a_j=\sum_{i=0}^j(-1)^i\binom ji d(i+1)\)。取 \(\varphi=(1+\sqrt5)/2<r<\sqrt3\)，使两列导数的指数增长率均严格小于 \(r^2\)。记
\[
 M_n=\max_{0\le j\le n}|a_j|r^{-j},\quad T=S^2-S,\quad Sa_n=a_{n-1},\quad
 H_n=\sum_{\ell\ge0}T^\ell a_n.
\]
负下标取零。对第 \(s\) 个系统求导并除以 \(b_m^{(s)}\)，记
\[
 Z_m^{(s)}=\frac{D\gamma+d(m+s)-\sum_{k\le m}(Dc_k^{(s)})L_k(m+s)}{b_m^{(s)}} .
\]
与[两行合并](gamma_bernoulli_pair_zh.md)的移位计算相同，得到
\[
 Z_m^{(1)}=H_{2m}+o(1)r^{2m}M_{2m},\qquad
 Z_m^{(2)}=H_{2m}-H_{2m+1}+o(1)r^{2m+1}M_{2m+1}.
\]
这里各行分别用自己的 \(b_{m-\ell}^{(s)}/b_m^{(s)}\) 替换 1，误差趋零由 \(r^{-1}+r^{-2}<1\) 得到。

二项反演给 \(|d(m+s)|\le(1+r)^{m+s-1} M_{m+s-1}\)。由于 \(1+r<r^2\)，除以 \(b_m^{(s)}\) 后这一项仍可吸收到上述误差。其余各项由导数增长率和 \(|L_k(m+s)|=O(1)\) 控制。因而 \(|H_n|r^{-n}\le O(1)+o(1)M_n\)，用 \(a=(1-T)H\) 得 \(M_n=O(1)\)。

现在[偶阶差分限制](gamma_bernoulli_additive_zh.md)的差分假设成立，但 \(d\) 暂时只有指数增长上界。由二项反演得 \(|d(n)|=O((1+r)^n)\)，故可直接用[半径论证](gamma_bernoulli_radius_zh.md)和[导子判据](gamma_bernoulli_derivation_zh.md)完成必要推论。

反向取 \(D\gamma=1,\ D\log p=0\)，则两组边界递推都给 \((Dc_m^{(s)})L_m(m+s)\to1\)，满足要求。
