# 对数消去的绝对值成本

沿用[两阶提升](gamma_central_lift_zh.md)的条件，\(20r\le M\le r^C\)。令 \(H\) 为正总权重下 \(\sum|c_{N,j}|\) 的最小值。以下证明
\[
 \log H=r\max(0,\log(r^2/M))+O_C(r\log\log r).
\]
若 \(M\ge r^2(\log r)^4\)，上界降至 \(O_C(r)\)。

## 生成元估计

除去满足 \(\sum_{p\ \mathrm{bad}}(\log p)/p<\infty\) 的一组素数，\(\mathbb F_p^\times\) 由小于 \(p\) 且至多为 \((\log p)^3\) 的素数生成。

在 \(P<p\le 2P\) 上令 \(y=(\log P)^3,\ s=\lfloor 2\log P/\log y\rfloor\)，取 \(s\) 个不同的至多 \(y\) 的素数相乘。所得集合 \(\mathcal A\subset[1,P^2]\) 有 \(\binom{\pi(y)}s=P^{4/3+o(1)}\) 个元素。对每个坏素数它占用至多一半的非零剩余类。因此由 Cauchy 不等式和有限 Fourier 正交性，
\[
 \sum_{a=1}^{p-1}\left|\sum_{n\in\mathcal A} e^{2\pi i n a/p}\right|^2\ge|\mathcal A|^2.
\]
所有这些分数在单位圆上的间距至少为 \(1/(4P^2)\)。对三角多项式 \(F(x)=\sum_{n\in\mathcal A}e^{2\pi i n x}\)，在每个点周围取长 \(1/(4P^2)\) 的区间。点值平方不超过区间平均加 \(\int |(|F|^2)'|\)。求和后由 Parseval 与 Cauchy 不等式得总上界 \(O(P^2|\mathcal A|)\)。故每段坏素数至多 \(P^{2/3+o(1)}\) 个，二进分段即证。

## 精确消去一组单位根

取 \(k=2r+2,\ Y=\lceil(\log k)^3\rceil\)，令 \(\mathcal P\) 包含全部满足
\[
 2<p\le Z=\min(k,\sqrt{M/(100Y)})
\]
的好素数。令 \(B=\prod_{p\in\mathcal P}p\)。下面构造支撑在 \([M,4M]\) 的整系数 \(X\)，使 \(\ell(X)=0,\ X(1)=B,\ \Phi_p\mid X\) 对所有 \(p\in\mathcal P\) 成立，且系数绝对值和为 \(e^{O_C(r)}\)。

对 \(s=1,p,p^2\) 取 \(u_s=s2^{h_s}\in[M,2M)\)。先放入 \(B E^{u_1}\)，对每个 \(p\) 再加
\[
 (B/p)(2E^{u_p}-E^{u_{p^2}}-E^{u_1}).
\]
对数值仅剩 \(\log 2\) 的整数倍，用 \(E^{2u_1}-E^{u_1}\) 修正。对每个 \(p\in\mathcal P\)，目前下标被 \(p\) 整除的总权重为 \(B/p\)。余下要将非零剩余类的权重调至每类 \(B/p\)。

固定 \(p\)。在非零剩余类上用边 \(a\mapsto la\)，其中 \(l<p,\ l\le Y\) 是素数。该图连通，故只需沿边作整数次权重转移。可以从一棵生成树的叶子开始，总代价不超过 \(p\) 倍初始偏差绝对值和。
为了将边转移实现于固定区间，将生成元 \(l\) 换成 \(s/t\)，其中 \(s=l,\ t\le l<2t\) 且 \(t\) 为二次幂，另保留 \(s/t=2/1\)。所得群不变。对一条边 \(a\mapsto as/t\)，取 \(c\equiv a/t\bmod p,\ 1\le c<p\)。构造
\[
 F(E)=E^h(E-1)\prod_{q\in\mathcal P,\ q\ne p}\Phi_q(E)\,G(E),
 \qquad h=\lceil M/t\rceil .
\]
要求 \(F(\zeta_p)=\zeta_p^c-1\)。这只需在 \(\mathbb Z[\zeta_p]\) 中用
\[
 G(\zeta_p)=\zeta_p^{-h}(1+\dots+\zeta_p^{c-1})
 \prod_{q\ne p}\frac{1-\zeta_p}{1-\zeta_p^q}.
\]
每个逆因子是少于 \(p\) 项的几何和，项数为 \(q^{-1}\bmod p\)。将指数模 \(p\) 约化可取 \(\deg G<p\)，系数绝对值和至多 \(p^{|\mathcal P|}\le e^{O(r)}\)。

加上 \(F(E^s)-F(E^t)\) 时，对数值变化是 \(F(1)\log(s/t)=0\)。在 \(p\) 处恰完成一次边转移，因为总和为零且模 \(\Phi_p\) 指定了剩余类系数之差。在其他各处均为零，即使 \(q\mid s\) 亦然。由于 \(s\le Y,\ s/t\le2,\ \deg F-h\le 2Z^2\)，支撑留在 \([M,4M]\)。所有边转移的系数绝对值和仍为 \(e^{O_C(r)}\)，因为不同素数的偏差都用初始表计算。这样得到了所需 \(X\)。

## 同时控制两阶系数

用[截断级数](gamma_central_lift_zh.md)中的 \(f_p=\lfloor(k-1)/(p(p-1))\rfloor\) 对 \(\mathcal P\) 中的素数清分母，其余用 \(e_p=\lfloor(k-1)/(p-1)\rfloor\)。将 \(X\) 乘相应乘积后仍记为 \(X\)。由坏素数的估计，
\[
 \log\|X\|_1\le(k-1)\max(0,\log(k/Z))+O_C(r).
\]
记 \(V_*\) 为 \(V\) 在 \(u=E-1\) 的前 \(k\) 项。由在固定小圆上的解析性，\(\|V_*\|_1\le e^{O(r)}\)。为避免整体平移的成本，将 \(V_* X\) 按首一多项式 \(u^k\) 作带余除法，余式在 \(u\) 的坐标中为整数，故在 \(E\) 坐标中也为整数。将商逐系数取最近整数，再乘回 \(u^k\) 并加上余式，得整系数 \(B\)。由于取整误差多项式 \(T\) 的系数至多 \(1/2\)，
\[
 B=V_*X+u^kT,\qquad
 \frac{X-W_r B}{u^k}=\frac{1-W_r V_*}{u^k} X-W_r T .
\]
这里直接做除法会令 \(T\) 下标从 0 开始。应将整个式子先除以 \(E^M\) 操作再移回，截断整性因 \(E^{-M}\) 在 \(u\) 处有整系数展开而保持。于是两式支撑均满足提升所需范围。固定的 Laurent 多项式 \((1-W_r V_*)/u^k\) 系数绝对值和为 \(e^{O(r)}\)，因为分子长 \(O(r)\)，乘以 \((1-E)^{-k}\) 只需前 \(O(r)\) 个二项式系数。代入两阶提升公式即得所述高度上界。

这里尚未控制 \(A=\sum c_{N,j}h_N\) 的既约分母。

## 误差的方向

可以指定 \(S\gamma-A\) 的正负方向，并同时满足
\[
 0<|S\gamma-A|\le
 \exp\left(r\max(0,\log(r^2/M))-2r\log(M/r)+O_C(r\log\log r)\right).
\]
这是将高度估计代入[插值上界](gamma_central_log_zh.md)。为保证符号，取 \(k=2r+2\)，将 \(B\) 改成 \(B+\lambda E^M(E-1)^k\) 并重算 \(J\)。此举保持 \(X,S\) 不变，且使 \(A\) 改变
\[
 -\frac{\lambda C_r (k-1)!}{2}
 \left(\frac1{(M)_k}+\frac1{(M+1)_k}\right),\qquad
 (M)_k=M(M+1)\cdots(M+k-1).
\]
这是对 \(h_M=(H_{M-1}+H_M)/2\) 求差分所得。单位变化量的绝对值为 \(\exp(-2r\log(M/r)+O_C(r))\)。取足够大的正或负整数使变化超过原误差上界即可，新增高度只要原高度上界乘 \(e^{O_C(r)}\)。

因此若 \(M=\lfloor r^\alpha\rfloor,\ 4/3<\alpha\le2\)，可得
\[
 0<|S\gamma-A|\le\exp(-(3\alpha-4+o(1))r\log r).
\]
若能在无穷多阶兼得 \(\log\operatorname{den} A\le(3\alpha-4-\varepsilon)r\log r\)，即可推出无理性。

