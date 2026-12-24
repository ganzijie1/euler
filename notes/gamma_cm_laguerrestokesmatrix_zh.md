# 三维矩阵中的局部作用与射线差

用[半整数级数](gamma_cm_laguerrehalfjump_zh.md)的记号。取 \(w=(16x)^{-1}\)，引入 \(\theta e_*=we_*\) 和 \(\theta\ell=1\)。三列为
\[
 A=A(x),\qquad E=e_* A(-x),\qquad C=B(x)+\ell A(x).
\]
将每列 y 写作 \((y,\theta y,Ly)^t\)。有 \(LA=LE=0,\ LC=1\)。验证第二列时，令 \((\theta+1/2)^2-w\theta\) 中的 \(\theta\) 换成 \(\theta+w\)，得到 \((\theta+1/2)^2+w\theta\)，因为 \(\theta w=-w\)。

## 特征 p

在每个奇素数 p 处，用 \(\theta\) 作用于 \(\mathbb F_p(x)[e_*^{\pm1},\ell]\)。三列的行列式恰为 \(w e_*\)。事实上第一、二列的 Wronskian 除去 \(e_*\) 后为
\[
 J=A(x)(\theta A(-x)+w A(-x))-(\theta A(x)) A(-x).
\]
由方程 \(\theta J=-J\)。因 A 的次数为 \((p-1)/2\) 且两项最高次相消，J 的指数范围是 \([-1,p-2]\)。只有 \(-1\) 次项可能非零，恰为 w。因此在每个非零点三列均独立。

算子 \(V=\theta^p-\theta\) 在底域为零。在 \(e_*\) 上，\(V e_*=(w^p+\theta^{p-1}w-w)e_*=w^p e_*\)，用特征 p 的幂次公式，亦可按[集合划分](gamma_cm_dickmanvertical_zh.md)证明。又 \(V\ell=-1\)。因此以 A、E、C 为基，
\[
 [V]=\begin{pmatrix}0&0&-1\\0&w^p&0\\0&0&0\end{pmatrix}.
\]
在这个三维表示上，\(N=V-w^{-p}V^2\) 只保留 \(C\mapsto-A\)。这里的平方是线性算子的复合。若需要在整个环上使用导子，可改用 \(V-w^{-p(p-1)}V^p\)。在 \(x=1\) 两个表达式都无需极点。

## 正实射线

令 \(e_*=\exp(-w),\ \ell=\log x\)。由[半整数积分](gamma_cm_laguerrehalfjump_zh.md)，在虚部积分内作 \(u=w+t\)，得 \(\Delta A=2i E\)。又 \(\Delta C=2i\gamma E\)，而 E 在该射线没有差。因此正实方向的上下变化矩阵是 \(1+2iS\)，其中
\[
 S=\begin{pmatrix}0&0&0\\1&0&\gamma\\0&0&0\end{pmatrix}.
\]
所以 \(\ker S=\langle E,C-\gamma A\rangle\)。N 的有理矩阵在特征零下仍将 \(C-\gamma A\) 送到 \(-A\)，在此核之外。

## 与目标的精确关系

若 \(\gamma\) 有理，则 \(\ker S\) 是有理平面。反过来，若核中存在 E 以外的有理方向，就能解出有理的 \(\gamma\)。因此只须证明核中所有有理向量经 N 作用仍在核中。这个保持性质在当前三维问题上与无理性等价，矩阵的计算本身没有给出该性质。

特别地，直接假设 N 与 S 交换会得出错误结果。交换子把 C 送到非零的 E 方向，在所有 \(\gamma\) 下都成立。
