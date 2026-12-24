# 低增长导子与欧拉常数的超越性

令 \(K=\mathbb Q(\gamma,\log p:p\text{ 为素数})\)，用[三角系统](gamma_bernoulli_recover_zh.md)定义所有 \(c_m\)。以下等价

1. \(\gamma\) 超越于 \(\mathbb Q(\log p:p\text{ 为素数})\)。
2. 存在非零的 \(\mathbb Q\) 导子 \(D:K\to\mathbb C\)，满足
\[
 \limsup_n |D\log n|^{1/n}\le1,\qquad Dc_m=o(m\log^2 m).
\]

这比无理性目标更强。以下论证不假定 Schanuel 猜想。第 2 条的存在性仍未知。

## 允许的变化

写 \(d(n)=D\log n,\ g=D\gamma\)。由乘法的对数公式，\(d\) 完全加性。先放宽要求至 \(\limsup_m |Dc_m|^{1/m}<3\)。对三角系统求导，有
\[
 \sum_{k=1}^m c_k L_k^d(m+1)
 =g+d(m+1)-\sum_{k=1}^m (Dc_k)L_k(m+1).
\]
因 \(|L_k(m+1)|\le |L_k(k+1)|=O(1)\)，[单行定理](gamma_bernoulli_single_zh.md)给出 \(d(n)=C\log n\)。故
\[
 \sum_{k=1}^m (Dc_k)L_k(m+1)=g-C\gamma+C f_{m+1}.
\]
用[边界递推](gamma_bernoulli_rigid_zh.md)可知
\[
 (Dc_m)L_m(m+1)=g-C\gamma+C f_{m+1}+o(1).
\]
具体地，非对角行和为 \(O(1/m)\)。对 \(k\le m/2\)，用 \(((k+1)/(m+1))^{2k}\) 提出前两次幂，剩余由几何级数控制，和为 \(O(m^{-2})\)。对 \(k>m/2\)，在积分中用 \(z^{m-k}\le z\)，由固定偏移 1 和 2 的渐近得每项 \(O(1/m)\)，还需控制项数。单独保留 \(m-k=1\)，其余用 \(z^{m-k}\le z^2\) 和偏移 3 的渐近，合计 \(O(1/m)\)。因此递推先给出对角项为 \(O(\log m)\)，再代回得到误差 \(O(\log m/m)\)。

由于 \(L_m(m+1)\sim(-1)^{m+1}/(2m\log(2m))\)，第 2 条强制 \(C=0\)。此时非零导子必有 \(g\ne0\)。在特征零域上，对代数元的最小多项式求导可知，这只可能在第 1 条成立时发生。

反向若第 1 条成立，在有理函数域上取 \(D\gamma=1,\ D\log p=0\)。由递推直接得 \((Dc_m)L_m(m+1)\to1\)，满足要求。

## 与有理性假设的关系

即使 \(\gamma\) 有理并假设所有素数对数代数独立，也有对数缩放导子 \(D\log p=\log p\)。此时 \(g=0,\ |Dc_m|\sim2m\log^2m\)。它恰好落在界外。因而仅由对数的代数独立性得到的这个变化无法建立第 2 条。
