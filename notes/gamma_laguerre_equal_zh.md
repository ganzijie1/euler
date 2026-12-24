# 把求积根上的对数化为阶乘对数

令 \(q=L_n\)，\(K=\sum_{i=0}^{n-1}L_i^2\)。对 \(\deg P<2n\)，要求[求积权重](gamma_laguerre_jump_zh.md)满足每个根上 \(\lambda_s P(s)=1\)。此条件等价于
\[
 P=K+q\sum_{j=0}^{n-1} c_j L_j .
\]
因为 \(K(s)=1/\lambda_s\)，差必须被 \(q\) 整除。于是求积值为 \(\sum_s\log s=\log(n!)\)。设
\[
 E(P)=\int_0^\infty e^{-x}P(x)\log x\,dx-\log(n!).
\]
则
\[
 E(P)=n(H_n-1-\gamma)-\log(n!)
      -\sum_{j=0}^{n-1}\frac{c_j}{n-j}.
\]

## 证明

将 Laguerre 生成函数相乘再与 \(e^{-x}\log x\) 积分，得
\[
 \sum_{i,j\ge0}u^iv^j\int_0^\infty e^{-x}L_i(x)L_j(x)\log x\,dx
 =\frac{-\gamma+\log(1-u)+\log(1-v)-\log(1-uv)}{1-uv}.
\]
在原点邻域由指数衰减可交换积分。对角系数 \(H_i-\gamma\)，非对角为 \(-1/|i-j|\)。用 \(\sum_{i<n}H_i=n(H_n-1)\) 即得结论。

## 算术自由度

若 \(c_j\) 为整数，记 \(D_n=\operatorname{lcm}(1,\dots,n)\)，则
\[
 \{E(P)\}=\tfrac1{D_n}\mathbb Z-n\gamma-\log(n!).
\]
事实上 \(D_n/j\) 的最大公因数为 1。任一模 1 的格点甚至只需对每个素数 \(p\le n\) 取最大素数幂 \(d=p^a\le n\)，在 \(j=n-d\) 处取 \(0\le c_j<d\)。中国剩余定理给出全部剩余类。最后用 \(j=n-1\) 补整数项。若要最小化绝对值，这个整数项为 \(O(n)\)，因为基础误差由 Stirling 公式为 \(-\tfrac12\log n+O(1)\)。

这个等式明确了把对数合并所付的代价。取到最优误差后乘 \(D_n\)，仍需控制 \(\|D_n(n\gamma+\log(n!))\|_{\mathbb R/\mathbb Z}\)，其中保留了阶乘对数。
