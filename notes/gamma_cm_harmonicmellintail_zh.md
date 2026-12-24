# 多项二项式尾和的抵消与 Mellin 积分

令 \(Q(x)=\sum_{i=1}^d c_i x^i(1-x)^{D-i}\)，其中 \(d<D/2,\ c_i\) 为整数且恰有 s 个非零。记 \(H=\max |c_i|\)。令 \(B\ge2\) 为整数，考虑 \(T(F_B Q)\)。对
\(BD/2<p\le BD\) 的素数 p，取 \(r\in[1,B-1]\) 满足 \(p\equiv r\bmod B\)。则
\[
 v_p(T(F_B Q))\ge0\quad\Longleftrightarrow\quad
 A(r/B)\equiv0\pmod p,
\quad
 A(z)=\sum_{i=1}^d c_i(z+1)_{i-1}\frac{(D-i-1)!}{(D-d-1)!}.
\]
括号表示上升阶乘。A 还满足
\[
 \int_0^1 x^{z-1}\frac{Q(x)}{1-x}\,dx
 =\frac{\Gamma(z+1)(D-d-1)!}{\Gamma(z+D)} A(z)\quad(z>0).
\]

第二式直接作 beta 积分。第一式令 \(j=\lceil p/B\rceil\)。将 [单项尾和](gamma_cm_harmonictop_zh.md) 中的
\((-1)^{j-i}\binom{D-i-1}{j-i-1}\) 除以 i 为 1 的值，得到
\[
 \frac{(2-j)_{i-1}(D-i-1)!}{(D-2)!}.
\]
因 \(j\equiv1-r/B\bmod p\) 且 \(p>D\)，合并即得断言。

## 可以精确抵消的剩余类数

A 在正实轴上至多有 \(s-1\) 个不同零点。事实上 \(Q(x)\) 除以 \((1-x)^D\) 后是变量 \(x/(1-x)\) 的 s 项多项式，在 \((0,1)\) 上至多变号 \(s-1\) 次。若变号次数为 l 而有 \(l+1\) 个正零点 \(z_i\)，可取非零实线性组合 \(\sum a_i x^{z_i-1}\) 在各变号点为零。该组合至多有 l 个正零点，按重数计，这由除以最小幂再求导、反复应用 Rolle 定理得到。故所有指定零点均为单零点，与 \(Q/(1-x)\) 相乘后不变号且不恒零，积分与正交性矛盾。

在 \(A(r/B)\ne0\) 的每一类里，因抵消而损失的素数对数和至多
\[
 \log(dH)+d\log(2BD).
\]
这是非零整数 \(B^{d-1}A(r/B)\) 的大小界。在精确为零的类里，按整数计数最多损失 \(D\log(BD)\) 每类。于是
\[
 \log\operatorname{den}(T(F_B Q))\ge
 \vartheta(BD)-\vartheta(BD/2)
 -B(\log(dH)+d\log(2BD))-(s-1)D\log(BD).
\]

## 用于同次插值

在[指数逼近](gamma_cm_harmoniccheb_zh.md)的构造中把插值区间从 \([0,L^2]\) 改为 \([u^2,L^2]\)，\(u=3\log L\)。用
\[
 y(z)=\frac{2z-L^2-u^2}{L^2-u^2}
\]
替换原来的仿射变量。取全部 \(n+1\) 个极值点，无需移动末端。对 \(z\in[0,u^2]\) 有 \(|C_j(y(z))|\le\exp(O(nu/L))\)，缩放因子 \(|C_n(y(-d_0))|\) 也满足同一界。末行减去的多项式在该段仍一致有界，由于分母处 Chebyshev 绝对值更大。故右端与解的大小上界改为 \(\exp(O(nu/L))\)。其余集中和误差估计不变，仍有 \(e^{-\lambda X}\) 的逼近精度，代价是范数的对数上界增加 \(O(\log L)\) 倍的因子。

按通常方式取整，不加同余修正。此时 \(d\le D/L^3,\ s\le n+1\)。由集中估计给出的积分下界及
\[
 -v(s_i)=D[-\rho_i\log\rho_i-(1-\rho_i)\log(1-\rho_i)],\qquad \rho_i=k_i/D
\]
（\(s_i\) 为第 i 列峰值位置），有 \(\log H=O(D\log L/L^3)=o(D)\)。Q 非零，若所有系数均被舍入成零，则末行所需的非零常数量级改变量无法实现，因为基础项的 T 趋于 \(\gamma\) 且一阶积分趋于零。

对 \(X\le b\le 2kX\) 取 \(B=2b^2\)，上面的两种损失合计为 \(o(BD)\)。在该素数区间内，\(Z_b(P)\) 仅有 \(T(F_{2b^2}Q)\) 产生分母。故对这种同次插值，任意符合取整误差界且系数高度如上的解必满足
\[
 \log\operatorname{den}(Z_b(P))\ge(1-o(1))b^2D .
\]

