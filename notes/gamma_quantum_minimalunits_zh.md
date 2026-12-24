# 任意最短分解中的单位

设 \(K/\mathbb Q_p\) 有限，含 \(\rho^h=p,\ h=(p-1)/2\)，\(p\ge5\)。设
\[
 1-J^{-2}=DB+\sum_{i=1}^h c_i D\log V_i
\]
为有界 Laurent 域上的最短分解。把 \(V_i\) 归一化为约化 \(v_i\in1+X k[[X]]\)，k 为 K 的剩余域。则 \(v_i\) 在 \(k(X)\) 上联合代数独立。事实上它们都在 \(\mathbb F_p[[X]]\) 中，且与[显式分解](gamma_quantum_dlogrank_zh.md)的约化 \(u_d=\bar U_d\) 相差一个可逆的 p 进幂次变换，允许取有限次 p 幂后再作变换。

## 从单位恢复一列系数

设 \(|k|=p^f\)，以 \(K_0\) 表示最大非分歧子域，\(\tau\) 为其提升剩余域 p 次幂的自同构。对 \(v\in1+X k[[X]]\) 取 \(V\in1+X\mathcal O_{K_0}[[X]]\) 提升，定义
\[
 \Psi(v)=\lim_{j\to\infty}\mathcal C^{fj}D\log V.
\]
这里先按每个系数取极限。[乘积分解公式](gamma_quantum_dlogrank_zh.md)证明极限存在。不同提升之间的对数差有界，故定义无关。若用原来的 Laurent 代表，常数项的单项式贡献只影响第零次，这里全程只读正次项。由同一公式得 \(\mathcal C\Psi(v)=\tau\Psi(v)\)，因为将提取下标再乘 p 会将每个极限中的 Teichmüller 因子提升到 p 次幂。

此映射为单射。模 p 有 \(\Psi(v)\equiv D\log v\)，因为对乘积公式模 p 只保留 \(\ell=0\) 的部分。若像为零，则 \(v=v_1^p\)，故 \(p\Psi(v_1)=0\)，不断重复得 \(v=1\)。它把 p 进幂次变成标量乘法，可用整系数提升 V 上的二项式幂 \(V^s,\ s\in\mathbb Z_p\) 直接验证。
## 比较两个分解

取 \(K_0\) 上的线性基，包含 \(\rho,\ldots,\rho^h\)，将两种分解沿 \(p^{fj}\) 抽取系数的极限相等式写成
\[
 \sum_i c_i\Psi(v_i)=\sum_{d=1}^h\rho^d\Psi(u_d).
\]
各 \(\Psi(u_d)\) 的系数在 \(\mathbb Q_p\) 中，支撑在模 h 等于 d 的下标上，且都非零，由[无进位下标](gamma_quantum_dlogrank_zh.md)可见。故逐个基向量比较后，\(\Psi(u_d)\) 在 \(\Psi(v_i)\) 的 \(K_0\) 线性包内。两组元素个数相等，故存在可逆矩阵 M 使 \(\Psi(v)=M\Psi(u)\)。对两侧分别作用 \(\mathcal C\) 和 \(\tau\)，得到 \(M=\tau M\)，即 \(M\in\mathrm{GL}_h(\mathbb Q_p)\)。

实际上 M 的条目已经属于 \(\mathbb Z_p\)。取 \(n_d=1+p+\cdots+p^{d-1}\)，第 \(n_d\) 项仅 \(\Psi(u_d)\) 贡献且系数是单位，左侧 \(\Psi(v)\) 系数整。故可以取 \(N=0,\ A=M\)，由单射性有
\[
 v_i^{p^N}=\prod_d u_d^{A_{id}}.
\]
右侧系数均在素域，故 \(v_i\) 的系数也都在素域。

由[高阶导数论证](gamma_quantum_hasse_zh.md)，右边各乘积的所有 Hasse 导数除以原函数仍在 \(\mathbb F_p(X)\) 上代数，因为在特征零提升后对数导数是原先各对数导数的 \(\mathbb Z_p\) 线性组合。若各乘积代数相关，按最短关系法必有非零整数行 n 使 \(\prod_d u_d^{(nA)_d}\) 代数。可是 \(nA\ne0\)，其 \(\Psi\) 值为 \(\sum (nA)_d\Psi(u_d)\)，由[旋转独立性](gamma_quantum_dlogsharp_zh.md)在 Gauss 完备化上超越，与代数约化的必要条件矛盾。故各乘积联合独立，原 \(v_i\) 也联合独立。
