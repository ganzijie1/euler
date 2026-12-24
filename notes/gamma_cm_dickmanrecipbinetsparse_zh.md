# 间隔节点的有理权重与约分障碍

取 \(M=2^L\in[16N^2,32N^2)\)，\(m_i=\lfloor M/i\rfloor,\ 1\le i\le N\)。对[二倍差分构造](gamma_cm_dickmanrecipbinet_zh.md)，有
\[
 \sum_i |c_i|=O(\sqrt N\log N),\qquad
 \log(\operatorname{den}(S)(\gamma-S))
 \ \ge\ M/2-2N^2\log2-o(N^2).
\]
这同时给出有理小权重、精确消去对数及确定的误差符号，但清分母后误差发散。

## 小权重

写 \(u_i=M/i\)，则
\[
 |I_i(0)|=\prod_{j\ne i}\frac{m_i^2}{|m_i^2-m_j^2|}
 \le\frac{2(N!)^2}{(N-i)!(N+i)!}
 \exp\left(C\sum_{j\ne i}\frac1{|u_i-u_j|}\right).
\]
因 \(|u_i-u_j|\ge16|i-j|\)，取整误差由差与和两个因子直接控制。误差指数至多 \(Ci(1+\log N)/N\)，主因子至多 \(2e^{-i^2/(2N)}\)，故绝对值和为 \(O(\sqrt N)\)。在 \(0\le z\le y=M^{-2}\)，
\[
 I_i(z)=I_i(0)\prod_{j\ne i}(1-m_j^2z).
\]
所以 \(|I_i(z)-I_i(0)|\le|I_i(0)|z\sum m_j^2\)。代入 T 的几何求和式，得 \(|c_i|\le(L+O(1))|I_i(0)|\)。特别 \(c_1\ge L I_1(0)>0\)。

## 素数空档

对奇素数 \(3M/2<p<2M\)，所有 \(m_i^2-m_j^2\) 均为 p 进单位，因为不同节点的和至多 \(3M/2\)。除去整除
\(B=\prod_{k=1}^{N-1}(4^k-1)\)
的素数，所有 \(c_i\) 均 p 整。此时 S 中只有 \(-c_1h_{2M}\) 可能产生分母 p，且 \(ph_{2M}\equiv1\bmod p\)。所以若 p 未留在分母中，必整除 \(c_1\) 的分子。

为估计该分子，\(c_1\) 的分母整除
\(M^{2(N-1)}B\prod_{j=2}^N|M^2-m_j^2|\)，由 \(I_1\) 的表达式直接清分母。故分子对数至多 \(N^2\log2+O(N\log N)\)。所除去的 B 本身对数也至多 \(N^2\log2\)。由素数定理得分母对数下界 \(M/2-2N^2\log2-o(N^2)\)。最后在正积分下界中只取 \(1\le t\le2\) 可得 \(\gamma-S\ge e^{-O(N\log N)}\)，结论成立。
