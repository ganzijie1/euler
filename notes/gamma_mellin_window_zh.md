# 相邻部分和上的整系数关系

取[端点部分和](gamma_mellin_saddle_zh.md)中的 \(a=0,b=-1\)，使 \(S_n\to\gamma\)。固定 \(0<\delta<1/20\)。取 \(w_N\) 的小数部分在 \([1/5,3/10]\)，令 \(I_N=[N,(1+\delta)N]\cap\mathbb Z\)。这种 \(N\) 有无穷多个，因为 \(w_N\) 单调趋于无穷且步长趋零。整个窗口内 \(S_j-\gamma\) 同号，因为 \(0\le w_j-w_N\le\log(1+\delta)\)。置
\[
 E_N=\frac{6e^{\pi^2}}{\sqrt{\pi w_N}}\exp(-w_N^2-2w_N).
\]
从鞍点估计得
\[
 |S_j-\gamma|\asymp E_N (j/N)^{-2w_N}\quad(j\in I_N).
\]
这是因为 \(w_j-w_N=\log(j/N)+O(1/w_N)\)，常数可在整个窗口统一选取。

## 非负组合

令 \(M_N\) 为非负整数 \(c_j\) 满足 \(\sum c_j S_j\in\mathbb Z\) 且 \(\sum c_j>0\) 时的最小总和。若 \(\liminf M_N E_N=0\) 则 \(\gamma\) 无理，因为同号条件保证 \(\sum c_j(S_j-\gamma)\ne0\)。这个条件仍缺上界。

## 一般短关系

设 \(H=N^C\)。令 \(W_N\) 为系数绝对值不超过 \(H\) 的整数关系 \(\sum c_jS_j\in\mathbb Z\) 所张的有理空间。记 \(k=|I_N|\)。则
\[
 \dim W_N\ge k-\left((1+\delta)/C+o(1)\right)N .
\]
这是因为公共分母整除 \(\lfloor(1+\delta)N\rfloor!\)，将 \([0,\lfloor H\rfloor]^k\) 中整数点按小数部分分类，同一类的差为短关系。最大的类在某 \(\dim W_N\) 个坐标上可单射投影。取对数即得。

事实上，对所有足够大 \(N\)，每个这种短关系必有 \(\sum c_j=0,\ \sum c_j S_j=0\)，前提是 \(\gamma\) 没有无穷大的无理性指数且为无理数。因为非零和将给出分母至多 \(kH\) 且误差比该分母任意固定负幂都小的有理逼近。因此在这个多项式高度里寻找非负组合，实际上会要求远强于无理性的逼近。
## 一个对偶的充分条件

令 \(D\) 为窗口内部分和的最小公分母，记
\[
 \lambda_N=\min_{1\le m<D}\max_{j\in I_N}\|mS_j\|_{\mathbb R/\mathbb Z}.
\]
若 \(D=1\)，则 \(M_N=1\)，以下假定 \(D>1\)。有
\[
 M_N\ll k^2/\lambda_N .
\]
事实上格 \(\Lambda=\{c\in\mathbb Z^k:c\cdot S\in\mathbb Z\}\) 的对偶为 \(\mathbb Z^k+\mathbb Z S\)，最短非零欧氏长度至少 \(\lambda_N\)。由[欧氏格的覆盖半径转移不等式](https://arxiv.org/pdf/1907.09020)，\(\Lambda\) 的覆盖半径至多 \(k/(2\lambda_N)\)。取以所有坐标都为 \(k/\lambda_N\) 的点为中心的球，里面有坐标全正的格点，给出上界。

因此只需沿一个子序列证明 \(\lambda_N/(k^2 E_N)\to\infty\)。对任意固定 \(m\)，若 \(m\gamma\notin\mathbb Z\)，则最终不可能有 \(\max\|mS_j\|\le k^3 E_N\)。这一点在给定有限范围内可由[分母证书](gamma_10000_bound_zh.md)使用。下面排除一个随 \(N\) 增长的中间范围。

由误差公式，取窗口首尾两点，误差比趋零，故 \(\max S_j-\min S_j\gg E_N\)。相邻差满足
\[
 |S_{j+1}-S_j|\ll E_N w_N/N.
\]
在割线公式中，做差给被积式再乘 \(-e^{-y}/(1+e^{-y})\)，鞍点附近该因子为 \(O(w_N/N)\)，尾部使用加上 \(y\) 的凸相位估计。

若 \(m\le cN/(E_N w_N)\)，其中 \(c\) 为足够小的固定正数，且 \(\max\|mS_j\|\le k^3 E_N\)，那么最近整数在整个窗口必须同一个。故 \(m\ll k^3\)。这把中间范围排除，仍需控制较小以及非常大的 \(m\)。
