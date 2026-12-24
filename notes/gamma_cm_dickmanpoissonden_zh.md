# 有限矩阵消去对数后的分母

沿用[实端误差](gamma_cm_dickmanpoisson_zh.md)。固定整数 \(m\ge1,\ a\ge m+1\)，定义
\[
 T_n=(N/D)(n^{-a}),\qquad r_n=(2T_n-T_{n^2})/m.
\]
这里 N 和 D 的阶数跟随下标变化。则
\[
 r_n-\gamma=\frac{c}{n}+O_m(\log(n)/n^2),\qquad
 c=\begin{cases}-1-2/m&a=m+1,\\1&a\ge m+2.\end{cases}
\]
而 \(r_n\) 的最简分母至少为常数乘 \(n^a\)。

事实上，权重中 \(l=1\) 与 \(l=0\) 的比值为 \((n+1)^m/n^a\)。由上文的可和支配，第二项以后的总贡献在减去 \(mH_n\) 后为 \(O_m(n^{-2})\)。所以
\[
 T_n=mH_n-\mathbf1_{a=m+1}(m+1)/n+O_m(\log(n)/n^2).
\]
其中 \(\operatorname{Ein}(n^{-a})=O(n^{-a})\)。代入 \(H_n=\log n+\gamma+1/(2n)+O(n^{-2})\) 得结论。

对于分母，\((n!)^m b_j/j!\) 是整数。这是因为多项式
\((n!)^m R(X)\) 有整数系数，展开到首一的 \(\prod_{i=1}^j(X+i)\) 基仍有整数系数。由显式公式，
\((n!)^m D,(n!)^m N\) 都有整数系数，次数为 \(mn,mn-1\)，最高次系数分别为 \((-1)^{mn},(-1)^{mn}\)。倒序后代入 \(n^a\)，得
\[
 T_n=n^a u/v,\qquad \gcd(uv,n)=1.
\]
\(T_{n^2}\) 同理含 \(n^{2a}\) 这个分子因子，故 \(r_n\) 的既约分子至少被 \(n^a/\gcd(n^a,m)\) 整除。由于 \(r_n\to\gamma>0\)，最简分母也至少为常数乘 \(n^a\)。因此清分母后的误差绝对值趋于无穷。
## 更强的高度下界

记 \(T_{m,n}(Z)=(N/D)(1/Z)\)，\(Z\ge2\) 为整数，\(M=mn,\ k=\lfloor(M+n)/2\rfloor\)。若 \(T_{m,n}(Z)=p/q\) 既约，则
\[
 (|p|+q)\, 4^{k+1}(k+1)!\ge Z^k .
\]

令 \(\mathcal F(z)=z\sum_{i\ge0}(-1)^i i!z^i\)。因 \(R(X)=\binom Xn^m\) 在 \(0,\dots,n-1\) 全消失，[共同逼近公式](gamma_cm_dickmanharmonicjet_zh.md)给出
\[
 q\mathcal F(Z)\equiv p\pmod{Z^{M+n+1}} .
\]
这里形式级数按模数截断。相应整数多项式分母常数项为 \(\pm1\)，故可以代入并约分。

再对 \(j=k,k+1\) 取 \(m=1,n=j\) 的整数分母与分子 \(A_j,B_j\)，使
\(A_j\mathcal F-B_j\) 的消失阶恰为 \(2j+1\)。二者次数至多 j。行列式 \(A_{k+1} B_k-A_k B_{k+1}\) 的次数至多 \(2k+1\)，消失阶恰为 \(2k+1\)，所以在 Z 非零。至少有一行的 \(p A_j(Z)-q B_j(Z)\) 为非零整数，且被 \(Z^{2k+1}\) 整除。

在单重情形 \(|b_i|=\binom ji\)，故两多项式的系数绝对值至多 \(2^j j!\)，代入 Z 后至多 \(4^j j! Z^j\)。比较上下界得证。

取 \(Z=n^a,\ a\ge m+1\)，由 \(T_n=O_m(\log n)\) 得
\[
 \log\mathrm{den}(T_n)\ge\tfrac12(m+1)(a-1)n\log n-O_{m,a}(n).
\]
直接从整数多项式代入又知 \(\log\mathrm{den}(T_n)=O_{m,a}(n\log n)\)，因为有限差分给出 \(|b_j|\le\exp(O_m(n))\)。因此
\[
 \log\mathrm{den}(r_n)\ge (m+1)(a-1)n^2\log n-O_{m,a}(n^2).
\]
这里用了 \(T_{n^2}=2T_n-mr_n\)。即使改变较小尺度上的有理修正，只要它的对数高度是 \(o(n^2\log n)\)，这个大尺度的主要分母代价仍会保留。
[280 组整数检查](verify_gamma_cm_dickmanpoissonden.py) 核对了高度和截断同余。[48 组高精度数值检查](verify_gamma_cm_dickmanpoisson.py) 核对了实端误差等式。
