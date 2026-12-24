# 平移权重产生的对数线性式

用[二倍变换](gamma_orbit_integer_jets_zh.md)的 \(w_j\)，定义
\[
 A_N=\sum_{j=1}^N w_j\log(2j-1)-2\log N,\qquad
 Z_N=\sum_{j=1}^N\frac{2j-1}{N^2}E_j,
\]
其中 \(E_j\) 独立且服从均值为 1 的指数分布。则
\[
 A_N=\gamma+\mathbb E\log Z_N<\gamma,\qquad
 \gamma-A_N=\frac{2}{3N}+O(N^{-2}).
\]

## 对数积分

记 \(b_j=(2j-1)/N^2\)。由部分分式
\[
 \mathbb E e^{-tZ_N}=\prod_{j=1}^N(1+b_jt)^{-1}
 =\sum_{j=1}^N\frac{w_j}{1+b_jt}.
\]
这是因为留数给出 \(w_j=b_j^{N-1}/\prod_{i\ne j}(b_j-b_i)\)。对密度取对数矩并用 \(\mathbb E\log E_j=-\gamma\) 得恒等式。严格不等式来自 \(\mathbb E Z_N=1\) 和对数的严格凹性。

置 \(Y=Z_N-1\)，则
\[
 \mathbb E Y^2=\frac{4N^2-1}{3N^3},\quad
 \mathbb E Y^3=2\sum b_j^3=O(N^{-2}),\quad
 \mathbb E Y^4=3(\sum b_j^2)^2+6\sum b_j^4=O(N^{-2}).
\]
在 \(Y\ge-1/2\) 上将 \(\log(1+Y)\) 展开到三阶，余项为 \(O(Y^4)\)。另一方面
\[
 \Pr(Z_N<1/2)\le e^{N/8}\prod_j(1+Nb_j/4)^{-1}
 \le e^{-N/8+N^2\sum b_j^2/32}.
\]
用到 \(\log(1+x)\ge x-x^2/2\)。因 \(Z_N\ge E_1/N^2\)，负对数部分的二阶矩是 \(O(1+\log^2 N)\)，故此事件的贡献指数小。合并即得误差。

## 素数方向

当 \(p=2N-1\) 为奇素数时，\(\log p\) 在 \(A_N\) 中的系数是 \(w_N\ne0\)，在所有此前 \(A_i\) 中均为零。素因数分解唯一性给出这些 \(A_{(p+1)/2}\) 在有理数上线性无关。若采用 Schanuel 猜想，则任意有限组这样的数代数独立，因为它们的指数都是代数数。进而相应 \(h\) 个误差 \(\gamma-A_N\) 的超越次数至少是 \(h-1\)，由加入单个 \(\gamma\) 至多增加一维可知。

即使 \(\gamma\) 有理，这个下界也成立，此时相应误差在 Schanuel 假设下的超越次数会等于 \(h\)。要识别极限的算术性质，还缺一条能给出严格小于 \(h\) 的上界的关系。
