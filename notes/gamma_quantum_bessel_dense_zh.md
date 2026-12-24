# 连续整数尺度上消去倒数矩的最小整数权重

设 \(\delta M\le d<M\)，其中 \(\delta>0\) 固定。在所有非零整数向量 \(w=(w_1,\ldots,w_M)\) 中要求
\[
 \sum_{j=1}^M w_j j^{-2r}=0\qquad(1\le r\le d).
\]
则
\[
 \min_w\log\|w\|_\infty=2d\log M+O_\delta(M).
\]
该下界允许任意符号，不要求总质量为 1，也没有加入额外的对数消去约束。

## 按素数分离一个下标

固定 \(w_j\ne0\) 及 \(p\mid j\)，假定 \(m=\lfloor M/p\rfloor\le d\)。把下列多项式代入矩等式
\[
 P(X)=X^{d-m+1}\prod_{\substack{1\le l\le M,\ p\mid l\\l\ne j}}(1-l^2X).
\]
它无常数项且次数为 \(d\)。在 \(X=i^{-2}\) 时，若 \(p\nmid i\) 值为 \(p\) 整数，若 \(p\mid i,\ i\ne j\) 值为零。所以 \(w_jP(j^{-2})\) 也是 \(p\) 整数，给出
\[
 v_p(w_j)\ge2d v_p(j)-2(m-1)-v_p((2m)!).
\]
确实写 \(j=pa\)，剩余乘积的绝对值为 \(\prod_{1\le b\le m,\ b\ne a}|a^2-b^2|=(m-a)!(m+a)!/(2a^2)\)，其赋值至多为 \(v_p((2m)!)\)。

## 同时选择下标

对 \(p>1/\delta\) 应用上式，得到
\[
 \log|w_j|\ge 2d\log M-2d\left(\log(M/j)+
 \sum_{p\le1/\delta}v_p(j)\log p\right)
 -4M\sum_{p\mid j}\frac{\log p}p.
\]
括号及最后的素数和均非负，在 \(1\le j\le M\) 上的平均值都为 \(O_\delta(1)\)。分别用阶乘估计、\(v_p(j)\) 的平均值至多 \(1/(p-1)\) 以及 \(\sum_p\log p/p^2<\infty\)。由 Vandermonde 秩，非零支撑至少有 \(d+1\) 项。故支撑内存在一个下标使总损失为 \(O_\delta(M)\)，得到下界。

## 上界

取 \(l=d+1\)，在 \(1\le j\le l\) 上用
\[
 w_j=(-1)^{l-j}\binom{2l}{l-j}j^{2l},
\]
其余为零。将 \(j\) 与 \(-j\) 配对，矩等式来自 \(2l\) 阶差分消去次数小于 \(2l\) 的正偶次幂。该向量的对数高度不超过 \(2l\log l+2l\log2\)，得证。

这说明在连续整数尺度上，若要消去正比例个 Binet 展开项，就需承担 \(M\log M\) 级别的整数权重对数高度。该结论本身没有控制最终求和后的公因子，也没有排除非精确的矩抵消。

## 指数高度下的最优消去阶数

对固定 \(A>0\)，当 \(M/(\log M)^A\le d<M\) 时还有
\[
 \min_w\log\|w\|_\infty=2d\log M+O_A(d(\log\log M)^2).
\]
证明取 \(Y=(\log M)^{A+1}\)，只对 \(p>Y\) 使用前述分离估计。此时
\[
 4M\sum_{p\mid j,\ p>Y}\frac{\log p}p\le4M\log M/Y\le4d.
\]
写 \(s(j)=\prod_{p\le Y}p^{v_p(j)}\)，\(\theta=1/\log Y\)。则
\[
 \frac1M\sum_{j\le M}s(j)^\theta
 \le\prod_{p\le Y}\frac{1-1/p}{1-p^{\theta-1}}=O(1).
\]
左侧用 \(s(j)^\theta=\sum_{l\mid j}b(l)\)，其中 \(b\) 乘法且在小素数幂上为 \(p^{r\theta}-p^{(r-1)\theta}\)，大素数幂上为 0。右侧的对数至多为常数乘 \(\theta\sum_{p\le Y}\log p/p=O(1)\)。

因此除 \(o(d)\) 个下标外有 \(\log s(j)\le (A+2)\log Y\log\log M\)。再排除 \(j<d/2\)，支撑内仍有可用下标。对该项应用分离估计即得下界。上界继续使用有限差分构造，此时 \(\log(M/d)=O_A(\log\log M)\)。

特别地，给定 \(C>0\)，在约束 \(\|w\|_\infty\le e^{CM}\) 下能消去的最大阶数为
\[
 (C/2+o(1))\,M/\log M .
\]
这里仍只要求非零整数向量。上界用 \(A=2\)，下界取 \(d=\lfloor(C/2-\epsilon)M/\log M\rfloor\) 后让 \(\epsilon\downarrow0\)。
