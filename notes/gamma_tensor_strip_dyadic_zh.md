# 用二进分组压缩窄网格的目标整数

取 \(n=2^k,\ d\) 为不超过 \(k\) 的最大奇数，\(B=128\)。在[配平公式](gamma_tensor_balanced_zh.md)中改用
\[
 W f=f(n,n)+\sum_{\ell=n}^{2n-1}
 \left(k-\sum_{r=1}^k 2^r{\bf1}_{2^r\mid\ell}\right)
 (f(\ell+1,b_\ell)-f(\ell,b_\ell)),\qquad
 b_\ell=\left\lfloor\frac{nB}{\lfloor B\ell/n\rfloor}\right\rfloor .
\]
每个 \(1\le i<n\) 唯一对应 \(1\le r\le k,\ n\le 2^ri<2n\)。因此
\[
 \sum_{\ell=n}^{2n-1}\sum_{r=1}^k \frac{2^r{\bf1}_{2^r\mid\ell}}{\ell}
 =H_{n-1}.
\]
总变差为 \(O(nk)\)，消去调和项的等式仍然成立。继续记新分数为 \(A_d\)，各矩采用配平公式的新 \(W\)。

各支撑点上的确定性尺度为 \(ab/n^2\in[1-O(1/n),1+1/B+O(1/n)]\)。由[窄网格的矩估计](gamma_tensor_mixed_strip_zh.md)和 Taylor 余项，
\[
 |A_d-\gamma|\le O(nk)(1/B+O(k/\sqrt n))^{d+1}
 =O(k 2^{-6k}).
\]
修正层改用 \(h=n/4\)，其余不变，则 \(M\asymp d n^{-2}4^{-(d-1)}\asymp k 2^{-4k}\)。整数解的存在与舍入证明不变。因此有理候选相等时权重为 \(O(nk^2)\)，不等时为 \(\asymp_{p,q}n^4/k\)。这里牺牲了两类增长率的间隔，以换取有限求和的计算长度。

## 精确求和

在第 \(s\) 个小区间 \(sn/B\le\ell<(s+1)n/B,\ B\le s<2B\) 上，\(b_\ell\) 恒定。对 \(f(a,b)=\binom{a+j-1}j\binom{b+j-1}j\)，差分为
\[
 \binom{\ell+j-1}{j-1}\binom{b_\ell+j-1}j .
\]
第一项随 \(\ell\) 是次数 \(j-1\) 的多项式。对每个 \(r=0,\ldots,k\) 考虑区间内所有 \(2^r\) 的倍数，写成 \(\ell_0+2^r i,\ 0\le i<m\)。令 \(P(i)=\binom{\ell_0+2^r i+j-1}{j-1}\)。只需 \(j\) 个整数值就能按 Newton 公式求和
\[
 \sum_{i=0}^{m-1}P(i)=\sum_{v=0}^{j-1}\binom m{v+1}\Delta^vP(0).
\]
其中 \(r=0\) 的系数为 \(k\)，其余为 \(-2^r\)。如此可在关于 \(k\) 的多项式时间内算出所有 \(S_j\)、目标分数和[同余判据](gamma_tensor_strip_moduli_zh.md)的 \(a,L\)，即便 \(n=2^k\) 已超过能直接枚举的范围。

[整数求和程序](verify_gamma_strip_dyadic.py)对 \(k=8,12,14\) 逐项与直接求和比较，六组测试中最大为 \(k=36\)，其既约分母二进制位数为 41645。误差负二进制对数数值上约为 251.44，不是所需的分母级小量。
