# 超过任意固定多项式的权重范围

沿用[固定单位根阶数及偏移](gamma_mahler_offsets_zh.md)。记
\(Z=(\log N)^2/\log\log N\)。
存在只依赖固定参数的正数 \(c,C\)，使充分大的 \(N=2^K\) 上，任意非零整数向量 \(w\) 若 \(\max |w_i|\le\exp(cZ)\)，就有
\[
 \left|\sum_i w_i E_i\right|\ge\exp(-CZ),\qquad
 E_i=H_{\lfloor Nt_i\rfloor}-\log(Nt_i)-\gamma.
\]
若两种对数均消去，则由原文的大素数分母估计，仍有 \(D|S\gamma-A|\ge\exp(c' N)\)。

## 有理系数与余项

对每种固定的余数向量 \(u\)，有
\[
 E_i=\int_0^\infty e^{-Nz}g_i(z)\,dz,\qquad
 g_i(z)=\frac1z-\frac{e^{-u_i z/t_i}}{t_i(1-e^{-z/t_i})}.
\]
这是 digamma 函数的积分式，也可由调和数的积分及 Frullani 公式得到。对 \(m\le J\)，展开系数 \(e_{im}=g_i^{(m-1)}(0)\) 有共同分母及绝对值均至多 \(\exp(O(J\log(2J)))\)。例如取 \(x=e^{z/B}\) 使指数为整数次幂，从 Bernoulli 数递推或
\[
 B_n=\sum_{k=0}^n\frac{1}{k+1}\sum_{r=0}^k(-1)^r\binom kr r^n
\]
可直接清分母。固定半径圆盘上的 Cauchy 估计，配合正轴远离零点处的有界性，给出 Taylor 余项在全正轴至多 \(C_0^{J+1}z^J\)。积分得
\[
 E_i=\sum_{m=1}^J e_{im}N^{-m}+
 O(C_0^{J+1}J!N^{-J-1}).
\]

## 避免取值时降秩

取整数 \(d\ge1\)。由[线性阶数界](gamma_mahler_order_zh.md)，可选 \(L=O(d)\)，使行 \(s=0,\ldots,d+1\)，列 \(l=1,\ldots,L-1\) 的移位矩阵满行秩。

取所有长度 \(L\) 的向量 \(a\) 满足
\[
 \sum_{l=1}^L a_l e_{i,l+s}=0
 \quad (1\le s\le d,\ \text{所有 }i).
\]
令 \(Q_a(X)=\sum_l a_l X^l\)，并令 \(P_{ai}(X)\) 为乘以第 \(i\) 个形式级数后的多项式部分。对每个给定 \(N>0\)，所有 \((P_{ai}(N))_i\) 张成全空间。

否则取非零向量 \(w\) 在其正交补。则
\[
 r_l=\sum_i w_i\sum_{m=1}^l e_{im}N^{l-m}
 =\sum_{i,s=1,\ldots,d}^{*} b_{is}e_{i,l+s}
\]
右端求和遍历所有坐标 \(i\) 与 \(1\le s\le d\)，因为左端向量在上述约束的行空间。比较 \(r_{l+1}-Nr_l\)，\(1\le l<L\)，得到
\[
 \sum_i w_i e_{i,l+1}=\sum_{i}\sum_{s=1}^d b_{is}
 (e_{i,l+s+1}-Ne_{i,l+s}).
\]
从最高移位 \(d+1\) 向下利用独立性，先得全部 \(b_{is}=0\)，再得 \(w=0\)，矛盾。

## 整数大小

清除到 \(J=L+d\) 的共同分母，由满秩子式及 Cramer 法则，可取上述核的整数张成组，使 \(\max|a_l|\le\exp(C_1d^2\log(2d))\)。乘以同一个公共分母还可令所有 \(P_{ai}\) 为整系数，增大 \(C_1\) 即可。于是
\[
 |Q_a(N)E_i-P_{ai}(N)|
 \le \exp(C_2d^2\log(2d))N^{-d-1}.
\]
取 \(d=\lfloor\eta\log N/\log\log N\rfloor\)，固定 \(\eta>0\) 充分小。上述误差至多 \(\exp(-\eta Z/2)\)。选 \(c<\eta/2\)，对给定非零整数 \(w\) 取张成组内的一行使 \(\sum_i w_iP_{ai}(N)\) 是非零整数。其对应的加权误差小于 \(1/2\)。又 \(|Q_a(N)|\le\exp(C_3 Z)\)，给出所需下界。
