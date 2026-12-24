# 完整节点的二进分母

在[二重极点外插](gamma_double_interpolation_zh.md)中取 \(M=2^k,\ k\ge2\)，节点 \(1,\ldots,M\)。对所得有理数 \(A\) 有
\[
 v_2(A)=-2kM-k-2+v_2(k+1).
\]
以下用插值基逐项计算。

置 \(B(a)=H_{a-1}^{(2)}+1/a+1/(2a^2)\)，\(W_a=\sum_{\lambda=1,2,4} w_\lambda\lambda B(\lambda a)\)，其中 \(w=(2k,2-3k,k-1)\)。有
\[
 A=\sum_\lambda w_\lambda U(\lambda M)-M^{-2M}\sum_{a=1}^M a^{2M}d_a J_a W_a,\quad
 U(n)=H_n-1/(2n),
\]
\[
 d_a=(-1)^{a-1}\frac{a}{M}\frac{(M!)^2}{(M-a)!(M+a)!}
 =\frac a{M+a}\prod_{j<a}\frac{1-M/j}{1+M/j},
\quad J_a=M\int_0^1\prod_{j\ne a}\big(t-(M/j)^2\big)dt .
\]
这是把 Lagrange 插值多项式的首项系数
\(2(-1)^{a-1}a^{2M-2}(M!)^2/((M-a)!(M+a)!)\)
乘以 \(a^3 W_a/2\)，再以 \(t=M^2y\) 换元得到的。

有 \(J_a\equiv1\bmod 2^k\)。事实上第 \(l\ge1\) 个初等对称式的赋值至少 \(2(l-1)\)，而积分引入 \(M-l\) 满足 \(v_2(M-l)=v_2(l)\le2(l-1)\)。所有 \(d_a\) 的赋值至少为 \(-1\)，且奇数 \(a\) 时为单位。

## 奇数节点的部分和

记 \(b_a=a^{2M}d_a J_a\)。对 \(1\le j<M\)，有
\[
 v_2\left(\sum_{a>j,\ a\ {\rm odd}} b_a\right)
 =v_2(j)-1\quad(j\ {\rm even}),
\]
而 \(j\) 为奇数时只用到总和为二进整数。为证明偶数情形，令 \(h=v_2(j)\ge1\)。在模 \(2^h\) 下，可把 \(a^{2M},J_a,a/(M+a)\) 都换成 1。其余乘积按 \(l<a\) 的因子逐项展开成前缀差的和。\(l\le j\) 的因子构成共同的奇单位，而 \(a>j\) 的奇数共 \((M-j)/2\) 个，赋值为 \(h-1\)。对 \(l>j\)，加入第 \(l\) 个因子所致的前缀差赋值为 \(k+1-v_2(l)\)，还要乘 \(a>l\) 的奇数个数。若 \(l\) 偶，后者赋值为 \(v_2(l)-1\)，若 \(l\) 奇，前者已经大于 \(k\)。所以不会改变上述首项赋值。

于是
\[
 v_2\left(\sum_{a\ {\rm odd}} b_a H_{a-1}^{(2)}\right)=-k .
\]
交换求和后，第 \(j\) 项为前述部分和除以 \(j^2\)，唯一最低项来自 \(j=M/2\)。

## 合并三种尺度

用 \(B(2a)=B(a)/4+\sum_{i=1}^a(2i-1)^{-2}+1/(4a)\)，可知奇数 \(a\) 上
\[
 W_a=\alpha H_{a-1}^{(2)}+\varepsilon_a,\qquad
 \alpha=w_1+w_2/2+w_4/4=3(k+1)/4,\qquad
 v_2(\varepsilon_a)\ge\min(-2,v_2(\alpha)-1).
\]
这里下标 \(1,2,4\) 指实际缩放倍数。误差赋值严格大于 \(-k+v_2(\alpha)\)，因为 \(k\ge2,\ v_2(k+1)<k\)。偶数节点有 \(v_2(b_a)\ge2M-1\)，且 \(v_2(W_a)\ge-2k-5\)，足以排除相消。于是 \(\sum b_a W_a\) 的赋值为 \(-k+v_2(\alpha)\)。最后简单极点的调和数部分赋值至少 \(-k-3\)，不影响结论。

在 \(M\le x^{1/2}\le 2M\) 及 \(0\le t\le1/2\) 上，[正余项](gamma_double_interpolation_zh.md)积分中的乘积每个因子至少为 \(1/4\)。故 \(I_1\ge e^{-O(M)}\)，进而
\[
 \operatorname{den}(A)(\gamma-A)\ge \exp(2M\log M-O(M)).
\]
这排除了完整节点的这一逼近直接证明无理性的可能。

