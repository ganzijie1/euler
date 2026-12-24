# 有限个分圆幂的同步一阶极限

设 \(D\) 固定，\(\lambda_{j,k}^{M_k}=1\)，\(b_{j,k}\in\mathbb Z\) 可任意变化。若
\[
 M_k\sum_{j=1}^D b_{j,k}(\lambda_{j,k}^m-1)\longrightarrow mc
 \qquad(1\le m\le D+1),
\]
则 \(c\in2\pi i\mathbb Z\)。这里没有要求层间相容或指定收敛速度。

## 证明

沿子列设各 \(\lambda_{j,k}\to\lambda_j\)。令
\[
 R_k(z)=M_k\sum_j b_{j,k}\left(\frac1{z-\lambda_{j,k}}-\frac1{z-1}\right).
\]
在无穷远展开时，从 \(z^{-1}\) 至 \(z^{-D-2}\) 的系数收敛到 \(c/(z-1)^2\) 的相应系数。乘以
\(B_k(z)=(z-1)^2\prod_j(z-\lambda_{j,k})\)，则
\(B_k(z)(R_k(z)-c/(z-1)^2)\) 为次数至多 \(D+1\) 的多项式，每个系数趋于零，因为 \(B_k\) 的系数有界。

取以 1 为圆心的充分小圆，半径小于 1，且其闭圆盘不含任何异于 1 的 \(\lambda_j\)。圆周上的 \(|B_k|\) 有一致正下界。因此 \(R_k\) 在圆周上一致收敛到 \(c/(z-1)^2\)。取 \(\log1=0\) 的分支，得到
\[
 \frac1{2\pi i}\oint R_k(z)\log z\,dz
 =M_k\sum_{\lambda_j=1} b_{j,k}\log\lambda_{j,k}
 \longrightarrow c .
\]
左侧属于离散群 \(2\pi i\mathbb Z\)，结论成立。

## 适用范围

这排除了用固定项数、整数权重的上述公式在各个幂次上同时实现实数 \(\gamma\ne0\)。若所有系数在同一条代数倍数的整数格中，则结论相应乘以该倍数。因此若有以这种方式得到 \(\gamma\) 的非零纯虚代数倍权重公式，就会推出 \(\gamma\) 超越。

## 项数增长的显式版本

省略层下标，令
\[
 \epsilon=\max_{1\le m\le D+1}\left|M\sum_j b_j(\lambda_j^m-1)-mc\right|.
\]
则
\[
 \operatorname{dist}(c,2\pi i\mathbb Z)\le 64\,(256)^D\epsilon .
\]
为说明常数，取圆半径 \(r\in[1/4,3/4]\)。对任意 \(a\) 此区间上 \(\log|r-a|\) 的平均至少为 \(-1-\log4\)，因为以 \(a\) 为中心时积分最小。故可同时使
\(\prod_j|r-|1-\lambda_j||\ge (4e)^{-D}\)。
在圆周上 \(|B|\ge(4e)^{-D}/16\)。多项式 \(B(R-c/(z-1)^2)\) 各系数至多为 \(2^{D+2}\epsilon\)，由 \(B\) 的系数绝对值和得到。圆上 \(|z|\le7/4\)，\(|\log z|\le\log4\)，故积分误差至多为
\(16(4e)^D 2^{D+2}(D+2)(7/4)^{D+1}(3/4)\log4\,\epsilon\)，对 \(D\ge1\) 不超过所列上界。

## 实部的较强界

若 \(b_j\) 都是实数，允许 \(\lambda_j\) 为任意单位模复数，则
\[
 \epsilon\ge |\operatorname{Re}c|/(2(D+2)).
\]
取 \(h=D+2\)，\(v(z)=(1,z,\ldots,z^{h-1})^\mathsf T\)。由定义，矩阵
\(M\sum_j b_j(v(\lambda_j)v(\lambda_j)^*-v(1)v(1)^*)\)
的第 \(r,s\) 项与
\(\operatorname{Re}c\,|r-s|+i\operatorname{Im}c\,(r-s)\)
相差至多 \(\epsilon\)，此处 \(0\le r,s<h\)。取同时垂直于 \(v(1)\) 和所有 \(v(\lambda_j)\) 的单位向量 \(w\)。前一矩阵和后一矩阵的虚部项在此方向的二次型为零。由 \(\sum w_j=0\) 得
\[
 -\sum_{r,s}\bar w_r w_s |r-s|
 =2\sum_{j=0}^{h-2}\left|\sum_{r=0}^j w_r\right|^2\ge1/2 .
\]
最后由相邻部分和作差的算子范数至多为 2 得出。误差矩阵的算子范数至多为 \(h\epsilon\)，故结论成立。

## 实权重时量级可以达到

令 \(h=D+1\)。在长度 \(2h\) 的循环群上，距离函数 \(f(m)=\min(m,2h-m)\) 的二阶中心差分为 \(2\delta_0-2\delta_h\)。由离散 Fourier 展开
\[
 f(m)=-\sum_{1\le j<2h,\ j\ {\rm odd}}
 \frac{e^{\pi i jm/h}-1}{2h\sin^2(\pi j/(2h))}.
\]
在 \(0\le m\le h\) 上它等于 \(m\)。有 \(h\) 个频率，去掉离 \(h\) 最近的奇数下标，该项的绝对值至多为 \(2/h\)。于是余下 \(D\) 项对实数 \(c\) 可达到误差 \(2|c|/(D+1)\)。如果只检验 \(D\) 个幂次，则直接取 \(h=D\) 就有精确表示。此处系数允许为任意实数。
