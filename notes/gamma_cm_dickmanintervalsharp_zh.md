# 区间非负条件的两项估计

固定 s，令 \(r=s+1\)，采用[区间非负证书](gamma_cm_dickmaninterval_zh.md)的假设和[最小正代表](gamma_cm_dickmanjetround_zh.md) \(\lambda\)。令
\[
 T_n=\lambda r!(r-1)!(2/n)^{2r},\qquad
 D_n=2\log(n/2)+\gamma+1/r-2H_r .
\]
若存在证书，则 \(\delta\ge T_n(D_n-o(1))\)。若 \(s!\mid b,\ |b|\le n^D\)，则对任意固定 \(\epsilon>0\)，充分大 n 时 \(\delta\ge T_n(D_n+\epsilon)\) 保证存在证书。

## 端点核

令 h 表示 \(1-t\)。在次数至多 m 且 \(p(0)=1\) 的实多项式中，最小化 \(\int_0^1 h^s p(h)^2dh\)。极小元记 \(p_m\)，极小值记 \(C_m\)。有
\[
 C_m=\frac1{r\binom{m+r}{m}^2}.
\]
事实上 Gram 矩阵为 \(G_{ij}=1/(r+i+j),\ 0\le i,j\le m\)，极小值是 \(1/(G^{-1})_{00}\)，由 Cauchy 行列式得到公式。极小元与所有在 0 为零的同次上限多项式正交。对实数 r 求导，因极小元的导数在 0 处为零，概率测度 \(d\mu=h^s p_m^2dh/C_m\) 满足
\[
 \mathbb E_\mu[-\log h]=-\partial_r\log C_m
 =1/r+2(H_{m+r}-H_r)
\]
最后一步取整数 r。

## 两侧尾界

有 \(\|p_m\|_\infty=O_s(1)\)，由 Markov 不等式在最大点附近长度 \(\gg m^{-2}\) 的区间上积分即得。因此 \(\mu(m^2h<u)\ll_s u^r\)。另一侧对 \(4\le u\le m^2\)，取 \(l=\lceil 2m/\sqrt u\rceil\) 及 \(h=\sin^2(\theta/2)\)，令
\[
 W(h)=\left(\frac{\sin(l\theta/2)}{l\sin(\theta/2)}\right)^2 .
\]
这是次数至多 \(l-1\)、取值介于 0 和 1 的多项式，在 \(m^2h>u\) 处不超过 \(1/4\)。因 \(p_m W\) 在零点等于 1，故
\[
 \mu(m^2h>u)\ll 1-C_{m+l}/C_m\ll_s u^{-1/2}.
\]
于是 \(\log(m^2h)\) 有一致有界的所有固定阶绝对矩。由 \(w(1-h)=-\log h-\gamma+o(1)\) 及 w 有正下界，写 \(W_0=w(1-h)\)，则
\[
 \mathbb E W_0=2\log m+\gamma+1/r-2H_r+o(1),
 \quad 1/\mathbb E(1/W_0)=\mathbb E W_0+o(1).
\]
后一式可用恒等式
\((\mathbb EW_0)^2\mathbb E(1/W_0)-\mathbb EW_0
 =\mathbb E((W_0-\mathbb EW_0)^2/W_0)\)。
右侧在 \(W_0\ge\log m\) 时为 \(O(1/\log m)\)，另一部分由四阶中心矩和正下界得 \(o(1)\)。
## 任意非负多项式的下界

对次数不超过 m 的 q，利用极小元的正交性，
\[
 q(0) C_m=\int h^s p_m q\,dh,\qquad
 \int h^s W_0 q^2\,dh\ge q(0)^2 C_m/\mathbb E(1/W_0).
\]
若 \(\mathcal LU=h^s Q(h)\)，则 \(Q(0)\ge\lambda\)。取 \(m=\lceil(n+1-s)/2\rceil\)。Q 可写为若干 m 次以下（含 m）平方项与 \(h(1-h)\) 乘若干平方项之和。确实，\((1+x^2)^{2m}Q(x^2/(1+x^2))\) 是实轴非负多项式，按实根偶重、非实根成对分解写为两个实平方之和。对 x 与 \(-x\) 取平均，分开偶部奇部，再换回 h 即可。只对第一组平方用积分下界，合并得所需结论。

## 保持整数条件的上界

只需改动[原区间构造](gamma_cm_dickmaninterval_zh.md)中 \(Z_r\) 及小余量。取任意小固定 \(\eta>0\)。可取固定多项式 g 在左端消失至少 k 阶，\(g(1)=1,\ g\ge0,\ 0\le-\mathcal Lg\le\eta\)。先取匹配左端 k 阶和右端函数值的多项式逼近 \(U_*\)，可使 \(|\mathcal Lg|\le c t^k\) 且 \(g\ge-ct^k\) 对任意小 c 成立。再加原来 \(t^k(2-t)^M\) 的充分小正倍数并在 1 归一化即可。

取 \(m=\lfloor(n-\deg g-r)/2\rfloor\)，以
\[
 -\lambda g(t)\int_t^1(1-x)^s p_m(1-x)^2dx
\]
替代原 \((\lambda/r)Z_r\)。首项仍为 \(-(\lambda/r)h^r\)。其像非负，其中含 \(-\mathcal Lg\) 部分的积分不超过 \(\lambda\eta C_m\int w\)。另一部分的积分为
\[
 \lambda C_m\mathbb E_\mu[t^2g(t)w(t)]
 =\lambda C_m(\mathbb E_\mu W_0+o(1)),
\]
因为 \((t^2g(t)-1)w(t)\) 有界且在 1 处趋零。其余 \(Z_j,\ j>r\) 仍用原来的 g 与 W 制作。将原来 \(n^{-2r}Y\) 改成 \(n^{-2r}Y/\log n\)，仍足以吸收舍入，因为原舍入误差有严格更小的幂次。其余全部修正共耗 \(o(n^{-2r})\) 的积分，最后按原法精确调节 A。用 \(\lambda C_m=T_n(1+O_{s,\eta}(1/n))\)，再选足够小的 \(\eta\)，得证。
[72 组有理矩阵核验](verify_gamma_cm_dickmanintervalsharp.py) 检查极小值和对数矩的精确公式。
