# 前向差分上的单位总权重

令 \(u=E-1,\ W_j=\sum_{i=0}^{j-1}(-u)^i/(i+1)\)，其中 \(E\) 将下标增加 1。令 \(H_0=0\)。对充分大的整数 \(k\)，存在整数权重 \(c_{n,j}\)，满足
\[
 n\asymp k^2,\qquad k\le j\le2k,\qquad
 \sum|c_{n,j}|\le e^{O(k)},\qquad
 \sum c_{n,j}=1,\qquad \sum c_{n,j}W_j\log n=0.
\]
有理数 \(A=\sum c_{n,j} H_{n-1}\) 可在 \(\gamma\) 两侧分别构造，且
\[
 0<|\gamma-A|\le (2k)^{-2k}e^{O(k)} .
\]

## 解析估计

由调和数的积分表示，
\[
 \log n-H_{n-1}+\gamma=\int_0^1 x^{n-1}
 \left(\frac1{1-x}+\frac1{\log x}\right)dx.
\]
这可通过对 \(n\) 作差并取无穷远极限验证。又对 \(i\ge1\)，
\[
 (-1)^{i-1}\Delta^i\log n
 =\int_0^1 \frac{x^{n-1}(1-x)^i}{-\log x}\,dx .
\]
因此 \(W_j\log n-H_{n-1}+\gamma\) 恰为后一个积分乘 \(1/(i+1)\) 从 \(i=j\) 起的和。由几何级数与 \(-\log x\ge1-x\)，有
\[
 0<W_j\log n-H_{n-1}+\gamma\le
 \frac{(j-1)!}{(j+1)(n-1)n\cdots(n+j-2)} .
\]

## 需要构造的多项式

写 \(K=2k,\ L=\operatorname{lcm}(1,\ldots,K),\ V=u/\log E\)。对多项式记 \(\ell(E^n)=\log n\)，系数绝对值和记作 \(\|\cdot\|_1\)。先构造 \(X\in L^{-1}\mathbb Z[E]\)，使
\[
 X(1)=1,\quad \ell(X)=0,\quad
 VX\bmod u^K\in\mathbb Z[u]/(u^K),\qquad
 \|X\|_1\le e^{O(K)}.
\]
支撑将始终在固定正数倍的 \(K^2\) 之间。截断在 \(E=1\) 进行。

## 局部替换的步长

对每个 \(p\le K\)，取 \(P=p^{\lfloor\log_p K\rfloor}\)。若 \(P(p-1)\ge K\)，置 \(Q=P\)，否则置 \(Q=pP\)。于是 \(Q\le 2K\)。断言
\[
 V(E)\,(E^Q-1)/P\bmod u^K\in\mathbb Z_p[u]/(u^K).
\]
因为左端未截断时为 \((Q/P)uV(E^Q)\)。\(V(1+u)\) 在 \(u^j\) 处系数的赋值至少为 \(-\lfloor j/(p-1)\rfloor\)，这是由 \(\log(1+u)/u\) 的逆级数得到。展开 \((E^Q-1)^j\)，次数 \(i<K\) 处至少有 \(\max(0,j-\lfloor i/Q\rfloor)\) 个因子贡献一份 \(p\)。因 \(\lfloor i/Q\rfloor\le p-2\)，足以抵消损失。

所以在 \(L^{-1}\mathbb Z[E]\) 中随意将单项式指数换成模 \(Q\) 同余的正整数，不改变乘 \(V\) 后截断的 \(p\) 进整性。
## 每个素数处构造一个解

取 \(2^h,3^l\) 分别为不小于 \(K\) 的最小相应幂，置 \(D=2^h3^l\)。写
\[
 X_0=E^D-h(E^{2D}-E^D)-l(E^{3D}-E^D).
\]
显然质量为 1，对数值为零。对固定 \(p\)，取 \(T=2^h\) 若 \(p\ne2\)，否则 \(T=3^l\)。令 \(A=D/T,\ U=Q\lceil T/Q\rceil\)。定义
\[
 M_{s,t}(F)=F(E^s)-F(E^t).
\]
对 \(F(1)=0\)，此操作给出零总和与零对数值。记 \(w_i=[E^i]W_K\)，取 \(K\le a_i<K+Q\) 使 \(a_iT\equiv i\bmod Q\)。
置
\[
 X_p=X_0+\sum_i w_i M_{a_i,A}(E^T-E^U)
 +hM_{2,1}(E^D-E^{AU})+lM_{3,1}(E^D-E^{AU}).
\]
因为 \(Q\mid U\)，在模 \(E^Q-1\) 下，后两项抹去 \(X_0\) 的两项对数修正，中间之和为 \(\sum_i w_i(E^i-E^D)\)。故 \(X_p\equiv W_K\) 在此模数下成立，且商属于 \(L^{-1}\mathbb Z[E]\)。由步长引理及 \(VW_K\equiv1\bmod u^K\)，所需截断在 \(p\) 处整。

## 同时取整

按中国剩余定理，取整数 \(b_p\)，模每个素数 \(q\le K\) 的幂 \(q^{K+\lfloor\log_q K\rfloor}\) 同余于 \(\mathbf1_{p=q}\)。于是
\(X_0+\sum_p b_p(X_p-X_0)\) 在所有素数处都满足截断整性。为避免系数过大，逐项处理其中的 \(M_{s,t}(F)\)，把 \(b_p\) 和相应标量都计入 \(F\)。

设 \(F\) 支撑在 \([n,n+D']\)，其中 \(D'\ge2K\) 且 \(D'=O(K^2)\)，取 \(n\) 为原支撑的最小下标，必要时向右扩展。与[对数截断取整](gamma_central_sharp_zh.md)一样，将 \(E^{-n}F\) 在
\[
 u^K E^j\ (0\le j\le D'-K),\qquad
 L u^j\sum_{i=1}^{K-1}\frac{(-1)^{i-1}u^i}{i}\ (0\le j\le K-2)
\]
组成的基上展开，减去各系数的最近整数倍基向量，再移回。所得多项式系数仍在 \(L^{-1}\mathbb Z\)，绝对值和至多 \(e^{O(K)}\)。第二组移回并伸缩 \(E\mapsto E^s\) 后，乘 \(V\) 截断恰为
\(Ls E^{ns}(E^s-1)^j u\)，在所有素数处整。第一组截断后全为零。因为两类伸缩分别为 \(s,t\asymp K,\ n,D'\asymp K\) 和 \(s,t\le3,\ n\asymp K^2,\ D'=O(K^2)\)，新支撑仍在二次区间内。所得 \(X\) 达到全部要求。
## 整数权重的实现

令 \(V_*=V\bmod u^K\)。照[商取整](gamma_central_height_zh.md)的方法，将 \(V_*X\) 除以 \(u^K\)，先移除公共的最低单项式，商逐系数取最近整数，保留整数余式，移回得整系数 \(B\)。则
\[
 B=V_* X+u^K T,\qquad G=L(X-W_KB)/u^K\in\mathbb Z[E].
\]
因 \(T\) 各系数至多 \(1/2\)，且 \((1-W_K V_*)/u^K\) 的次数为 \(O(K)\)、系数绝对值和至多 \(e^{O(K)}\)，所以 \(B,G\) 具有相同的高度上界。两者支撑均在二次区间内。

区间 \(k<j\le 2k\) 的最小公倍数就是 \(L\)，所以可取整数 \(a_j\) 使 \(\sum a_j/j=1/L\)。可先取任意解，对 \(j<K\) 将 \(a_j\) 模 \(j\) 约化并由最后一项吸收整数部分，从而 \(|a_j|=O(K^2)\)。于是
\[
 X=W_K B+\sum_{j=k+1}^K
 (-1)^{j-1} a_j u^{K-j+1}G(W_j-W_{j-1}).
\]
这给出所需的整数权重，总权重为 \(B(1)=1\)，有理项为 \(A=\sum [E^n]B\,H_{n-1}\)。

取 \(m\asymp K^2\)，将 \(B\) 加上整数倍 \(E^m u^K\) 可使有理项按
\[
 \Delta^K H_{m-1}=-\frac1{K\binom{m+K-1}K}
\]
变化。实际上整体误差可以按最高阶 \(K\) 估计。由于 \(\ell(X)=0\)，有
\[
 \gamma-A=\sum_n [E^n]B\,(W_K\log n-H_{n-1}+\gamma)
  +L^{-1}\sum_n [E^n]G\,\Delta^K\log n.
\]
第二项中 \(|\Delta^K\log n|\le\int_0^1 x^{n-1}(1-x)^{K-1}dx\)。两部分合计至多为 \(K^{-K}e^{O(K)}\)，而单位调整量的绝对值也为 \(K^{-K}e^{O(K)}\)。所以修改 \(B\) 并重算 \(G\)，用至多 \(e^{O(K)}\) 倍的调整即可严格越过已知误差界，正负方向任选。

[程序验证](check_gamma_forward_unit.py)在 \(K=4,6,8,10,12,16,20\) 逐一检查了对数投影、质量、两类多项式的整性及分解恒等式。原始取整时 \(K=20\) 给出约 \(6.07\cdot10^{-35}\) 的正误差，但分母有 4686 比特。

