# 欧拉常数的有理矩阵与全谱单侧逼近

记[积分坐标](gamma_ein_integral_high_zh.md)中 \(q_j=Q_j,\ p_j=\sum_{l=0}^j\binom jl^2 l!(2H_{j-l}-H_l)\)。取 \(k=\lceil 8\sqrt n\rceil\)，令
\[
 A=(p_{i+j+2k})_{0\le i,j<n},\qquad B=(q_{i+j+2k})_{0\le i,j<n}.
\]
对充分大的 \(n\)，所有广义特征值均大于 \(\gamma\)，并且
\[
 \min_j(\lambda_j-\gamma)=\exp(-(8+o(1))\sqrt n),\qquad
 \log\frac{\det(A-\gamma B)}{\det B}
 =-\left(\frac{32}{3\pi}+o(1)\right)n^{3/2}.
\]
全部 \(-\log(\lambda_j-\gamma)/\sqrt n\) 也具有[半圆密度的正半段](gamma_gompertz_spectrum_zh.md)所述极限分布。

## 紧区间上的修正

由[两积分关系中的留数公式](gamma_ein_hp_gap_zh.md)，写 \(R_j=Q_jG-P_j\)，其中大写 \(P_j\) 为 Gompertz 分子。则
\[
 p_j-\gamma q_j=e^{-1}R_j-T_j,\qquad
 T_j=\int_0^1\int_0^1(xy)^j e^{-(1-x)(1-y)}\,dx\,dy .
\]
后一等式由展开指数后两次取 Beta 积分得到。以 \(\mathcal R,\mathcal Q,\mathcal T\) 分别表示这些矩对应的线性泛函。取 \(P(x)=x^k S(x),\ \deg S<n\)。则
\[
 \mathcal T(P^2)\le\max_{0\le x\le1}|S(x)|^2,\qquad
 \mathcal Q(P^2)\ge e^{-1}4^{2k}\int_4^\infty S(x)^2e^{-x}dx .
\]
用 \(L_j(x-4)\) 展开 \(S\)。对 \(0\le x\le1\) 用有限级数估计
\(|L_j(x-4)|\le \exp(4\sqrt j)\)。由 Cauchy 不等式，
\[
 \frac{\mathcal T(P^2)}{\mathcal Q(P^2)}
 \le e^5n\exp(8\sqrt n-2k\log4)
 \le \exp(-(14+o(1))\sqrt n).
\]

## 压缩后的谱

在次数小于 \(n+k\) 的空间，\(\mathcal R(P^2)/\mathcal Q(P^2)\) 的最小值为 \(\exp(-(8+o(1))\sqrt n)\)。故在上述 \(n\) 维子空间上，紧区间修正相对于首项一致指数小。按极小极大原理，每个有序特征值误差都等于相应的压缩谱值乘 \((1+o(1))/e\)。压缩的余维为 \(k=o(n)\)，交错性保留经验分布。由于极限分布在 8 的任意左邻域有正质量，最小误差的指数也保留。归一化的对数一致有界，取平均给出行列式公式。

这里 \(A\) 的分母可用 \(\operatorname{lcm}(1,\ldots,2n+2k)\) 统一清去。矩阵的有理性和正误差尚未提供排除有理根所需的高度控制。

[区间计算](verify_gamma_gompertz_shifted.py)在 \(n=8,16,32,64,128,256\) 上验证了全部顺序主子式为正。在 256 阶，加入紧区间修正使行列式相对减小约 \(1.52\times10^{-348}\)。此时 \(k=128\)，与极限所需的 \(k/n\to0\) 尚有明显距离。
