# 临界长度附近的权重

设 \(n=2^k\)，\(d\) 为最接近 \(n^{1/3}\) 的奇数，取 \(r\le k^2-Ck\)，\(C\) 充分大。使用[联立系统](gamma_tensor_mixed_growing_zh.md)中 \(B=1\) 的问题，设
\[
 n\le a,b\le(1+\epsilon)n,\quad n\le N\le n+r,\quad
 2n-r\le z\le 2n+\lfloor\epsilon n/k\rfloor,
\]
其中 \(0<\epsilon<1/10\) 固定。对固定整数 \(p,q\)，\(q>0\)，最小整数解一范数 \(V\) 满足
\[
 \begin{aligned}
 p=q\gamma&\implies V\le \exp(O(k^4)),\\
 p\ne q\gamma&\implies \log V=(-\log(2\epsilon+\epsilon^2)+o(1))d .
 \end{aligned}
\]

## 整数舍入

[临界长度证明](gamma_tensor_mixed_cutoff_zh.md)中 2 处的论证不变，此时 \(D=d+r-1\) 更小，所以分母损失的估计仍适用。奇素数 \(\ell\) 处选 \(z-1\) 为不超过 \(\lfloor\epsilon n/k\rfloor\) 的最大 \(\ell\) 幂的倍数，以该范围代替原证明中选倍数用的 \(D\)。这保留了原来的奇素数估计，因为可覆盖的长度的对数仍为 \(k\log2-O(\log k)\)。

[常系数递推](gamma_tensor_mixed_short_zh.md)的行一范数对数为 \(O(\log n+(D^2/n)\log(n/D))=O(k)\)。乘积算子及层间算子的行范数对数为 \(O(kr\log n)=O(k^4)\)，网格大小对数为 \(O(k)\)。于是舍入额外代价至多为 \(\exp(O(k^4))\)。

## 实数部分

记 \(t=abN^{k-1}/z^k\)，则 \(e^{-\epsilon/2}-o(1)\le t\le(1+\epsilon)^2+o(1)\)。对相应的 \(R\)，有 \(\mathbb E(R/t)^j=\exp(O(k(|j|+j^2)/n))\)，在 \(|j|\le n/3\) 的整数上一致成立。因此对任意固定 \(\delta>0\)，\(\Pr(|\log(R/t)|>\delta)\le 2e^{-c_\delta n/k}\)。由于 \(d=o(n/k)\)，由 Cauchy–Schwarz，固定倍数的 \(d\) 阶正负幂在该例外集上的积分也为 \(e^{-\Omega_\delta(n/k)}\)。

配平构造中 \(t=1+O(1/n)\)，在非例外集上 Taylor 余项至多为 \((3\delta)^m\) 的固定倍数（取 \(0<\delta<1/10\)）。由权重总变差的对数为 \(O(k)\)，令 \(\delta\downarrow0\)，得一致的 \(|A_m-\gamma|\le e^{-\omega(d)}\)。全网格上第一行的最大值则满足
\[
 \log\max|G_{d,N,z}(a,b)|=(\log(2\epsilon+\epsilon^2)+o(1))d .
\]
上界来自非例外集上的最大距离，下界取 \(a=b=\lfloor(1+\epsilon)n\rfloor,N=n,z=2n\)，因 \(d\) 为奇数没有符号抵消。沿用[增长长度的 Gram 估计](gamma_tensor_mixed_growing_zh.md)，取 \(a=b=\lfloor(1+\epsilon)n\rfloor-r,N=n,z=2n\)。这次对任意固定小 \(\delta>0\)，在 \(R=(1+\epsilon)^2\) 的 \(\delta\) 邻域内的概率趋于一。仍能在该邻域内找到长度 \(\gg 1/n\) 的区间，其上概率密度有固定正常数下界。由同一插值估计，最小特征值至少为
\(\exp((\log(2\epsilon+\epsilon^2)-o(1))d)\)。若 \(p=q\gamma\)，所需修正量为 \(e^{-\omega(d)}\)，实数解的范数趋零，故整数权重只付舍入代价。若 \(p\ne q\gamma\)，第一行和 Gram 估计给出匹配下界与上界。

这里的困难在于，仅靠形状参数对应的整除条件无法区分两种增长。上述实数解构造本身允许有理性假设下的极小修正。

