# 总阶截断的常数项

用[总阶截断](gamma_bernoulli_oddtriangle_zh.md)的记号，令 \(c=\pi/9,\ q=729\)。有
\[
 16^n\gamma-A'_n=
 \frac{2(q-1)Kc^2}{n}(16/q)^n
 \big(\log n+B+o(1)\big),
\]
\[
 B=\gamma+\frac{1}{(q-1)c\pi^2K}
 +\sum_{i\ge0}\left(\frac{q^i r_i K_i}{Kc}
 -\frac1{\max(1,i)}\mathbf1_{i>0}\right),\qquad
 K_i=\sum_{h\ge1}\frac{G_i(-1/(4h^2))}{2\pi^2h^2}.
\]

## 单侧极限

记 \(L_{ij}=R(F_i*F_j)/(r_i r_j)\)。固定 \(i\) 令 \(j\to\infty\)，可将积分中的 \(G_j\) 换成 \(G\)。用 \(t=x^2\) 与 \(w(t)=\sum_{h\ge1}e^{-2\pi h x}\) 得
\[
 l^{-2}\int_0^\infty w(t)G(t/l^2)dt
 =\sum_{h\ge1}\frac{2}{\pi^2(4h^2l^2-1)}.
\]
对 \(l\) 求权重和后即得 \(L_{i,\infty}=K_i\)。紧集上的乘积误差给 \(K_i=K+O(1/i)\)。

对 \(j\ge i\ge1\) 有 \(L_{ij}=K+O(1/i)\)。为明确一致性，在混合积分证明的项 \(0\le s<i\) 上取半径 \((s+1)^2/4\)。对 \(u=i,j\)，将 \(G_u\) 与 \(G\) 的公共分子提出。剩余分母倒数与无限乘积尾部各自偏离 1 至多 \(O((s+1)^2/u)\exp(O(s+1))\)，因为各自因子偏移绝对值之和为 \(O((s+1)^2/u)\)。由 Cauchy 界，系数差至多
\[
 \frac{(s+1)^2}{u}e^{O(s+1)}(4/(s+1)^2)^s .
\]
代入两系数乘积并乘积分矩后，仍是可求和级数乘 \(1/i\)。截断和积分尾项均为 \(o(1/i)\)。

## 卷积求和

令 \(b_i=q^i r_i\)，则 \(b_i=c/i+O(i^{-2})\)。对 \(i,j\ge1\) 从 \(b_ib_jL_{ij}\) 扣去 \(Kc^2/(ij)\)。在 \(i\le j,\ i+j=n\) 时，乘以 \(n\) 后差值为 \(O(i^{-2})\)，逐点极限为 \(cb_iK_i-Kc^2/i\)。在 \(i=0\) 的端点另加 \(cb_0 K_0\)。支配收敛及左右对称给出
\[
 nq^n R(P_n)=2Kc^2 H_{n-1}
 +2c\sum_{i\ge0}(b_i K_i-cK\mathbf1_{i>0}/\max(1,i))+o(1).
\]
代入相邻两阶之差及 \(nq^nR(F_n)\to c/\pi^2\) 即得。

[数值核验](verify_gamma_bernoulli_oddconstant.py)用一万项估算 \(B\approx4.868\)，这一步是浮点计算。\(n=128,256\) 时实际误差与含常数项估计之比分别约 1.00341 与 1.00174。另有[最简分母计算](verify_gamma_bernoulli_oddtriangle.py)，在 \(n=128\) 给出 \(\log\operatorname{den}(A'_n)/n^2\approx9.04444\)。
