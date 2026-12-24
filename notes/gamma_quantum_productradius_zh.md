# 全部半参数乘积的精确半径

取 \(p\ge5,\ h=(p-1)/2,\ \rho^h=p\)。用[上一节](gamma_quantum_digitbarrier_zh.md)的记号。对全 1 权重的乘积
\[
 V(z)=\prod_{a=1}^h U_a(z)/z
\]
（乘积的每个因子都除以 z），有 \(V(\rho x)\) 及其倒数的系数均整。因而二者的收敛半径在原变量 z 中都恰为 \(p^{-1/h}\)。

## 用单位根代换参数

取 \(\omega_a\in\mathbb Z_p^\times\) 为 \(-a^2\bmod p\) 的 Teichmüller 代表。设
\[
 A_a(x)=F_a(\rho x),\quad C_a(x)=I(\rho\omega_a x),\quad
 K_a=(1-p^2\rho x)^{-1}A_a^{-2}.
\]
要证明对 \(n>0\) 有
\[
 v_p([x^n](K_a-C_a^{-2}))\ge 1+v_p(n)+s_p(n)/h. \tag{1}
\]

首先第 n 项的 \(A_a/C_a\) 系数比（即分别取系数再相除）是
\[
 \omega_a^{-n}\prod_{i=0}^{n-1}(pi+a)(pi+p-a).
\]
这个数模 \(p^{1+v_p(n)}\) 为 1。事实上记每个因子除以 \(\omega_a\) 后为 f(i)，则 \(f\equiv1\bmod p\)，\(\log f(i)\) 对 i 的 j 次项赋值至少 \(j-v_p(j)\)，常数项赋值至少为 1。平均 \(n^{-1}\sum_{i<n}i^j\) 的赋值至少 \(-\lfloor\log_p(j+1)\rfloor\)，因为幂可写成整数系数的二项式多项式之和且 \(\binom n{l+1}/n=\binom{n-1}l/(l+1)\)。对 \(j\ge1\) 有 \(j-v_p(j)-\lfloor\log_p(j+1)\rfloor\ge1\)，故得结论。

对逆平方展开取有序分拆 \(n=\sum n_i\)。若 \(k=v_p(n),\ l=\min v_p(n_i)\)，则
\[
 \sum_i s_p(n_i)/h\ge s_p(n)/h+2(k-l).
\]
这是因为至少有 \(k-l\) 次进位。在比较两个乘积时额外得到 \(1+l\)，故足够。因子 \((1-p^2\rho x)^{-1}\) 的正次项本身满足 (1) 的界，同一进位估计仍适用。

令 \(L_a=\log(U_a(\rho x)/(\rho x))+g(\rho\omega_a x)\)，其中 \(g=2S/I\)。由 (1) 知其正次系数赋值至少 \(1+s_p(n)/h\)，故 \(\exp(\pm L_a)\) 的系数均整。

## 仅剩对称部分

置 \(B_n=[x^n](1-I(\rho x)^{-2})\)。有
\[
 v_p(B_{pn}-B_n)\ge 1+v_p(n)+s_p(n)/h. \tag{2}
\]
对 I 本身，对应系数之比是 \((\prod_{1\le j\le pn,\ p\nmid j}j)^{-2}\)，按完整单位剩余系求积可得模 \(p^{1+v_p(n)}\) 为 1。对逆平方中所有部分都为 p 倍数的分拆，用前面的进位估计。其余分拆从最低位起至少有 \(1+v_p(n)\) 次进位，也满足 (2)。

设 \(T=-\sum_a g(\rho\omega_a x)\)。由 \(\sum_a\omega_a^n\) 在 \(h\nmid n\) 时为零可知 \(T\in x\mathbb Q_p[[x]]\)，且
\[
 [x^n]DT=-B_n\sum_a\omega_a^n\in p\mathbb Z_p.
\]
这里用到 \(h\mid n\) 时 \(s_p(n)\) 是 h 的正倍数。由 (2) 及 \(\omega_a^p=\omega_a\)，得 \(T(x^p)-pT(x)\in px\mathbb Z_p[[x]]\)。因此 \(\exp(\pm T)\) 均整。具体地，若 \(Y=\exp(\pm T)\)，则 \(Y(x^p)/Y(x)^p\equiv1\bmod p\)。按次数归纳，已知低次系数在 \(\mathbb Z_p\)，则低次截断的 p 次幂模 p 正是代入 \(x^p\) 的截断，故第 n 次未知系数乘 p 后属于 \(p\mathbb Z_p\)。这里确保了低次系数属于未分歧的 \(\mathbb Z_p\)。

最后 \(V(\rho x)=\exp(T)\prod_a\exp(L_a)\)，得所求下界。上界由对数导数的[闭圆盘障碍](gamma_quantum_digitbarrier_zh.md)给出。
## 哪些整数权重达到这个半径

设整数 \(m_a\) 不全为零。半径达到 \(p^{-1/h}\) 当且仅当它们全部相等。充分性由上面的结论以及对数导数的上界给出。

假设半径达到此值。记 \(Y(x)=V(\rho x)\)，这里 V 按给定权重取乘积。因 \(D\log Y\) 在开单位圆盘解析，Y 在此圆盘无零点，否则对数导数会在非零零点出现极点。故 Y 的系数整，否则取略小于 1 的半径使某一项压过常数项，预备定理会给出零点。

取 \(\mathcal O=\mathbb Z_p[\rho]\)，按次数递推分解 \(Y=\prod_{j\ge1}(1-u_j x^j)^{-1}\)，其中 \(u_j\in\mathcal O\)。对固定的 \(p\nmid n\)，有
\[
 [x^{np^k}]D\log Y
 =\sum_{d\mid n}\sum_{l=0}^k dp^l u_{dp^l}^{(n/d)p^{k-l}}.
\]
当 k 趋于无穷，右边有极限且属于 \(\mathbb Z_p\)。因为剩余域是 \(\mathbb F_p\)，对每个固定 d 和 l，p 幂迭代趋于零或 Teichmüller 代表，且 \(l\ge L\) 的项赋值至少 L。

另一方面由 (1) 和 (2)，同一极限为
\[
 -\left(\sum_a m_a\omega_a^n\right)\lim_{k\to\infty} B_{np^k}.
\]
取 \(n=1+p+\cdots+p^{d-1}\)，\(1\le d<h\)。由数位计算，\(B_n\) 的赋值为 \(d/h\)，因为无进位系数为 \(-(-2)^d\)。(2) 保证极限保有这个赋值。非零的 \(\sum_a m_a\omega_a^n\) 只能增加整数赋值，故它只能为零。

注意 \(\omega_a^{p}=\omega_a\)，所以这正是 \(\sum_a m_a\omega_a^d=0\)，\(1\le d<h\)。各 \(\omega_a\) 组成 h 次单位根的一个陪集，故 Fourier 反演给出权重全相等。
