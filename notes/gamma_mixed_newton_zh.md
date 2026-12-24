# 贝塞尔与指数积分的混合矩及零点插值

沿用[双尺度计算](gamma_two_scale_zh.md)中的 \(A,B\)，下列推导待复核。将第二因子换成
\(\operatorname{Ein}(x)=\int_0^x(1-e^{-t})dt/t\)。在正轴上
\[
 W(x)=2B(x)-A(x)(\operatorname{Ein}(x)+\gamma)
 =2K_0(2\sqrt x)-A(x)E_1(x).
\]
这里用到 \(\operatorname{Ein}(x)=\log x+\gamma+E_1(x)\)。于是 \(W(0)=-\gamma\)，且
\(W(x)\sim\sqrt\pi\,x^{-1/4}e^{-2\sqrt x}\)，因为 \(E_1(x)\le e^{-x}/x\)。
消去对数后仍有指数衰减，但函数值没有自动成为有理数。

## 矩的延拓

令 \((s)_j=s(s+1)\cdots(s+j-1)\)。在 \(\Re s>0\) 上
\[
 \frac1{\Gamma(s)}\int_0^\infty x^{s-1}W(x)\,dx
 =\Gamma(s)-Q(s),\quad
 Q(s)=\sum_{j\ge0}\frac{(s)_j}{(s+j)j!^2}.
\]
第一项来自 \(2K_0(2\sqrt x)=\int_0^\infty e^{-t-x/t}dt/t\)。
第二项逐项积分，利用 \(E_1(x)=\int_1^\infty e^{-tx}dt/t\)，绝对收敛由实部对应的正积分控制。

用恒等式
\[
 \frac{(s)_j}{s+j}=\frac{(-1)^j j!}{s+j}
 +\sum_{\ell=0}^{j-1}(-1)^{j-1-\ell}(j-1-\ell)!(s)_\ell
\]
可得
\[
 \Gamma(s)-Q(s)=\Gamma(s,1)-R(s),\quad
 R(s)=\sum_{\ell\ge0}r_\ell(s)_\ell,\quad
 r_\ell=\sum_{i\ge0}\frac{(-1)^i i!}{(i+\ell+1)!^2}.
\]
上不完全 Gamma 函数在这里由 \(1\) 到无穷的积分定义。部分分式项来自 \(0\) 到 \(1\) 积分展开指数函数。内和相邻绝对值之比至多 \(1/4\)，而紧集上 \(|(s)_\ell|\ll\ell!(1+\ell)^C\)，保证局部一致绝对收敛。右端为整函数。在 \(s=0\) 正好得到 \(E_1(1)-r_0=-\gamma\)。

## 正整数点给出的系数

设 \(P_n(t)=t^n e^{-t}(d/dt)^n(t^ne^t)\)，
\(U_n=\sum_{j=0}^{2n}(-1)^j P_n^{(j)}(1)\in\mathbb Z\)。
由二项展开或逐项求导，
\[
 n! Q(n+1)=\int_0^1 e^tP_n(t)\,dt=eU_n-(n!)^2.
\]
确实，积分下端的贡献等于 \((n!)^2\)，可把积分下限改为负无穷、上限取零，分部积分 \(n\) 次后得到
\((-1)^n n!\int_{-\infty}^0t^ne^t dt=(n!)^2\)。
因此
\[
 \int_0^\infty x^n W(x)\,dx=2(n!)^2-eU_n,\qquad
 R(n+1)=\frac{eU_n}{n!}-2n!+e^{-1}n!\sum_{j=0}^n\frac1{j!}.
\]
所有正整数点都消去了显式的 \(\gamma\)。

## 牛顿系数恰为平方

记 \(\Delta f(s)=f(s+1)-f(s)\)，\(D_n=n!\sum_{j=0}^n(-1)^j/j!\) 为错排数。则
\[
 \Delta^n R(1)=\frac{1}{e\,n!}\left(\int_0^1 x^n e^x\,dx\right)^2
 =\frac e{n!}(D_n-n!/e)^2.
\]
为证明它，把 \(r_\ell\) 的每项表示为两个 Beta 积分的乘积，可得
\[
 r_\ell=\frac{1}{\ell!^2}\int_{[0,1]^2}
 (xy)^\ell e^{-(1-x)(1-y)}\,dx\,dy.
\]
因 \(\Delta^n(s)_\ell|_{s=1}=\ell!\binom{\ell}{n}\)，求和时出现 \(e^{xy}\)，故被积函数中混合项恰好消去。最后分部积分给出
\(\int_0^1 x^n e^x dx=(-1)^n(eD_n-n!)\)。

在零点，直接展开 \(e^{-xy}\)，得到
\[
 \gamma=\frac{1}{e}\sum_{n=0}^\infty
 \frac{(-1)^n}{n!}\left(\int_0^1 x^ne^x dx\right)^2-E_1(1).
\]
事实上二重积分为 \(\int_{[0,1]^2}e^{-(1-x)(1-y)}dx\,dy=\operatorname{Ein}(1)\)。
截在 \(n=N\) 后，余项符号为 \((-1)^{N+1}\)，绝对值小于
\(e/((N+1)!(N+2)^2)\)。这也给出一个只用整系数的量
\[
 0<(-1)^{N+1}\left[
 N!(\gamma+E_1(1))-
 \sum_{n=0}^N (-1)^n\frac{N!}{n!}
 (eD_n^2-2D_n n!+(n!)^2/e)\right]
 <\frac{e}{(N+1)(N+2)^2}.
\]
若 \(\gamma\) 有理，括号内仍含 \(E_1(1),e,e^{-1}\)。只知非零不能排除它趋于零。

## 与原有错排数公式的关系

由 \(\Delta^n\Gamma(s,1)|_{s=1}=\int_1^\infty e^{-t}(t-1)^ndt=n!/e\)，
\[
 n!\Delta^n(\Gamma-Q)(1)=2n!D_n-eD_n^2.
\]
这正是[原有两块积分](gamma_derangement_zh.md)里的 \(U^{(n)}(1^-)\)。有限差分的两部分可分别核对，
\[
 \sum_{j=0}^n(-1)^{n-j}\binom nj j!=D_n,\qquad
 \sum_{j=0}^n(-1)^{n-j}\binom nj\frac{U_j}{j!}=\frac{D_n^2}{n!}.
\]
后一式由前式与上面的有限差分等式直接相减得到。[整数和有理数核验](check_gamma_mixed_newton.py)从多项式的端点导数独立生成 \(U_j\)，两式均核对至 128 阶。

因标准 Laguerre 多项式 \(L_n(x)=\sum_j\binom nj(-x)^j/j!\)，有
\[
 \int_0^\infty W(x)L_n(x)\,dx
 =(-1)^n\left(2D_n-\frac{eD_n^2}{n!}\right).
\]
这说明同一个消去条件在多项式换基下依旧存在。特别地，原来的错排数矩与这些混合矩不能作为两套相互独立的算术条件。
