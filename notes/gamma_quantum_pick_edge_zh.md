# 四次尺度的正多项式检验

沿用[临界矩参数](gamma_quantum_pick_scale_zh.md)的 \(B_q,c=2\gamma,K=1/(c(2-c))\)。写 \(\mathcal L_q(t^j)=b_j(q)\)。若 \(q=c\)，则每个在 \([0,1]\) 上非负的多项式 \(P\) 都有 \(\mathcal L_q(P)\ge0\)。

令 \(\phi(z)=z(2-z)\)，\(h_n(q)=[z^n]B_q(\phi(z))\)。则
\[
 h_n(c)\sim 2\log n/n,\qquad
 \frac{h_n(c+s/n^4)}{h_n(c)}
 \longrightarrow \Phi(s)=\sum_{j\ge0}\frac{(-2Ks)^j}{(4j)!}
\]
对有界实数 \(s\) 一致。第一式来自 \(1-\phi=(1-z)^2\)，主奇性为 \(\log^2(1/(1-z))\)。在闭单位盘去掉 1 后 \(\phi\) 避开 \([1,\infty)\)，而在 1 附近的切开圆盘内可直接用贝塞尔逆的对数展开。第二式来自参数微分系统，新的乘子为
\[
 J_q(z)=\frac{2-z}{2(1-z)}V_q(\phi(z)).
\]
其系数为 \(j^2/(4q(2-q))+O(j+1)\)，因最高极点为 \(1/(2q(2-q)(1-z)^3)\)，另两极点 \(1\pm i\sqrt{1/(q-1)-1}\) 的模严格大于 1。每次参数积分前的算子将 \(n^{4j-1}\log n\) 送到主项
\[
 \frac K2\frac{(4j)!}{(4j+3)!}\ n^{4j+3}\log n ,
\]
由 \(\int_0^1(1-u)^2u^{4j}\,du\) 得出。范数界改为 \(O(n^4)\)，其余同前。特别地 \(s\ge0\) 时 \(\Phi(s)=\cosh x\cos x,\ x=(2Ks)^{1/4}/\sqrt2\)。

## 构造非负多项式

设 \(U_j\) 为第二类切比雪夫多项式。令 \(a_l\) 由下式定义
\[
 2\cos\theta\sin\theta\, U_{N-1}(\cos\theta)^4
 =\sum_{l=1}^{2N-1}a_l\sin(2l\theta).
\]
令 \(A_j\) 计数 \(0\le r,s<N,\ |r-s|\le j\le r+s\) 的有序整数对。由 \(U_iU_j=\sum_{d=0}^{\min(i,j)}U_{i+j-2d}\) 两次展开，得 \(a_l=A_l+A_{l-1}\)。故 \(a_l\ge0,\ a_l=O(Nl)\)，且
\[
 a_l=2N^2 A(l/N)+O(N),\quad
 A(t)=\begin{cases}2t-3t^2/2&0\le t\le1,\\(2-t)^2/2&1\le t\le2.\end{cases}
\]
这是用单位方形中相应区域的面积计数。

置
\[
 P_N(t)=\sum_{l=1}^{2N-1}a_l[z^{2l-1}]\frac{\phi(z)}{1-t\phi(z)} .
\]
这是次数至多 \(4N-4\) 的整系数多项式。令 \(r=\cos\theta=\sqrt t\)。则
\[
 r^3\sin\theta\, P_N(t)=\sum_l a_l r^{2l}\sin(2l\theta).
\]
右端在四分之一单位圆盘上作为独立极坐标 \(r,\theta\) 的函数调和。两条半径上为零，圆弧上由定义非负。因此它在内部为正，代回 \(r=\cos\theta\) 得 \(P_N(t)>0\) 对 \(0<t<1\) 成立。

## 上侧参数的负检验

取 \(s_N\to81/(8K)\)，\(q_N=c+s_N/N^4\)。由前面的极限有
\[
 \frac{\mathcal L_{q_N}(P_N)}{2N^2\log N}
 \longrightarrow \int_0^2\frac{A(t)}t\cosh(3t)\cos(3t)\,dt <0 .
\]
求和中 \(l\le\epsilon N\) 的部分由 \(a_l=O(Nl)\) 与 \(h_{2l-1}=O(\log(l+1)/l)\) 统一控制为 \(O(\epsilon)\)（除去归一化因子后）。其余部分用一致极限和 Riemann 和。

符号可以用有理数核验。常数项积分为 \(2\log2<2\)。将余下的 \((-324)^j t^{4j}/(4j)!\) 积分，第 1、2 项之和小于 \(-3\)，从第 2 项起绝对值递减至零，因为相邻项比至多 \(324\cdot16/(9\cdot10\cdot11\cdot12)<1\)。故总和小于 \(-1\)。

因此对所有充分接近临界值的 \(q>c\)，可取 \(N\) 为最接近 \((81/(8K(q-c)))^{1/4}\) 的整数，得到 \(\mathcal L_q(P_N)<0\)。这里给出的是从上方排除参数所需次数的上界。

## 下侧参数的负检验

当 \(q<c\) 从下方趋近 \(c\) 时，[正测度表示](gamma_quantum_pick_threshold_zh.md)给出 \(\mathcal L_q(P)=\int P\,d\mu_q\)，支撑在 \([0,1+\eta]\)。其中 \(1+\eta=1/\rho\)，由 \(U_q(\rho)=e^{-c}\) 得 \(\eta\sim\sqrt{2K(c-q)}\)。对固定 \(A>0\) 由[二次尺度公式](gamma_quantum_pick_scale_zh.md)得
\[
 \frac{\int t^{\lfloor A/\eta\rfloor}d\mu_q}{\eta\log(1/\eta)}
 \longrightarrow \frac{\cosh A}{2A}.
\]
因此有绝对常数 \(c_1,C_1>0\) 使
\[
 \mu_q([1+\eta/2,1+\eta])\ge c_1\eta\log(1/\eta),\qquad
 \mu_q([1-y,1+\eta])\le C_1 y\log(e/y)\quad(\eta\le y\le1).
\]
第一式取 \(A=12\)，在 \(t\le1+\eta/2\) 的部分用 \(A=1\) 的矩乘 \(e^{11/2+o(1)}\) 作上界，剩余部分用 \(t^{\lfloor12/\eta\rfloor}\le e^{12}\)。第二式在 \(y\le1/2\) 取 \(\lfloor1/y\rfloor\) 阶矩并用一致性，因为 \((c-q)/y^2\) 有界。其余范围用总质量。

令
\[
 Q_N(t)=(1-t)t^3 U_{N-1}(2t-1)^6.
\]
这是在 \([0,1]\) 上非负的整系数多项式。取 \(N=\lceil L/\sqrt\eta\rceil\)，\(L\ge1\) 固定。对 \(0\le t\le1\)，由三角函数公式知
\[
 0\le Q_N(t)\le \min\{N^6(1-t),1/(64(1-t)^2)\}.
\]
在 \(1-t\le\eta\) 处用第一界，在 \(2^j\eta<1-t\le2^{j+1}\eta\) 处用第二界，结合上述质量上界，正贡献至多为 \(C_2(1+L^6)\eta^{-1}\log(1/\eta)\)。在 \([1+\eta/2,1+\eta]\) 上用 \(U_{N-1}(\cosh x)=\sinh(Nx)/\sinh x\)，此时 \(x\ge\sqrt\eta,\ \sinh x\le4\sqrt\eta\)，故负贡献的绝对值至少为 \(c_2\sinh^6(L)\eta^{-1}\log(1/\eta)\)。取 \(L\) 充分大即得 \(\mathcal L_q(Q_N)<0\)。

两侧合在一起，对充分接近 \(c\) 但与之不等的参数，至多 \(O(|q-c|^{-1/4})\) 次的非负整系数测试多项式（指函数在区间非负，系数允许为负整数）已可使矩泛函取负值。该估计没有覆盖 \(q=c\) 本身。
