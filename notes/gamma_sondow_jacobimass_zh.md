# 用 Jacobi 多项式扩大允许的质量

设 \(\varphi=(1+\sqrt5)/2\)。在[放大后舍入](gamma_sondow_uniformmass_zh.md)中，常数 \(c_0\) 可以提高到
\[
 2\log\varphi=0.96242365\ldots .
\]
即对任意固定的 \(\epsilon,\alpha>0,\ \epsilon+\alpha<2\log\varphi\)，取 \(h=\lfloor\epsilon N/\log N\rfloor\)，每个 \(1\le l\le e^{\alpha N}\) 都有严格正、对数为零、双次数至多 \(N\) 的整数分子，质量为 \(lB_h\)，积分至多 \(\exp(-(\epsilon+o(1))N\log\log N/\log N)\)。有理项还没有要求为整数。

## 把消去对数的三个下标放在短区间

给定小的固定 \(\eta>0\)，取两个正有理数
\[
 1<r_1=3^a/2^b<1+\eta,\qquad 1<r_2=2^c/3^d<1+\eta,
 \qquad ac-bd=1.
\]
可用 \(\log3/\log2\) 的相邻上下连分数逼近 \(b/a,c/d\)。取 \(m=2^i3^j\)，\(i\ge b,j\ge d\)，使 \(m/N\to1/\sqrt5\)。这是因为 \(\log 3/\log2\) 为无理数，允许 \(j\) 从 \(d\) 到 \(\lfloor\sqrt{\log N}\rfloor\) 时模一的最大空隙趋于零，随后选择 \(i\)。

令 \(w_1=di+cj,\ w_2=ai+bj\)，则 \(m=r_1^{w_1}r_2^{w_2}\)。于是
\[
 R(t)=(1+w_1+w_2)t^{m-1}-w_1t^{mr_1-1}-w_2t^{mr_2-1}
\]
的指数为非负整数，对数和为零，且 \(t^{m-1}\le R(t)\le O_\eta(\log N)t^{m-1}\)，\(R(1)=1\)。

## 组合不同的消失阶

取 \(k=N-\lceil(1+\eta)m\rceil,\ n=\lfloor(k-h)/2\rfloor\)。用移位 Jacobi 多项式
\[
 J(z)=\frac{P_n^{(m-1,0)}(2z-1)}{\binom{n+m-1}n},
 \qquad P(z)=z^h J(z)^2=\sum_{i=h}^k p_i z^i .
\]
有 \(P(1)=1\)。记 \(S(v)=\int_0^v z^{h-1}J(z)^2 dz\)，以及
\[
 Y(u,v)=\sum_i p_i F_i(u,v)
\]
其中 \(F_i\) 是[正端点分子](gamma_sondow_positivecorner_zh.md)。下面证明 \(|Y|\le C k^4 S(v)\)，常数可取为绝对整数。

确实，设 \(Q(z)=P(z)/z\)。由于 \(Q\ge0\)，在 \([0,v]\) 应用 Markov 不等式可得
\[
 \|Q\|_\infty\le 8 k^2 S(v)/v,\qquad
 \|Q'\|_\infty\le 2k^2\|Q\|_\infty/v.
\]
Gregory 系数满足 \(-c_j=\int_0^1 s^{j-1}d\mu(s)\) 对 \(j\ge1\)，其中 \(\mu\) 为总质量 \(1/2\) 的正测度。由 \(L(v)=\int_0^1(1-v)^x dx\)，对每个 \(0<x<1\) 把密度 \((\sin\pi x/\pi)s^{-x}(1-s)^x\) 关于 \(x\) 积分即可，由 Beta 积分核对矩。故
\[
 Y=P(v)+P(u)-uv\int_0^1\frac{Q(u)-Q(sv)}{u-sv}\,d\mu(s).
\]
对角线上商按导数解释。由上面两式可取 \(C=32\)。

所以 \(Y_*=Y+64 k^4 S(v)\) 严格正且至多 \(96 k^4 S(v)\)。因 \(\sum p_i=1\)，由纤维恒等式，\(Y_*\) 的质量为一，对数多项式为 \(t\)。用 \(R\) 作乘子即消掉所有对数。

## 加权积分

有 \(S(v)/v\le\int_0^v z^{h-2}J(z)^2 dz\)，其中 \(h\ge2\)。交换积分顺序，由 Jacobi 平方范数得到
\[
 \int_0^1 (1-v)^{m-1}\frac{S(v)}v dv
 \le \frac1m\int_0^1 (1-z)^{m-1}J(z)^2 dz
 =\frac{1}{m(2n+m)\binom{n+m-1}n^2}.
\]
这里范数也可直接用 Rodrigues 公式分部积分 \(n\) 次得到。设 \(x=1/\sqrt5\)。先令 \(N\to\infty\)，再令 \(\eta\to0\)，由 Stirling 公式
\[
 \frac{2}N\log\binom{n+m-1}n\longrightarrow
 (1+x)\log(1+x)-(1-x)\log(1-x)-2x\log(2x)=2\log\varphi.
\]
故可固定足够小的 \(\eta\)，使极限严格大于 \(\epsilon+\alpha\)。

## 整数化

用 \(\sum p_i=1\) 写 \(Y_*-F_h=\sum p_i(F_i-F_h)+64 k^4S(v)\)。由[双阶恒等式](gamma_sondow_optimalorder_zh.md)，右端仍是 \(T+\mathcal D Z\)，其中 \(T\) 从次数 \(h\) 开始，\(Z\) 从次数 \(h+1\) 开始，最高次数均不超过 \(k\)。先乘以 \(lB_h\)，再按原方法舍入并加 \(4k^3v^h\)，得到严格正的整数分子。乘 \(R\) 后次数仍在预算内。原实分子贡献至多 \(e^{-\Omega(N)}\)，舍入贡献至多
\[
 O_\eta(k^3\log N)\frac{(h-1)!}{m^h}.
\]
这给出所述结果。前篇的有理数 \(X\) 取自 \(B_h Y_*R\) 的调和项即可，整段倍数共用一个逼近。例外逼近仍未排除。

[有理运算验证](verify_gamma_sondow_jacobimass.py)在四组参数上检验了 Jacobi 平方范数、纤维导数恒等式及大素数留在分母中的判据。取 \(h=16,n=44,m=288\)，平移下标为 \(288,432,384\)，双次数上界 535。积分约 \(2.948795\cdot10^{-20}\)，有理项最简分母为 751 个二进制位，包含 \(535/2<p\le535\) 的全部素数。
