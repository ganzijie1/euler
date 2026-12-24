# 同号 Binet 核与支撑末端的素数

设 \(1\le n_1<\dots<n_s=M\)，取非零整数 \(w_i\)，令
\[
 U(n)=H_n-\frac1{2n},\quad R(t)=\sum_i\frac{w_i}{t+n_i^2},\qquad
 D=\operatorname{den}\left(\sum_i w_i U(n_i)\right).
\]
设 \(R\) 在正半轴同号，且 \(\sum_i w_i\log n_i=0\)。令
\(E=(\sum_i w_i)\gamma-\sum_i w_i U(n_i)\)。
对任意 \(M/2\le a<b\le M\)，若 \((a,b)\) 中没有支撑点，且 \(W=\sum_{n_i\ge b}w_i\ne0\)，则存在绝对常数 \(C\) 使
\[
 \log(D|E|)\ge\sum_{a<p<b}\log p-C s\log(eM/s).
\]
求和取奇素数。即使权重任意增大，这个下界仍成立。

## 积分对权重的控制

由 [Binet 公式](gamma_pade_binet.md)，有
\[
 |E|=\int_0^\infty |R(t)|\frac{dt}{e^{2\pi\sqrt t}-1}.
\]
令 \(P(t)=R(t)\prod_i(t+n_i^2)\)。在 \(I=[s^2,2s^2]\) 上有
\[
 \int_I|P(t)|dt\le(3M^2)^s e^{2\pi\sqrt2s}|E|.
\]
把 \(I\) 平分为 \(2s\) 段，在第 \(1,3,\dots,2s-1\) 段各选一点 \(x_j\)，使函数绝对值不超过该段平均值。则
\[
 |P(x_j)|\le(2/s)\int_I|P|,\qquad
 |x_j-x_k|\ge |j-k|s/2.
\]
次数至多 \(s-1\) 的多项式插值给出
\[
 |P(-n_i^2)|\le\max_j|P(x_j)|
 (6M^2/s)^{s-1}\frac{2^{s-1}}{(s-1)!}.
\]
另一方面
\[
 |P(-n_i^2)|=|w_i|\prod_{j\ne i}|n_j^2-n_i^2|
 \ge |w_i|\left((i-1)!(s-i)!\right)^2
 \ge |w_i|\left((s-1)!/2^{s-1}\right)^2 .
\]
合并并用阶乘下界得
\[
 \sum_i|w_i|\le \exp(C s\log(eM/s))|E|.
\]
同一证明对变号核给出以积分绝对值范数代替 \(|E|\) 的结论。

## 素数贡献与结论

对 \(a<p<b\) 的奇素数，由 \(p>M/2\) 且没有支撑点等于 \(p\)，有
\(p\sum_i w_i U(n_i)\equiv W\pmod p\)。
因此每个这样的 \(p\) 都整除 \(DW\)。将素数相乘，再用上面的估计控制 \(|W|\)，得到结论。

若 \(s=o(M)\) 且存在满足条件的空档 \(b-a\ge\eta M\)，则素数定理给出
\[
 D|E|\ge\exp((\eta-o(1))M).
\]
特别地，对任意二次幂支撑，取 \(a=M/2,\ b=M,\ W=w_s\)，下界为 \(\exp((1/2-o(1))M)\)。这包括任意有限个[端点消去式](gamma_mahler_cost_zh.md)的整数线性组合，只要合并后仍满足同号条件，且 \(M\) 是实际最大下标。

该估计允许的例外包括密集支撑、上半段各大空档的尾和为零以及积分核发生显著的正负抵消。
