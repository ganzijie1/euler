# Jacobi 平移与最佳起点比例

取[Jacobi 调和公式](gamma_jacobi_log_zh.md)的
\[
 P_{N,m}(x)=\frac1{m!}\frac{d^m}{dx^m}x^N(x-1)^m,\qquad
 F(x)=x^l P_{N,m}(x),\quad 0\le l\le m\le N .
\]
有 \(F(1)=1,\ \sum [x^j]F H_j=H_N+H_m\)。因为平移一步增加的调和和为 \(\int_0^1 x^l P_{N,m}(x)\,dx\)，对 \(l<m\) 为零。

## 双参数速率

令 \(a=m/N,\ b=l/N\)，设 \(0<b<a\le1\)。由[Prévost 的积分表示](gamma_prevost_rate_zh.md)，
\[
 J(F)=\gamma-H_N-H_m+\sum_j [x^j]F\log(j+1)
\]
满足
\[
 (-1)^{m+l}J(F)=\int_0^1\int_0^\infty
 \frac{t^l x^N(1-x)^m}{(x+t)^{m+1}}\frac{dt\,dx}{\log^2t+\pi^2}.
\]
指数底数 \(t^b x(1-x)^a/(t+x)^a\) 的极大点依次满足
\(t=bx/(a-b),\ x=(1-a+b)/(1+b)\)。于是
\[
 |J(F)|\le\gamma\exp(-N\Phi(a,b)),\qquad
 \Phi=f(1+b)-f(b)-f(a-b)-f(1-a+b),\quad f(t)=t\log t.
\]
在内部固定紧区间内，同一指数乘 \(c/N\) 是下界。关于 \(b\) 的导数为 \(\log((1+b)(a-b)/(b(1-a+b)))\)，故每个 \(a\) 的最优值为
\[
 b_*=\tfrac12(a-1+\sqrt{1+a^2}),\quad
 F_*(a)=\operatorname{arsinh}(a)+a\operatorname{arsinh}(1/a).
\]
后一式可由代入或求导后取 \(a=1\) 定常数。
## 窗口优化

对固定 \(0<r<1\) 取 \(u=\lceil rN\rceil,\ u\le m\le N\)，\(D_N=\operatorname{lcm}(u+1,\dots,N)\)。令 \(k=\lfloor r/(1-r)\rfloor\)。由素数定理，
\[
 \kappa(r)=\lim\frac{\log D_N}{N}=(1-r)H_k+1/(k+1).
\]
这是区间 \((r/j,1/j]\) 的并集长度，前 \(k\) 段分离，后面合为一段。投影坐标为
\[
 S=\sum z,\quad T=D_N\sum z(H_m-H_u),\quad A=S(H_N+H_u)+T/D_N.
\]
若用窗口的统一速率 \(\lambda<F_*(r)\)，两条独立方向的长度指数须至少有一条不低于 \((\lambda-\kappa(r))/2\)，而两条都低于 \(\lambda-1\) 时足以在无穷多个尺度上推出无理性。故最大化两界差等价于最大化 \(F_*(r)+\kappa(r)\)。分段导数为
\[
 \operatorname{arsinh}(1/r)-H_k .
\]
在 \(r<2/3\) 时严格正，在 \(r>2/3\) 时严格负。最优点为 \(r=2/3\)，此时
\[
 F_*=1.4216539287\ldots,\qquad\kappa=5/6.
\]
取 \(\lambda=1.42\)，两个指数分界为 \(0.293333\ldots\) 与 \(0.42\)。

## 相邻尺度和三列

此处的投影格实际等于
\[
 \{(S,A):S\in\mathbb Z,\ A-2SH_u\in D_N^{-1}\mathbb Z\}.
\]
因为 \(D_N(H_N-H_u)\) 是整数。相邻转移和有理假设下的分母估计见[窗口证明](gamma_prevost_window_zh.md)，删去 \(T/D_N\) 前的因子 2 即适用。相同的分母估计还用到大素数处 \(p\ne2\)。于是第二极小值指数的下极限在无理时为 \(0.293333\ldots\)，在有理时为 \(0.42\)。
三列版本取前两列为 \(m=u\) 处左侧速率刚过 \(\lambda\) 的相邻平移，第三列为 \(m=u+1\) 时相同选择的首项。依[三列实现](gamma_prevost_three_zh.md)，投影 \(T\) 对应的第三系数是 \((u+1)T/D_N\)，主项变为 \(S\gamma-A\)，故同一分界适用。

## 各个素数的精确约束

[核验程序](verify_gamma_prevost_jacobi.py)在所有 \(u\le m\le N,\ 0<l<m,\ \Phi\ge1.42\) 上用[有理 Gram 矩阵](gamma_prevost_real_zh.md)逐个消去素数对数。这里的第二极小值下极限尚未算出，因为逐项约束比三列近似更强。若第二指数小于 0.4 的情况无穷多，则可证明无理性。

| \(N\) | 列数 | 第一指数 | 第二指数 |
|---|---:|---:|---:|
|32|160|0.402958|0.409652|
|48|351|0.332122|0.413014|
|64|620|0.344653|0.348814|
|80|962|0.356577|0.358635|
|96|1382|0.344213|0.345616|
|128|2440|0.324537|0.345305|
|160|3798|0.322495|0.324178|



