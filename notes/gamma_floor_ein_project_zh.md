# 齐次投影在所有非零点的秩

本节使用 [Fischler–Rivoal 论文第 4 节，特别是命题 3](https://arxiv.org/pdf/2312.12043#page=16)。该命题在 1 处陈述。下面先将秩转移到任意非零点，再应用到[二次幂取值](gamma_floor_ein_dyadic_zh.md)。结果是对固定
\[
 0<\beta<1/2,\quad 0<c<\frac{1-2\beta}{4-4\beta}
\]
及充分大的 \(N\)，当 \(m=2^k\le N^\beta,\ k\ge1\) 时，\(y_m\) 和 \(\gamma\) 不能都在 \([N,N+cN/\log N]\) 中命中两次。

## 固定微分系统

令 \(f=(F(z),F(2z),e^{-z},e^{-2z})^t\)，\(\theta_z=z\,d/dz\)，则
\[
 \theta_z f=b+Cf,\qquad b=(1,1,0,0)^t,
\quad C_{13}=C_{24}=-1,\quad C_{33}=-z,\quad C_{44}=-2z
\]
其余矩阵元为零。原点正则奇异，无其他有限奇点。\(1,f_i\) 在 \(\mathbb C(z)\) 上线性独立。若某个有理系数组合将两个 \(F\) 表成指数函数与常数的有理系数组合，先除以一个非零 \(F\) 系数再求导。若另一系数不恒定便得到单个 \(F\) 的关系。单个或常系数组合都由[极点论证](gamma_floor_ein_zh.md)排除。

固定足够大的齐次次数 \(r\)。令 \(U_j\) 为四元 \(j\) 次齐次多项式空间，\(t=\dim U_r,\ w=\dim U_r+\dim U_{r-1}\)。取论文允许的充分小固定 \(\eta>0\)。由引理 2，有一行 \((A,B)\in U_r\oplus U_{r-1}\)，其分量是次数小于 \(D\) 的 \(z\) 多项式，阶乘基整数系数至多 \(e^{O_{r,\eta}(D)}\)，且
\[
 A+(\xi^tf)B=O(z^K),\qquad
 K=\lfloor(w-\eta)D/t\rfloor,\qquad w/t=2-3/(r+3).
\]
设 \(\mathcal L=\theta_z-\sum_j(\xi^t C)_j\partial_{\xi_j}\)。从第 0 行起，递推
\[
 A_{j+1}=\mathcal L A_j+(\xi^tb)B_j,\qquad B_{j+1}=\mathcal L B_j .
\]
这是论文的式 (4.5)。由于 \(\mathcal L(\xi^tf)=\xi^tb\)，每行的余项仍在 0 至少消失 \(K\) 阶。

## 从一点传到所有非零点

记展开后的行为 \(P_j\)，递推写成 \(P_{j+1}=\theta_zP_j+P_jM(z)\)，其中 \(M\) 为次数至多 1 的固定矩阵。由命题 3，在 1 处得到满秩，故前 \(w\) 行的行列式 \(H\) 非零。否则出现第一个有理函数线性相关的行后，微分递推会使后面各行都在此前的有理函数行空间中，所有满阶子式恒为零。

在这 \(w\) 行中对每行同时作变换
\[
 (A_j,B_j)\longmapsto (A_j+(\xi^tf)B_j,B_j).
\]
此变换行列式为 1，前 \(t\) 列均至少消失 \(K\) 阶。故
\[
 \operatorname{ord}_0 H\ge tK,\quad
 \deg H\le w(D-1)+w(w-1)/2.
\]
任意 \(z_0\ne0\) 处的消失阶至多 \(\eta D+O_r(1)\)。在该点附近取基本矩阵 \(\theta_z V=M V\)，则 \(\theta_z(P_jV)=P_{j+1}V\)。对 \(H\det V\) 求与消失阶相等次数的 \(\theta_z\) 导数，用行列式乘积法则，得 \(j\le\eta D+O_r(1)\) 的行在 \(z_0\) 处满秩。故代入任一非零 \(\xi\) 后，两列 \((A_j(z_0;\xi),B_j(z_0;\xi))\) 张成二维，因两个齐次空间上的取值均非零泛函。

## 移动点

置 \(D=\lfloor\lambda N/\log N\rfloor,\ W=D\log D\)，取 \(\xi=(k+1,-k,0,0)^t,\ z_0=m=2^k\)。设 \(J=\lceil\eta D\rceil+O_r(1)\) 覆盖上述各行。投影后的行乘 \((D+J)!\) 给出整数对 \((a_j,b_j)\)。阶乘基下每次递推至多将系数上界放大 \(O_r(D+J)\) 倍，因此
\[
 \log\max(1,|a_j|,|b_j|)\le (1+2\eta+o(1))W.
\]
这里取值只额外花费 \(e^m O_r((k+1)^r)=e^{o(W)}\)。在半径 \(D\) 上余项的界为 \(\exp((\eta+o(1))W)\)，再用消失阶给出
\[
 |a_j+b_jG_k(m)|\le
 \exp\left(\left(1+2\eta-(1-\beta)(w-\eta)/t+o(1)\right)W\right).
\]
若两个常数各有两次命中，得 \(|G_k(m)-u/v|\le4e^{-N}\)，其中 \(v\le\exp((2c+o(1))N)\)。取 \(j\) 使 \(va_j+ub_j\ne0\)，则
\[
 1\le v |a_j+b_jG_k(m)|+4v|b_j|e^{-N}.
\]
取 \(2c/(1-2\beta)<\lambda<1-2c\)，然后固定充分大的 \(r\) 和充分小的 \(\eta\)，右端趋零。这也说明用同一大空间构造出的两项辅助行可以在每个指定非零点保持独立。

若 \(\gamma\) 有理，本结论迫使所有上述 \(y_m\) 在窗口中至多命中一次。它没有排除 \(\gamma\) 自身在每个窗口中多次命中。
