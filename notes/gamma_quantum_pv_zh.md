# 不同剩余类的微分 Galois 群

固定 \(p\ge5,\ h=(p-1)/2,\ \rho^h=p\)。取任意有限个剩余类互异的单位 \(u_i\in\mathbb C_p\)，令 \(J_i=I(\rho u_i x)\)。以[临界半径笔记](gamma_quantum_riccati_zh.md)中的 K 为基域。下面证明各方程
\[
 D^2 f=\rho u_i x f
\]
的联合 Picard–Vessiot 群是 \(\prod_i\mathrm{SL}_2\)。

## 对数解的独立平移

写 \(M=K(J_i,DJ_i:i)\)，\(T_i=\log x-g(\rho u_i x)\)。在形式域 \(\mathbb C_p((x))(\log x)\) 中，\(\log x\) 是不定元且 \(D\log x=1\)。这个域的常数域是 \(\mathbb C_p\)。将有理函数在 \(\log x\) 的无穷远展开，最高次项的系数必须为常数。若最高次数不为零，下一项就要有非零常数的 D 原函数，这在 Laurent 级数域不可能。减去常数首项后也一样。

有 \(DT_i=J_i^{-2}\in M\)。若 T 在 M 上代数相关，必有不全为零的常数 \(r_i\) 使 \(\sum r_i T_i\in M\)。具体地，选最小相关子集，将最后一项向其余项生成的域取归一化迹，所得与它的差为常数，故最后一项是其余项的有理函数。对任一其余变量作偏导与 D 交换，故所有偏导都是常数，所求结论成立。

事实上不存在这种线性组合。首先必须 \(\sum r_i=0\)，故只需考虑 g 的组合。M 的元素都是两个有界系数级数之商。这样的商若在开单位圆盘解析，则系数有界，因为半径趋于 1 时分母的 Gauss 范数有正下界。

记 \(B_n=[x^n](1-I(\rho x)^{-2})\)。由[系数同余](gamma_quantum_productradius_zh.md)，对任意 d 取 \(n=1+p+\cdots+p^{d-1}\)，则 \(\lim_k B_{np^k}\) 存在，赋值为 \(d/h\)。数位计算在 \(d>h\) 时仍有效，因为只使用全部非零数位为 1，约化中的乘积为 \((-2)^d\)。
在此选取正整数 f 使所有 \(\bar u_i\) 都属于 \(\mathbb F_{p^f}\)。取 \(n=1+p^f+\cdots+p^{f(d-1)}\) 代替上面的 n，仍有 d 个数位为 1，故结论相同。若 \(\sum r_i g(\rho u_i x)\) 有界，则其 D 导数在 \(np^k\) 次的系数趋零。沿 \(f\mid k\) 取极限，得
\[
 \sum_i r_i\omega_i^d=0
\]
其中 \(\omega_i\) 为各剩余类的 Teichmüller 代表。取 d 从 1 到参数总数，由 Vandermonde 行列式可知所有 \(r_i=0\)。

## 由平移得到整群

由此 T 在 M 上代数独立。各基本矩阵可写为
\[
 \begin{pmatrix}J_i&J_iT_i\\DJ_i&DJ_i T_i+1/J_i\end{pmatrix}.
\]
故联合解域为 \(M(T_i:i)\)，常数域不扩大，是 Picard–Vessiot 扩张。独立平移各 \(T_i\) 保持微分，给出各个因子的上三角幺幂子群。由行列式为 1，群包含在各 \(\mathrm{SL}_2\) 的直积中。

用 [Picard–Vessiot 基本定理](https://impan.pl/shop/en/publication/transaction/download/product/85808#page=1)的固定域结论。对每个 i，群中存在元素将第 i 个第一列直线移开，否则 \(DJ_i/J_i\) 被固定，和[对数导数超越性](gamma_quantum_riccati_zh.md)矛盾。用这个元素共轭只在 i 处作用的幺幂子群，就在同一因子中得到固定另一条直线的幺幂子群。取这两条线为基，两个子群给出所有初等矩阵，生成整个 \(\mathrm{SL}_2\)。各 i 独立成立，得证。

特别地，在每个因子中可把 \(J_i,DJ_i\) 同时乘任意非零常数，并固定其他因子的解。这个作用在 K 上定义。

