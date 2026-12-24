# 把全部矩同余放入一个紧交换群

采用[原始正矩](gamma_gregory_moment_zh.md) \(a_j=g_j/j=\int t^{j-1}d\nu(t)\)，\(\int(1-t)^{-1}d\nu=\gamma\)。此处使用原始矩，以便控制共同分母的逐步增长。令
\[
 E=L^1(\nu;\mathbb R),\quad I(P)=\int P\,d\nu,\quad
 H=\overline{\{P\in\mathbb Z[t]\mid I(P)\in\mathbb Z\}}^{E},\qquad K=E/H .
\]
则 K 是紧连通交换群。它带有映满圆群的连续同态 \(I\bmod1\)。

## 紧性

整数多项式在 E 中稠密。先逼近为实多项式，在基 \(t^k(1-t)^{n-k}\) 下展开并就近取整，误差被 \(1/2\) 控制且在开区间逐点趋零。这里 \(\nu\) 无端点原子。

取首一整数多项式 \(B_j=t^{\lfloor j/2\rfloor}(t-1)^{\lceil j/2\rceil}\)，其范数至多 \(2^{1-j}\)。前 n 项 \(I(B_0),\ldots,I(B_{n-1})\) 模 1 生成阶为 \(J_n\) 的循环群，\(J_n\) 是前 n 个矩的共同分母，\(J_0=1\)。令 \(d_n=J_n/J_{n-1}\)。由[逐项整除](gamma_gregory_globalrigid_zh.md)，\(d_n\mid n\prod_{p-1\mid n}p\)，所以 \(\log d_n=o(n)\)。从最高次往下降低系数，任意整数多项式模 H 有代表
\[
 \sum_{j\ge0} b_j B_j,\qquad 0\le b_j<d_{j+1},\quad b_j\in\mathbb Z.
\]
所有这样的级数一致收敛，构成紧集，故像覆盖 K。连通性由 E 连通得到。

## 全部连续特征标

它们恰是
\[
 U\longmapsto \exp(2\pi i\int fU\,d\nu),\qquad f\in L^\infty(\nu;\mathbb R),
\]
其中存在 \(r\in\widehat{\mathbb Z}\) 使
\[
 \int t^{j-1}f(t)d\nu(t)\equiv r\,a_j\pmod 1\quad(j\ge1).
\]
右侧用 r 模分母的剩余类相乘。事实上 E 的连续特征标在每条直线上由实频率给出，频率的唯一性和加法给出线性，零点连续性给出有界性。再用 \(L^1\) 对偶。其在 H 上平凡，等价于在整数多项式上经 \(I\bmod1\) 分解。后者的像为 \(\mathbb Q/\mathbb Z\)，因为每个素数的分母指数无界。该群的自同态由相容剩余类描述。对应 r 唯一，且 r 也唯一决定 f，因为差的高阶矩趋零又是整数，故最终全为零，乘以 t 的充分高次幂后用矩唯一性。

由 [Pontryagin 对偶定理](https://encyclopediaofmath.org/wiki/Pontryagin_duality)，\(H=\{U\mid I(U)\in\mathbb Z\}\) 等价于上述所有 f 都是整数常数。该条件下到 H 的距离恰为 \(\|I(U)\|_{\mathbb R/\mathbb Z}\)，由减去适当常数可见。特别地 \(U=q/(1-t)\) 给出 \(\|q\gamma\|\)。此处尚未证明该条件，也未排除它成立时某个距离为零。

## 有界范围内的分类

若 \(\|f\|_\infty\le 2^{36}\)，则上述同余要求 f 是整数常数。下面给出含[精确整数计算](verify_gamma_gregory_compact.py)的论证。

置 \(y_j=\int t^{\lfloor j/2\rfloor}(1-t)^{\lceil j/2\rceil}d\nu\)，令 \(x_j\) 表示再乘 f 后的积分。对 \(40\le j<90\) 取公共分母 D。计算核实 \(D=J_{90}\)。于是 \((D2^jx_j)_j\) 属于格
\[
 \mathbb Z(D2^jy_j)_j+\bigoplus_j D2^j\mathbb Z e_j .
\]
程序以行 Hermite 标准形取基，再作格基约化。约化结果的首向量恰为正负 \((D2^jy_j)_j\)，其余各行按顺序对前面所有行正交化后，长度平方均至少 \(2^{75}\cdot 50 D^2/4\)。此处用 Gram 矩阵的相邻顺序主子式之比精确检查，格基行列式也与 \(D^{49}2^{\sum j}\) 一致。

由于 \(t^{\lfloor j/2\rfloor}(1-t)^{\lceil j/2\rceil}\le 2^{1-j}\)，且 \(\nu\) 质量为 \(1/2\)，向量长度平方至多 \(50D^2 2^{72}\)。展开中最后一个非零坐标对应的正交分量给出长度下界，故 \(x_j=k y_j\) 在整个检验段成立，其中 k 为整数且 \(|k|\le 2^{36}\)。

因 \(D=J_{90}\)，有 \(r\equiv k\bmod J_{90}\)。归纳令 \(j\ge90\)，若 \(r\equiv k\bmod J_j\)，则 \(d_{j+1}(x_j-ky_j)\) 为整数，且模长至多 \(d_{j+1}2^{37-j}<1\)。最后的不等式由 \(i\prod_{p-1\mid i}p<2^{i-38}\) 对 \(i=j+1\ge91\) 得出。至 1024 直接检查，更大时用 \((i+1)^{1+2\sqrt i}\) 即可。故 \(x_j=ky_j\)，再用首项系数为正负 1 得 \(r\equiv k\bmod J_{j+1}\)。于是 \(r=k\)，由唯一性得 \(f=k\) 几乎处处。

## 反向构造与统一误差

任给 \(u\in\mathbb Q\)，存在 \(P\in\mathbb Z[t]\) 满足
\[
 I(P)=u,\qquad \|P\|_1\le |u|+2^{-34}.
\]
当 u 的分母整除 \(J_n,\ n\ge90\) 时，可取次数小于 n。

从最高项递降，用 \(j=n-1,\ldots,90\) 的正基函数 \(\phi_j=|B_j|\) 依次把分母从 \(J_{j+1}\) 降至 \(J_j\)，所用系数模长不超过 \(d_{j+1}/2\)。这部分多项式 T 满足
\[
 \|T\|_1\le\sum_{j\ge90}d_{j+1}2^{-j-1}\le 2^{-43}.
\]
这里用脚本核对的加强界 \(d_i<2^{i-45-\lfloor(i-91)/2\rfloor}\)，超过 1024 时由前述初等上界及其对数增长率推出。

令 \(v=u-I(T)\)。将上节格基除以 D 得行向量 \(b_1,\ldots,b_{50}\)，调整首行符号使 \(b_1=(2^jy_j)\)。要求 \(c=(2^{-j}c_j)_{40\le j<90}\) 满足
\[
 b_1\cdot c=v,\qquad b_i\cdot c\in D^{-1}\mathbb Z\quad(i>1).
\]
此处需精确选择后面各行的剩余类。把 \(b_i\) 写为 \(k_i b_1+\sum_j n_{ij}2^j e_j\)，其中 \(k_i,n_{ij}\) 为整数。要求 \(b_i\cdot c\in k_i v+\mathbb Z\)。这便保证各个 \(c_j\) 都是整数，因为原格上按 \(b_1\mapsto v\bmod1,\ 2^j e_j\mapsto0\bmod1\) 定义的同态良定，唯一相容性条件为 \(Dv\in\mathbb Z\)。

从 \(c^{(1)}=v b_1/\|b_1\|_2^2\) 出发，按行沿正交化方向移动到最近允许的剩余类，保留此前等式。第 i 步移动长度不超过 \(1/(2\|b_i^\perp\|_2)\)。由正交性，最终位移至多 \(\sqrt{49/(50\cdot 2^{75})}\)。初始实多项式的各系数同号，积分范数恰为 \(|v|\)。最终多项式的积分范数至多
\[
 |v|+\sqrt{50}\|c-c^{(1)}\|_2\le |v|+7\cdot 2^{-37.5}.
\]
加回 T 即得。

由整数多项式稠密性，对任意 \(U\in E\)，
\[
 \|I(U)\|_{\mathbb R/\mathbb Z}\le \operatorname{dist}(U,H)
 \le \|I(U)\|_{\mathbb R/\mathbb Z}+2^{-34}.
\]
确实先任意精度逼近 U，再减去上面构造的多项式使积分变成整数。这个误差是固定的，不能直接用于无理性判定。
