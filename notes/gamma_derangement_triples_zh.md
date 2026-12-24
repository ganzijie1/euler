# 大参数区间内的例外三元组间距

对[加权逼近](gamma_derangement_bridge_zh.md)，记 \(b_k\) 为固定 \(n\) 时的最简分母。以下说明当 \(k\) 超线性增长时，能让分母很小的参数很稀疏。

## 素数与公共因子

有 \(L_n(A_{n,k}-H_k B_{n,k})\in\mathbb Z,\ L_n=\operatorname{lcm}(1,\ldots,n)\)。因为
\[
 \binom{k+j}j(H_{k+j}-H_k)
 =\sum_{l=1}^j\frac{(-1)^{l-1}}l\binom{k+j}{j-l},
\]
这是二项式生成函数求导。故 \(\operatorname{den}(H_k)\mid L_n b_k B_{n,k}\)。特别地 \(p>n,\ k/2<p\le k\) 时 \(p\mid b_kB_{n,k}\)。

## 三个参数的行列式

写 \(Q_k=\sum w_jz^j,\ X_k=(Q_k,(\theta-n)Q_k,(\theta-n)^2Q_k)^t|_{z=1}\)。由 \((k+1)Q_{k+1}=(\theta+k+1)Q_k\) 和[三阶方程](gamma_derangement_rank_zh.md)得
\[
 (k+1)X_{k+1}=M_k X_k,\qquad M_k=
 \begin{pmatrix}L&1&0\\0&L&1\\ n^2&2n&1\end{pmatrix},\quad L=n+k+1 .
\]
对 \(p>n\) 素数，\(X_k\) 模 \(p\) 不为零。否则 \(Q_k\) 在 1 处至少三重消失。三阶方程的最高导数系数在 1 处是单位，因此次数至多 \(n<p\) 的多项式必恒为零，违背常数项为 1。对 \(n<3\) 直接由次数得出。

设 \(n\le k_0<k_1<k_2\)，以 \(e=(1,0,0)\) 记
\(r_i=eM_{k_i-1}\cdots M_{k_0}\)，空积对应 \(r_0=e\)。则
\[
 0<J=\det(r_0,r_1,r_2)\le 6(4(n+k_2+1)^2)^{2(k_2-k_0)} .
\]
上界来自行和或列和。为证正性，从 \(k_1\) 开始取两行 \(e,eM_{k_2-1}\cdots M_{k_1}\)，其按列对 \(12,13,23\) 排列的二阶子式为 \(x>0,y\ge0,z=0\)。逐步右乘 \(M_{k_1-1},\ldots,M_{k_0}\) 后，子式变为
\[
 x'=L^2x+2nLy-Ln^2z,\quad y'=Lx+Ly-n^2z,\quad
 z'=x+y+(L-2n)z .
\]
因 \(L>2n\)，条件 \(x>0,\ y\ge nz,\ z\ge0\) 保持，且 \(z'>0\)，用到 \(y'-nz'=(L-n)(x+y-nz)\)。末步的 \(z'\) 即 \(J\)。

## 间距结论

每个 \(\max(n,k_2/2)<p\le k_0\) 的素数都整除 \(J b_{k_0}b_{k_1}b_{k_2}\)。确实，若不整除任一分母，三个 \(B\) 都被它整除，因此 \(r_i X_{k_0}=0\bmod p\)，由非零向量得 \(p\mid J\)。

例如 \(K\ge4n\)，在 \([K,5K/4]\) 中若三点均有 \(\log b_{k_i}\le K/16\)，则
\[
 k_2-k_0\gg K/\log K .
\]
由素数定理，区间 \((5K/8,K]\) 的素数对数和为 \((3/8+o(1))K\)，扣掉三个分母仍剩正比例，再用行列式上界。于是该区间只有 \(O(\log K)\) 个这样的参数。这个结论允许孤立例外。
