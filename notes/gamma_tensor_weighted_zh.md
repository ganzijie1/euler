# 用整数权重消去二进尺度的调和数

设 \(n=2^k\)。把[二进尺度](gamma_tensor_binary_scales_zh.md)中的 \(X_0\) 形状参数换成 \(a\)，其余参数保持不变，记所得变量为 \(R_a\)。定义作用在 \(a=n,\ldots,2n\) 上的整数线性泛函
\[
 \mathcal W f=f(n)+k(f(2n)-f(n))-
 \sum_{i=1}^{n-1}b_i(f(ib_i+1)-f(ib_i)),\quad b_i=\lceil n/i\rceil .
\]
显然 \(n\le ib_i<2n\)，总变差 \(O(n\log n)\)，且 \(\mathcal W1=1\)。由于 \(b_i/(ib_i)=1/i\)，得到
\[
 \mathcal W H_{a-1}= k(H_{2n-1}-H_{n-1}),\qquad
 \mathcal W\,\mathbb E\log R_a=-\gamma.
\]

## 单个加权矩

写 \(S_j=\mathcal W\binom{a+j-1}j\)，则
\[
 T_j=\mathcal W\,\mathbb E R_a^j
 =j! S_j\left(\frac{\binom{n+j-1}j}{\binom{2n-1}j}\right)^k.
\]
对任意固定 \(\alpha>0,\ d=\lfloor\alpha n/k\rfloor\)，有
\[
 \log\operatorname{den}(T_d)=(1+o(1))kd\log(n/d).
\]
先证明 \(S_d>0\)。写 \(f(a)=\binom{a+d-1}d\)，其一阶差分非负。若 \(i\le n/2\)，则 \(ib_i\le 3n/2\)，故相应的差分和至多
\(O(n\log n) f(3n/2+1)=o(f(2n))\)，由阶乘商逐项比较即可。若 \(i>n/2\)，则 \(b_i=2\)，各下标不同，差分和至多 \(2f(2n)\)。于是 \(S_d=(k+O(1))f(2n)\)，且 \(\log S_d=O(d\log(n/d))\)。

对 \(p>4d\)，若 \(p\mid 2n-i\)，其中 \(1\le i\le d\)，则 \(p\) 不整除任何 \(n+j,\ 0\le j<d\)，因为 \(2j+i<4d\)。这些素数在 \(\binom{2n-1}d\) 中贡献 \(d\log(n/d)+O(d)\) 的对数，见[同时清分母](gamma_tensor_binary_scales_zh.md)。取 \(k\) 次幂以后，额外的 \(S_d\) 只能约去 \(O(d\log(n/d))\) 的对数。这证明了单项估计。

## 使用正幂多项式

取 \(P_d(t)=\log(3/2)+\sum_{j=1}^d(-1)^{j-1}(2t/3-1)^j/j\)，把常数 \(\log(3/2)\) 换成 \(\sum_{j=1}^d(1/3)^j/j\)，得到有理多项式 \(Q_d\)。系数公分母整除 \(3^d\operatorname{lcm}(1,\ldots,d)\)。对充分小的固定 \(\alpha>0\)，
\[
 |\gamma+\mathcal W\mathbb E Q_d(R_a)|\le \exp(-c n/k)
\]
对某个 \(c>0\) 成立。事实上 \(Z_a=R_a n/a\) 满足 \(\log\mathbb E Z_a^j=O(k(|j|+j^2)/n)\)，对 \(a\in[n,2n]\) 和 \(|j|\le n/2\) 的整数一致成立。取 \(|j|\) 为充分小常数乘 \(n/k\) 的整数部分，用 Markov 不等式得到 \(Z_a\notin[9/10,11/10]\) 的概率为 \(e^{-\Omega(n/k)}\)。在该区间内 \(|2R_a/3-1|\le1/2\)，Taylor 余项为 \(O(2^{-d})\)。在补集上用 \(|\log t|\le t+1/t\) 及 \(|Q_d(t)|\le 2d(1+t)^d\) 配合 Cauchy–Schwarz，所得误差仍为 \(e^{-\Omega(n/k)}\)。总变差只带来多项式因子。

对最终分数，逐项清分母给出的对数上界是 \(O(kd\log(n/d))\)。单个矩的下界没有控制加总时的抵消。
