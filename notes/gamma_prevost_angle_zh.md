# 有理中心相对于宽度的误差

用[二元型](gamma_prevost_normal_zh.md)与[极限公式](gamma_prevost_limit_zh.md)的记号，有
\[
 c_N-c_*=O(1/N),\qquad |\beta_N-\gamma|\ll N^{-3/4}h_N.
\]

## 对偶投影

在第 \(N\) 层，赋予线性泛函平方范数 \(\sum_m(d_m/u_m)E(B_{N,m})^2\)，暂略去 \(N\) 下标。令 \(V\) 为常数输出 \(S\) 及所有素数对数泛函张成的空间，\(\Pi\) 为正交投影到 \(V\)。记 \(J_m=J(B_{N,m})\)。则
\[
 1/c_N=\|J\|_*^2-\|\Pi J\|_*^2,\qquad
 \frac{|\beta_N-\gamma|}{h_N}\le\sqrt{c_N}\|\Pi J\|_*.
\]
第一式由固定 \(S=0,L=0\) 时 \(J=-A\) 得到。第二式在最小范数实现 \((1,\beta_N)\) 上评价 \(J\)。该向量与 \(S=0,L=0\) 的解空间正交，长度为 \(\sqrt{c_N}h_N\)。

## 低阶部分

对任意 \(E\in V,\ \|E\|_*=1\)，有 \(E(x^{n-1})=a+f(n)\)，其中 \(f\) 完全加性。由 \(u_md_m\le U(D)\) 与 \(d_m\gg\binom Nm\)，有
\[
 W_{m,0}|E(B_{N,m})|\ll N+1 .
\]
应用[倍乘插值](gamma_prevost_weight_zh.md)中 \(b=0\) 的估计，在所有 \(N/4\le n\le N\) 上有 \(|a+f(n)|\ll e^{-\eta N}\)。对 \(n=N+1\) 同样成立。这是因为插值后的 \(R(t)\) 在整个 \([0,4]\) 上一致小，且 \(C_m(N+1)=0\) 对 \(m>0\) 成立，无须用到 \(N+1\) 的分解。
对 \(m\le\delta N\) 用 \(\sum_j |[x^j]B_{N,m}|\le 2^m\binom{N+m}m\)，以及 \(\sqrt{d_m/u_m}\le N^{O(1)}\binom Nm\)。后者由下文的乘积公式或 Beta 积分直接得到。固定充分小的 \(\delta>0\) 后，低阶部分的加权对偶范数为 \(O(e^{-\eta N/2})\)，因为两项二项系数与 \(2^m\) 的乘积至多 \(\exp(O(\delta\log(1/\delta))N)\)。

## 高阶尾项

记 \(r=N-m\)。由 \(u_m=t_m\,\mathrm B(r+1/2,m+1)\) 及 \(d_m\asymp (N+1)\binom Nm/(m+1)\)，得到
\[
 u_md_m\asymp \frac{t_m}{m+1}\sqrt{\frac{N+1}{r+1}}.
\]
由 \(g\) 的导数界，\(J_m/u_m\le 1/(\pi^2m t_m)\ll m^{-1/2}\) 对 \(m\ge1\) 成立。所以
\[
 \sum_{m>\delta N} (d_m/u_m)J_m^2\ll_\delta N^{-3/2}.
\]
与低阶界合用 Cauchy 不等式，得到 \(|\langle J,E\rangle_*|\ll N^{-3/4}\)，证明角度估计。

## 垂直方向

对 \(m\le\delta N\)，还有一致估计
\[
 u_md_m=t_m D_m(1+O((m+1)/N)),\quad
 J_m/u_m=(g_m/t_m)(1+O((m+1)/N)).
\]
第一式中将 \(d_m\) 除以 \(|C_m(1)|\)，各项相对于极限的变化因子为
\(\binom{N+1-n}m/\binom Nm=1+O((m+1)/N)\)，其中 \(n=1,2,4\)。\(u_m|C_m(1)|\) 与 \(t_m/(m+1)\) 的比为
\[
 \frac{(N+1)\Gamma(N+1)\Gamma(r+1/2)}
 {\Gamma(r+1)\Gamma(N+3/2)}
 =1+O((m+1)/N).
\]
第二式里令 \(a_m(x)=x^m(-1)^mg^{(m)}(x)/m!\)。Stieltjes 积分作代换 \(t=xy\) 得
\[
 a_m(x)=\int_0^\infty\frac{(1+y)^{-m-1}}{\pi^2+\log^2(xy)}dy.
\]
权重对于 \(\log x\) 的对数导数绝对值不超过 \(1/\pi\)，故 \(x^{1/\pi}\le a_m(x)/g_m\le x^{-1/\pi}\)。在参数 \(r+1/2,m+1\) 的 Beta 分布下取 \(x^{1/2}a_m(x)/g_m\) 的期望，所得数夹在 \(x\) 的期望与 1 之间，即得第二式。

最后 \(D_m g_m^2/t_m\ll(m+1)^{-5/2}\)，一阶矩有限。因此两式求和给出 \(\|J\|_*^2=1/c_*+O(1/N)\)，再用投影项平方为 \(O(N^{-3/2})\) 即得垂直方向的界。


