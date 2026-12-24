# 二倍伸缩的矩系数公分母

令 \(C_k\) 取自[质量为一的构造](gamma_tree_probability_zh.md)。有
\[
 \log\operatorname{lcm}_{1\le k\le n}\operatorname{den} C_k
 =\frac{3\log2}{\pi^2}n^2+O(n\log n).
\]
这里估计中间系数。最终有理逼近 \(R_n\) 的分母还涉及乘法和加法抵消。

写 \(P_k(X)=1-\prod_{i=1}^k(1-iX)\)，则
\[
 C_k=\sum_{r=1}^k[X^r]P_k(X)\frac{2^r}{2^r-1}.
\]
若奇素数 \(p\) 上 2 的乘法阶为 \(k\)，则 \(p>k\)，末项系数 \((-1)^{k+1}k!\) 是单位，且先前各项均整。因此 \(v_p(C_k)=-v_p(2^k-1)\)。由提升指数公式，\(\operatorname{lcm}_{r\le n}(2^r-1)\) 与上述公分母之商只包含不超过 \(n\) 的素数，且各自赋值不超过 \(\log_p n\)。

最后，对每个奇素数用同一公式可得 \(\prod_{r\le n}\Phi_r(2)=\operatorname{lcm}_{r\le n}(2^r-1)\)，其中 \(\Phi_r\) 是分圆多项式。由 Möbius 反演 \(\log\Phi_r(2)=\phi(r)\log2+O(1)\)，并用 \(\sum_{r\le n}\phi(r)=3n^2/\pi^2+O(n\log n)\) 即得结论。
