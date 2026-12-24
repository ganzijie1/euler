# 稳定值在 \(N<p<2N\) 的分母检验

沿用[稳定值](gamma_cm_dickmanrecipbinetstable_zh.md)，记 \(p>N\) 为奇素数，\(p<2N\)，\(m=2N-p,\ e=\operatorname{ord}_p4,\ w=v_p(4^e-1)\)。设 \(P_i(T)=\prod_{1\le j\le N,j\ne i}(1-j^2 T)\)。定义有限域元素
\[
 Z_{N,p}=\sum_{a=0}^{(m-1)/2}(-1)^a\binom ma (N-a)^{m+1}
 \sum_{1\le k<N,\ e\mid k}\frac{[T^k]P_{N-a}(T)}{k}.
\]
则 \(v_p(\operatorname{den} S(N))\le2+w\)，等号成立当且仅当 \(Z_{N,p}\ne0\)。

事实上稳定值公式中 \((2N)!\) 只含一次 p，\(h_{2i}-h_i\) 在 \(i>p/2\) 时乘 p 后为 1 模 p，其余 p 整。最后的因子 \(1/(1-4^{-k})\) 在 \(e\mid k\) 时赋值为 \(-w\)，此时乘 \(p^w\) 后模 p 为一个固定非零因子除以 k。用 \(i=N-a\) 后二项式系数满足 \(\binom{2N}a\equiv\binom ma\)，且 \(i^{2N}\equiv i^{m+1}\)。故最负赋值的总贡献恰由 Z 检验。

## 高阶数简化

写 \(r=(p-1)/2,\ h=N-r=(m+1)/2\)。对上式中的 i，模 p 有
\[
 P_i(T)=(1-T^r)\prod_{\substack{r<j\le N\\j\ne i}}(1-j^2T).
\]
若 \(e\ge h\)，内和只剩 \(-1/r\)，因为 e 整除 r 且第二因子的次数为 \(h-1\)。故能否达到上界只取决于 p 是否整除
\[
 A_m=\sum_{a=0}^{(m-1)/2}(-1)^a\binom ma(m-2a)^{m+1}.
\]
这里用了 \(N-a\equiv(m-2a)/2\)。特别 \(A_1=1\)，\(A_3=78\)，\(A_5=11990\)。当 \(N=8,p=13\) 时 \(m=3\) 且 \(13\mid A_3\)，确有抵消。故不能直接把短区间内全部素数按三次幂计入分母。
