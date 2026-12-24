# 用指数平移控制标量逼近的例外

设 \(p_1=2,\ldots,p_r\) 为前 \(r\) 个素数，取足够大的绝对常数 \(A\)。记
\[
 L=\lceil Ar^2\log r\rceil,\quad J=\lceil r\log r\rceil,\quad
 H=r^{\lfloor r/2\rfloor},\quad N=8(r+1)H.
\]
令 \(L\le k_1<L+J,\ 1\le k_i\le r\ (i>1)\)，并置
\[
 m=\prod p_i^{k_i},\qquad D(m)=H_m-\sum_i k_i(H_m-H_{m/p_i}).
\]
当 \(r\to\infty\)，除比例趋于零的向量外，对所有正分母满足 \(\log v\le H\log m/4\) 的有理数均有
\[
 |\gamma-D(m)-u/v|\ge m^{-2N}.
\]
此时 \(\log H\asymp\sqrt{\log m\log\log m}\)。以下是推导草稿。

## 只需要两行

令 \(h(T)=\log T-\psi(T)-1/(2T)\)，帽号表示无穷远形式展开。对 \(q=1,p_1,\ldots,p_r\)，令
\[
 P_q(Q)=[Q\widehat h(T/q)]_{\ge0}.
\]
按[短解计数](gamma_orbit_harmonic_codim_zh.md)在次数至多 \(N\) 的多项式中同时消掉各乘积的前 \(H\) 个负次系数。清分母可用 \(((N+H+1)!)^2\)，由 Bernoulli 数分母公式及 \(p_r\le N\) 得矩阵对数高度 \(O(N\log N)\)。盒内取差再统一清分母，得到整行，包含各 \(P_q\) 在内的对数高度均为 \(O(N\log N)\)，其 \(Q\) 张成的空间余维至多 \(t=2(r+1)H\)。

对单一函数 \(f=\widehat h(T/2)-\widehat h(T)\)，有
\[
 \operatorname{ord}_{1/T}(U+Vf)\le d+2
\]
对任意次数至多 \(d\) 的非零多项式对成立。事实上 Binet 积分给出
\[
 h(T/2)-h(T)=\int_0^\infty\frac{d\mu(x)}{T^2+x},\qquad
 d\mu(x)=\left(\frac1{e^{\pi\sqrt x}-1}-\frac1{e^{2\pi\sqrt x}-1}\right)dx .
\]
写 \(V(T)=E(T^2)+TO(T^2)\)。若前 \(d+2\) 个负次系数全为零，则由偶次、奇次系数分别得到 \(E(-x),O(-x)\) 对从零次至各自次数的单项式均正交。用共轭多项式测试，严格正性给出 \(V=0\)，余下的非零 \(U\) 消失阶至多零。

因 \(N\ge 2t+2\)，低余维引理给出两行，使
\[
 \Delta(k,T)=Q_1P(k,Q_2)-Q_2P(k,Q_1)=b_0(T)+\sum_i k_i b_i(T),
\qquad P(k,Q)=P_1(Q)+\sum_i k_i(P_{p_i}(Q)-P_1(Q))
\]
满足 \(b_1\ne0\)。各 \(b_i\) 的次数至多 \(2N\)。

## 任意平移集合

在 \(b_1,\ldots,b_r\) 的常数线性张成空间内选次数互异的基 \(c_1,\ldots,c_a\)。把 \(b_0\) 对这些主项消元，余项 \(b_*\) 若非零则次数异于所有基的次数。对任意 \(a+1\) 个不同整数 \(j\in[0,J)\)，以下各行构成的行列式是非零多项式
\[
 \left(c_1(2^jX),\ldots,c_a(2^jX), b_*(2^jX)+j b_1(2^jX)\right).
\]
取每列最高可能次数的系数。若 \(\deg b_*>\deg b_1\)，得到不同实指数的指数函数在 \(j\) 上的取值矩阵，列各带非零常数。否则最后一列是 \(j2^{j\deg b_1}\) 的非零倍数，且 \(\deg b_1\) 一定是某个基的次数。两种矩阵均可逆。事实上 \(n\) 个按重数计的实指数函数（重数 \(l\) 时附 \(1,x,\ldots,x^{l-1}\) 因子）的非零实线性组合至多有 \(n-1\) 个不同实零点。除以其中一个指数函数再求导，用 Rolle 定理归纳即可。

固定其余指数，令 \(X=2^L\prod_{i>1}p_i^{k_i}\)。若 \(k_1=L+j\) 在所选各点均有 \(\Delta(k,m)=0\)，则末列为其余列的线性组合。每组平移至多对应 \(2N(a+1)\) 个这样的 \(X\)。故例外比例至多
\[
 \frac rJ+\frac{2N(r+1)}{r^{r-1}}\sum_{i=1}^{r+1}\binom Ji=o(1),
\]
因为和的对数为 \(O(r\log\log r)\)。

## 实值估计

由[精确等式](gamma_orbit_harmonic_smooth_zh.md)，记 \(B=1+\sum_i(p_i-1)k_i\)，则
\[
 F=\gamma-D(m)+B/(2m)=h(m)+\sum_i k_i(h(m/p_i)-h(m)).
\]
有限 Binet 展开到 \(N+H\) 阶给出
\[
 |Q_j(m)F-P(k,Q_j)(m)|\le m^{-H-1}\exp(CN\log N).
\]
这里 \(C\) 可独立于固定的 \(A\) 选取，因 \(\sum k_i\le N\) 对充分大的 \(r\) 成立。取 \(A\) 足够大使 \(CN\log N\le H\log m/4\)，并使 \(|Q_j(m)|\le m^{3N/2}\)。在非例外点，至少一个整数
\[
 2mvP(k,Q_j)(m)-(2mu+vB)Q_j(m)
\]
非零。乘 \(2mv\) 后的误差小于 \(1/2\)，所以 \(4mv|Q_j(m)|\,|\gamma-D(m)-u/v|\ge1\)，得到所述下界。

若 \(\gamma\) 有理，\(\gamma-D(m)\) 的对数分母至少为 \((1/2-o(1))m\)。本估计覆盖的对数分母仍为 \(m^{o(1)}\)，不能排除该假设。
