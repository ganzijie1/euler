# 缺失幂次产生可量化的次数损失

在[端点问题](gamma_cm_endpoint_zh.md)中令 \(P(1)=1\)，次数小于 \(N\)，对数约束全满足，\(g=J(P)\le1\)。设
\[
 W=\frac1N\sum_{\substack{1\le j\le N\\c_j=0}}j .
\]
有绝对常数 \(\eta,c>0\)，使得在 \(W\gg N/\log N\) 时
\[
 g\ \ge\ \frac{1-x_m}{1+x_m}(2H_m-\gamma)-O(e^{-cW}),\qquad
 m=\left\lceil\frac{N-\lfloor\eta W\rfloor}{2}\right\rceil ,
\]
其中 \(x_m\) 是 \(m\) 点移位 Legendre 求积的最大节点。特别地 \(p>N/2\) 时 \(c_p=0\)，素数定理给出 \(W\ge(3/8+o(1))N/\log N\)。故可在[高斯下界](gamma_prevost_gauss_zh.md)中从次数预算扣除至少 \(c'N/\log N\)。

## 负实区间上的一致缺口

对每个非零系数，由[幂次距离](gamma_prevost_largeprime_zh.md)得到
\[
 |c_j|\le \|P\|_2\sqrt{2j-1}
 \prod_{i\ne j,\ c_i\ne0}\frac{i+j-1}{|i-j|}.
\]
其中 \(\|P\|_2=O(N)\) 由面积和 Markov 估计得到。若补齐所有因子，乘积的对数由阶乘直接估计为
\(N\Psi(j/N)+O(\log N)\)，其中
\(\Psi(u)=(1+u)\log(1+u)-(1-u)\log(1-u)-2u\log u\)。
当 \(j\ge N/4\)，每个缺失因子的对数至少为 \(c_1 i/N\)，故可再减 \(c_1 W\)。在 \(1\le r\le2\) 上，\(\Psi(u)+u\log r\) 的唯一最大点为 \(\sqrt{r/(1+r)}>1/2\)，最大值 \(2\operatorname{arsinh}\sqrt r\)。若 \(j<N/4\)，已损失固定正数乘 \(N\)。因此
\[
 |P(-r)|\le\exp(2N\operatorname{arsinh}\sqrt r-c_2W).
\]

## 将缺口传递到所有高频项

令 \(F_N(w)=w^N P((2+w+w^{-1})/4)\)。单位圆上模为 \(O(N^2)\)，在实区间 \([-0.16,-0.12]\) 上模至多为 \(e^{-c_2W}\)，因该区间对应 \(1\le r\le2\)。取该段上 \(k=\lfloor c_3 W\rfloor\) 个等距插值点。对 \(|w|\le0.05\)，Lagrange 基函数的绝对值和至多为 \(C^k\)，因为节点间距为 \(0.04/(k-1)\)，分母含两个阶乘。单位圆 Cauchy 插值余项为 \(O(N^2(0.21/0.84)^k)\)。选充分小的 \(c_3>0\)，可得该小圆盘上 \(|F_N|\le e^{-c_4W}\)。

再用 Cauchy 系数界得前 \(\lfloor\eta W\rfloor+1\) 项系数均指数小，只需 \(\eta\log20<c_4/2\)。由关于 \(w\leftrightarrow1/w\) 的对称性，删去对应最高 Chebyshev 项得到次数小于 \(N-\lfloor\eta W\rfloor\) 的多项式，其函数值及一阶导数误差均为 \(O(e^{-cW})\)。按[截断证明](gamma_cm_endpointlarge_zh.md)恢复非负性和端点，代入精确高斯下界即得结论。
