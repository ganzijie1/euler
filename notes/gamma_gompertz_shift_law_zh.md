# 线性移位时欧拉常数的全谱误差与两个端点

对整数 \(h=h_n\) 满足 \(h/n\to\alpha>0\)，取矩阵
\[
 A=(p_{h+i+j}),\quad B=(q_{h+i+j}),\qquad 0\le i,j<n .
\]
充分大时全部广义特征值都大于 \(\gamma\)。定义 \(z_j=-\log(\lambda_j-\gamma)/\sqrt n\)。有
\[
 \min z_j\to4(\sqrt{1+\alpha}-1),\qquad
 \max z_j\to4(\sqrt{1+\alpha}+1).
\]
经验分布收敛到下述随机变量的分布。取相互独立且均匀分布的 \(u\in[0,1],\ \theta\in[0,\pi]\)，令
\[
 Z_\alpha=4\sqrt{\alpha+2u+2\sqrt{u(u+\alpha)}\cos\theta}.
\]
故 \(\log(\det(A-\gamma B)/\det B)=-(\mathbb E Z_\alpha+o(1))n^{3/2}\)。

## 正权的谱值

在[Gompertz 误差分布](gamma_gompertz_spectrum_zh.md)的证明中，把正权改为 \(x^h e^{-x}h_y(x)\)。导数估计对 \(y\) 一致，分部积分给出
\[
 a_j=h+2j+1+O(\sqrt{n}),\quad
 b_j^2=\sum_{i<j}a_i+O(b_j\sqrt n)
       =j(h+j)+O(n^{3/2})\qquad(j\le n).
\]
这是因为求导 \(x^h\) 只在对角式中多出 \(h\)，非对角式中常数项乘两个正交多项式后积分为零。估计先推出 \(b_j=O(n)\)，再代回。归一化后的系数一致逼近 \(\alpha+2j/n,\sqrt{(j/n)(\alpha+j/n)}\)。

同篇的有限路径迹计算对固定幂次给出上述根号内变量的全部矩。矩阵的每一行用对角元加减两侧非对角元绝对值之和估计，全部归一化特征值位于
\[
 [(\sqrt{1+\alpha}-1)^2-o(1),(\sqrt{1+\alpha}+1)^2+o(1)].
\]
两个端点的任意邻域具有正极限质量。对 \(y=cn\) 使用同篇误差计数公式，得到 \(R_j\) 相对于 \(Q_j\) 的误差分布及端点。

## 恢复 \(\gamma\)

对任意次数小于 \(n\) 的 \(S\)，有
\[
 \mathcal T(t^h S^2)/\mathcal Q(t^h S^2)
 \ll n e^{5n}n^{-h}.
\]
这里用[线性长度判据](gamma_gompertz_linear_test_zh.md)中在 \([n,\infty)\) 展开的估计，并只在 \([0,1]\) 上控制 \(S\)。故紧区间修正远小于正权的最小特征值。乘 \(e^{-1}\) 也不改变极限，结论由极小极大原理得到。

特别地，末子式判据的 \(\alpha=4\)。可在该判据中将分母上界提高到 \(2^{\lfloor3\sqrt n\rfloor}\)，比较阈值改为 \(2^{-\lfloor(13/2)n^{3/2}\rfloor}\)。因为 \(4(\sqrt5-1)>(13/2)\log2>6\log2\)，原证明的有理与无理两种估计仍在阈值两侧。
