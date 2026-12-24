# 把小乘数范围缩到固定集合

取[步长放大](gamma_mellin_window_recur_zh.md)的 \(\beta\) 和[同号窗口](gamma_mellin_window_zh.md)。记
\[
 R_N=\max_{j\in I_N}|S_j-\gamma|,\qquad
 B_N=\min_{1\le m\le\exp(N^\beta)}
 \max_{j\in I_N}\|mS_j\|/R_N.
\]
则沿这些窗口有
\[
 \lim B_N=\begin{cases}
 b&\gamma=a/b,\ (a,b)=1,\ b>0,\\
 +\infty&\gamma\notin\mathbb Q .
 \end{cases}
\]
证明。若 \(B_N\le C\)，则 \(R_N\asymp E_N\)，由递推估计最近整数在整个窗口上是同一个。两端误差的比趋零，故 \(m\le (2+o(1))C\)。对这个有限集合中的每个 \(m\)，只要 \(m\gamma\notin\mathbb Z\)，左端距离就不趋零。若 \(\gamma=a/b\)，剩余候选均为 \(b\) 的倍数，其中最小值确由 \(b\) 达到。\(R_N\) 也可替换为完全有理的窗口振幅 \(\max S_j-\min S_j\)，因为同号性和末端误差的量级使两者之比趋 1。

## 放宽组合的整性

取 \(\eta=\exp(-N^\beta/2)\)。格
\[
 \{(c,(c\cdot S-z)/\eta):c\in\mathbb Z^k,\ z\in\mathbb Z\}
\]
的对偶由 \((v-mS,m\eta)\) 组成。若没有 \(1\le m\le\exp(N^\beta)\) 满足 \(\max\|mS_j\|\le k^3E_N\)，则对偶最短向量长至少为 \(k^3 E_N\)。由[覆盖半径转移](https://arxiv.org/pdf/1907.09020)对所有 \(k\) 个水平坐标取 \((k+1)/(k^3 E_N)\)，竖直坐标取零，可得正整数向量 \(c\) 及整数 \(z\) 满足
\[
 \sum c_j\ll1/(kE_N),\qquad
 |c\cdot S-z|\ll\eta/(k^2 E_N).
\]
右边远小于窗口内最小的 \(|S_j-\gamma|\)，故 \(0<|(\sum c_j)\gamma-z|\ll1/k\)。这只需近似整性，绕过了更大乘数。假如 \(\gamma=a/b\)，每个充分大窗口都有固定的小乘数 \(m=b\)，所以仍须排除这个情形。
## 有限对照

[整数程序](check_gamma_mellin_window.py)使用三组原函数，依次为
\[
 \frac37(1-e^{-t^2}),\qquad \int_0^t e^{-x^2}\,dx,\qquad V(t)\quad(a=0,b=-1).
\]
其极限依次为 \(3/7,\sqrt\pi/2,\gamma\)。用上升阶乘的整数系数计算有理部分和，取 \(1\le m\le60\)，窗口 \([N,1.04N]\)。最小乘数如下，右列各数为最小距离除以窗口振幅的近似值。

|初始下标|函数次序|最小乘数|归一化距离|
|---:|---:|---:|---:|
|596|1|7|26.18|
|2000|1|7|20.33|
|596|2|44|\(8.32\cdot10^7\)|
|2000|2|44|\(6.83\cdot10^{12}\)|
|596|3|7|7.73|
|2000|3|26|\(1.35\cdot10^{10}\)|

在这些较小下标处，第三组部分和甚至尚未达到窗口内同号的渐近阶段。第一组能识别分母，但振幅归一化值还未趋近 7。实验只检查有限搜索和系数计算。


