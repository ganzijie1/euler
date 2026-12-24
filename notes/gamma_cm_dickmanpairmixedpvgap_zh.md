# 相邻尺度间的约束

记[三次代表](gamma_cm_dickmanpairmixedpvmoment_zh.md)为 \(W_N=r+tx+(1-x^2)(A+B(x-N-1))\)。从 \(N+1\) 层到 N 层，将多项式乘 x 再降次，坐标变换为
\[
 (r,t,A,B)\longmapsto(t,r,(N+1)A-t,A+(N+1)B).
\]
因为 \(x(r+tx)=t+rx-t(1-x^2)\)，而多项式部分的 F 变成 \((N+1+z)F(z)\)。变换的行列式为 \(-(N+1)^2\)，所有端点 l 和不除以阶乘的积分保持不变。

## 四维格嵌套

直接用原五列条件，记
\[
 \Gamma_N=\left\{(l_+/D,l_-/D,m_0+\sum_b l_bT_{b,0}/D,m_1+\sum_b l_bT_{b,1}/D): l_b,m_h\in\mathbb Z\right\}.
\]
这里有一个分母障碍，\(T_{b,1}(N+1)-T_{b,1}(N)=(-b)^N N! H_N\)。因此一般只能断言 \(L_N\Gamma_N\subseteq\Gamma_{N+1}\)，其中 \(L_N=\operatorname{lcm}(1,\ldots,N)\)。更一般地，\(M\ge N\) 时直接有
\(L_N\Gamma_N\subseteq\Gamma_M\)，因为 \(j! H_j/N!\) 在 \(j\ge N\) 的分母整除 \(L_N\)。不用逐层累乘。

## 固定 k 的刚性

对任意固定实数 \(G_0,G_1\)，令 \(X=(5/e,-e,G_0,G_1)\)，\(d_N=\operatorname{dist}_\infty(X,\Gamma_N)\)。则
\[
 \liminf_{N\to\infty}\frac{-\log d_N}{\log N!}=\frac12 .
\]
更精确地，固定 \(\epsilon>0,\ 1<c<1+2\epsilon\)。当 \(N\le M\le cN\) 足够大，且两个下标各自满足 \(d_j\le(j!)^{-1/2-\epsilon}\)，各自最近点必须完全相同。否则差乘 \(L_N\) 是 \(\Gamma_M\) 的非零向量，长度至多
\(2L_N(N!)^{-1/2-\epsilon}\)，与[四维格](gamma_cm_dickmanpairmixedpv_zh.md)的第一极小值至少 \((M!)^{-1/2-o(1)}\) 矛盾。
如果从某一项起每项都突破该界，递推就得到同一有理点等于 X，违背 e 的无理性。另一个方向由覆盖半径得出。

这一结论也适用于真正的积分参数。固定 k 为 1 时，若要用所述判据排除有理性，必须利用特定子序列。

## 分母可变时的秩界

令 \(2\le r\le5\)。设 \(1\le k_j\le(j!)^\lambda,\ Y_j\in\Gamma_j\) 满足
\[
 \|k_j X-Y_j\|_\infty\le(j!)^{-\sigma}.
\]
若 \(\sigma>1/2+\lambda/(r-1)\)，则取 c 略大于 1，在足够大的区间 \([N,cN]\) 内所有这样的 \((k_j,Y_j)\) 张成的空间维数至多 \(r-1\)，同一下标也允许取多个解。

事实上设 \(M=\lfloor cN\rfloor\)，将各向量统一乘 \(L_M\)，它们都落在 \(\mathbb Z\oplus\Gamma_M\)。若有 r 个独立向量，将其外积投影到含第一坐标的分量，得到 \(\bigwedge^{r-1}\Gamma_M\) 内非零元素。非零性由第一坐标函数在所张空间上秩为 1 得出。该元素长度至少 \((M!)^{-(r-1)/2-o(1)}\)，因为它是可分解向量，在所张有理子空间上为原始子格体积向量的非零整数倍，再用第一极小值及 Minkowski 定理。另一方面展开子式时各列减去第一列的相应 X 倍，得长度至多
\[
 O(L_M^r(M!)^\lambda (N!)^{-(r-1)\sigma}).
\]
只要 \(c(\lambda+(r-1)/2)<(r-1)\sigma\) 即矛盾。

取 \(r=2\)，连续两项的 \(Y_j/k_j\) 必须相同。因此对任意两个实参数，最小误差的负对数除以 \(\log N!\) 的下极限在
\[
 [1/2+\lambda/4,\ 1/2+\lambda]
\]
内。取 \(r=5\)，只要突破五列临界指数，附近一整段内的所有解就共处某个有理超平面。随 N 改变的超平面仍不能给出 X 的固定有理关系。
