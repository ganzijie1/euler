# 连续节点的实误差指数

沿用[稳定值](gamma_cm_dickmanrecipbinetstable_zh.md)。令 \(S(N)\) 为连续节点 \(1,\ldots,N\) 时的 \(S_0\)，取 \(L=1+\lfloor\log_2 N\rfloor\)，则 \(S_L=S(N)\)。存在唯一正根
\[
 b=\pi+\arctan b .
\]
有
\[
 \lim_{N\to\infty}-\log(\gamma-S(N))/N=\log(1+b^2).
\]

按[正积分](gamma_cm_dickmanrecipbinet_zh.md)，令 \(t=N^2x^2\)，上下界的核心因子为
\[
 \exp\left(-\sum_{j=1}^N\log(1+(j/(Nx))^2)\right)
 \frac{2\,dx}{x(e^{2\pi Nx}-e^{-2\pi Nx})}.
\]
两侧额外因子分别为 L 和至多 \(O(L+N+x^2)\)。在任意正紧区间上的指数率一致为
\[
 \Phi(x)=2\pi x+\int_0^1\log(1+(u/x)^2)du
 =2\pi x+\log(1+x^{-2})-2+2x\arctan(1/x).
\]
大 x 尾部由指数衰减控制。小 \(x<\epsilon<1/2\) 至少有 \(N/2\) 个因子 \((1+(j/(Nx))^2)^{-1}\) 不超过 \(4x^2\)，且双曲正弦倒数为 \(O((Nx)^{-1})\)，故该段总量至多多项式因子乘 \((2\epsilon)^N\)。于是由紧区间上取极小值得所需率。求导得 \(\Phi'(x)=2(\pi+\arctan(1/x)-1/x)\)，故最小值为 \(\Phi(1/b)=\log(1+b^2)\)。

在 \(N=2^s+1\) 上，若最简分母的奇数部分记作 \(Q_N\)，则
\[
 \frac1N\log(\operatorname{den}(S(N))(\gamma-S(N)))
 =\frac{\log Q_N}N-\log\frac{1+b^2}{4}+o(1).
\]
因此关键门槛为 \(\log((1+b^2)/4)\)。
