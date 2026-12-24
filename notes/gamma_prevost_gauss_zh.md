# 非负证书的有限阶高斯下界

沿用[逐点非负条件](gamma_prevost_degree_zh.md)。设 \(n=\deg P\)，\(m=\lceil(n+1)/2\rceil\)，\(x_m\) 为移位 Legendre 多项式 \(L_m(x)=P_m(2x-1)\) 的最大零点，\(L_m(1)=1\)。则有
\[
 g\ge s\,\frac{1-x_m}{1+x_m}(2H_m-\gamma).
\]
这是给定整数 \(s,b\) 后对可行次数的限制。

## 推导

取 \(m\) 点 Gauss–Legendre 求积，节点为 \(x_i\)，权重为 \(\omega_i>0\)，积分区间为 \([0,1]\)。有
\[
 \sum_i\frac{\omega_i}{1-x_i}
 =\int_0^1\frac{1-L_m(x)}{1-x}\,dx=2H_m.
\]
首个等号来自次数 \(m-1\) 的插值多项式。第二个等号可由三项递推得到。若记积分为 \(I_m\)，用 \(\int L_m=0\) 对 \(m\ge1\) 成立可得
\((m+1)(I_{m+1}-I_m)=m(I_m-I_{m-1})\)，初值 \(I_0=0,I_1=2\)。

由于 \(P\) 与 \((s-P)/(1-x)\) 都在求积精确范围内，
\[
 2sH_m-b=\sum_i\frac{\omega_iP(x_i)}{1-x_i}
 \le\frac1{1-x_m}\int_0^1P(x)\,dx\le\frac{2g}{1-x_m}.
\]
代入 \(b=s\gamma-g\) 即得结论。

## 渐近常数

设 \(j_0\) 是 \(J_0\) 的首个正零点，则 \(4m^2(1-x_m)\to j_0^2\)。可直接用
\[
 L_m(1-z^2/(4m^2))
 =\sum_{k=0}^m\frac{(-1)^k(m+k)!}{(m-k)!(k!)^2}
 \left(\frac{z}{2m}\right)^{2k}
\]
逐项取极限。级数在紧集上一致收敛到 \(J_0(z)\)，因第 \(k\) 项模至多 \(|z|^{2k}/(k!)^2\)。首零点两侧变号，且其前的任意闭子区间上极限为正。故当 \(s/g\to\infty\)，
\[
 \liminf\frac{n^2g}{s\log(s/g)}\ge \frac{j_0^2}{2}.
\]
这里先得到 \(n^2g\ge(j_0^2-o(1))s\log n\)，再用 \(\log n\ge(1/2-o(1))\log(s/g)\)。尚未证明可用整数多项式能达到这个常数。
## 只保留总对数条件的实系数最优常数

对实多项式要求 \(P\ge0,\ P(1)=s>0,\ A(P)=b,\ \sum_n [x^{n-1}]P\log n=0\)。当 \(s/g\to\infty,\ g=s\gamma-b>0\)，这个问题的最小次数满足
\[
 n_{\rm real}^2\sim\frac{j_0^2}{2}\frac{s}{g}\log\frac{s}{g}.
\]
这里总对数为零只是一条实方程。对有理系数，素因子分解会把它加强为一组方程。

记 \(Q_m\) 为最大求积节点的 Lagrange 基多项式，按 \(\int Q_m^2=1\) 重新归一化。取
\[
 U_m=\left(\frac1{m^2}\sum_{i=0}^{m-1}(2i+1)L_i(x)\right)^2,
 \qquad V_m=(1-x)Q_m^2 .
\]
则 \(0\le U_m\le1,\ U_m(1)=1,\ \int U_m=1/m^2\)，由正交性及 \(|L_i|\le1\) 可见。又 \(A(U_m)=2\log m+O(1)\)，下界来自上述求积公式和 \(1-x_m\asymp m^{-2}\)，上界可分开 \(1-x\le m^{-2}\) 用 Markov 不等式。对 \(V_m\) 有 \(A(V_m)=-1\)，且
\[
 \int V_m=1-x_m,\qquad J(V_m)\sim (1-x_m)/2 .
\]

为说明最后一式，写 \(Q_m=c_m L_m(x)/(x-x_m)\)。Legendre 求积权重公式给
\(\omega_m=1/[x_m(1-x_m)L_m'(x_m)^2]\)，故 \(c_m^2=x_m(1-x_m)\)。因此
\[
 \int(1-x)^2Q_m^2=(1-x_m)^2+c_m^2/(2m+1)=o(1-x_m),
\]
其中交叉项由正交性消去。于是 \(V_m/\int V_m\) 的质量集中在 1，应用 \(k(1)=1/2\) 得证。
令
\[
 t_m=\frac{A(U_m)+J(U_m)-\gamma}{1-J(V_m)},\qquad P=s(U_m+t_mV_m).
\]
因 \(t_m=2\log m+O(1)>0\) 对大 \(m\) 成立，这是非负实多项式。由 \(A(P)+J(P)-s\gamma=0\) 得总对数恰为零。此时
\[
 g_m=J(P)\sim s(1-x_m)\log m\sim\frac{sj_0^2\log m}{4m^2}.
\]
取 \(m\) 使 \(2m\) 刚超过 \((1+\epsilon)\sqrt{(j_0^2/2)(s/g)\log(s/g)}\)，则 \(g_m<g\)。它与常数多项式 \(s\) 作凸组合可实现精确的 \(g\)，故令 \(\epsilon\downarrow0\) 即得上界。



