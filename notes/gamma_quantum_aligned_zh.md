# 余数对齐后仍不能混合不同的参数

固定 \(p\ge5,\ h=(p-1)/2,\ \rho^h=p\)，记
\[
 \ell(V)=D\log W(V)=(D\log V)I(V)^{-2}.
\]
令 \(b=\rho u,\ |u|_p=1\)，各 \(V_i=bx Q_i(x)\)，其中 \(Q_i\) 在半径大于一的某个圆盘收敛，且单位圆盘范数 \(\|Q_i-1\|<1\)。则所有互异的 \(\ell(V_i)\) 在常数域上线性无关。

## 平移矩阵的收敛性

用 K 表示[临界半径的分式域](gamma_quantum_riccati_zh.md)。记 \(J=I(bx)\)，取第二解
\(J\log x-2S(bx)\)。由 Wronskian，
\[
 \mathcal F(x)=
 \begin{pmatrix}J&-2S(bx)\\ DJ&J-2DS(bx)\end{pmatrix}
\]
行列式为 1。对形式参数 t 作缩放的转移矩阵为
\[
 \mathcal F(x(1+t))
 \begin{pmatrix}1&\log(1+t)\\0&1\end{pmatrix}
 \mathcal F(x)^{-1}.
\]
第 n 个 t 系数为 x 的次数至多 \(n+1\) 的多项式矩阵。事实上对任一解 f，泰勒展开第 n 项为
\(\binom Dn f\)，而 \(D^2 f=bx f\) 将它和 \(\binom Dn Df\) 化为 f 和 Df 的多项式组合。

这些多项式在单位圆盘上的范数至多为 n 的多项式量级。由上面的矩阵公式，求其 \(x^j,\ j\le n+1\) 系数只涉及同一截断内的 J、S、导数、整数二项式及 \(\log(1+t)\) 的前 n 项。调和数的 p 进绝对值至多为下标，其余分母增长也至多为下标。因而代入 \(t=Q_i-1\) 后可在略大于一的半径 R 上收敛，只须 \(R\|Q_i-1\|_R<1\)。该代入也可逐项按 x 验证，因为每个固定 x 次数的 t 级数在开单位圆盘收敛。

写代入后的第一行为 \((A_i,B_i)\)。于是
\[
 I(V_i)=A_i J+B_i DJ,\quad
 \log Q_i-g(V_i)+g(bx)=
 \frac{B_i}{J(A_i J+B_i DJ)}.
\]
后一式由第二解除以第一解再相减得到。若两行成比例，则右端相同，施加 D 得 \(\ell(V_i)=\ell(V_j)\)。

## 线性关系

设 \(\sum_i r_i\ell(V_i)=0\)，已合并相同项。乘 \(J^2\) 后得到
\[
 \sum_i\frac{r_i D\log V_i}{(A_i+B_i y)^2}=0,\qquad y=DJ/J.
\]
因 y 在 K 上超越，这是有理函数恒等式。各 \(B_i\ne0\) 的项具有独立的二阶极点，故系数逐个为零。常数项至多一个，也只能为零，得证。
## 不同剩余类之间的独立性

若各项的 b 可以不同，但赋值都为 \(1/h\)，按 \(b/\rho\) 的剩余类分组，每组取一个代表，其他同剩余类的比值吸收到 Q 中。[联合微分 Galois 群](gamma_quantum_pv_zh.md)允许将某一组的 \(J,DJ\) 同时乘任意非零常数 s，固定 K 及其他组。该组所有 \(\ell(V_i)\) 因而乘以 \(s^{-2}\)。从变换前后两式相减，知每一组分别给出零关系，前面已经排除。相同论证说明这些项与常数函数 1 一起线性无关。

## 逐项缩放的超几何坐标

取任意有限组互不相同的 \((a_i,s_i)\)，其中 \(1\le a_i\le h\)，\(s_i\) 为任意 p 进单位，可取值于 \(\mathbb C_p\)。令
\[
 U=z\prod_i\left(\frac{U_{a_i}(s_i z)}{s_i z}\right)^{m_i},
 \qquad m_i\in\mathbb Z_p,\quad\sum_i m_i=1.
\]
若 \(G=Z(cU)/c\) 的半径严格大于 \(p^{-1/h}\)，则只有一个非零权重。

首先，各项 \(K_i=D\log U_{a_i}(s_i\rho x)\) 均为上述 \(\ell(V_i)\)。事实上由[单参数比较](gamma_quantum_allp_zh.md)可取 \(V_i=c_{a_i}G_{a_i,*}(s_i\rho x)\)。其首项为 \(c_{a_i}s_i\rho x\)，除以首项后与 1 的范数距离小于 1。

这些 \(K_i\) 互异。由[射影方程](gamma_quantum_localgauss_zh.md)，\(\mathcal B(K_i)\) 的唯一有限极点在 \(x=1/(p^2s_i\rho)\)，故相等首先要求 \(s_i=s_j\)。再比较简单极点项可得 \(a_i(p-a_i)=a_j(p-a_j)\)，所以 \(a_i=a_j\)。

若 G 满足半径条件，按[混合权重](gamma_quantum_mixed_zh.md)的第一节，\(B=G(\rho x)/\rho\) 系数整且 \(v_p(c)\ge0\)。若严格为正，则 \(K=\sum_i m_iK_i\) 属于 K 所在的过收敛分式域（这里用 \(\mathcal K\) 表示该域以区别于函数 K），因为 \(I(c\rho B)\) 也过收敛。逐组缩放给出矛盾。若 c 为单位，则同一节的约化论证适用。第一层中只须把 \(ML(x)\) 换成 \(L(Mx)\)，其中 \(M=\sum_i\bar m_i\overline{-a_i^2s_i}\)，因为 \(\bar m_i\in\mathbb F_p\)。所以 \(\bar B=x\)，从而 K 本身也是 \(\ell(c\rho B)\)。线性无关性迫使它与某一项完全相同，并且只有该项权重为 1。
