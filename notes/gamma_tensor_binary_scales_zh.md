# 用二进尺度降低调和数下标

在[两个尺度](gamma_tensor_two_scales_zh.md)中，分母的主要部分来自下标约为 \(n^2\) 的调和数。现在令 \(n=2^k\)，取相互独立的速率一 Gamma 变量 \(X_0,\ldots,X_k,Y_1,\ldots,Y_k\)，形状参数分别为 \(n,2n\)。记
\[
 R=X_0\prod_{i=1}^k(X_i/Y_i),\qquad
 C=(k+1)H_{n-1}-kH_{2n-1}.
\]
则
\[
 \mathbb E\log R=C-\gamma,\qquad
 M_j=\mathbb E R^j=(n)_j^{k+1}(2n)_{-j}^k ,
\]
其中 \((a)_j=\Gamma(a+j)/\Gamma(a)\)。取 \(d\) 为不超过 \(\alpha n/k\) 的最大奇数，\(\alpha>0\) 为充分小的常数。沿用前文的 \(P_d\)，两个端点为
\[
 C-\mathbb E P_d(R)<\gamma<C+\mathbb E P_d(R^{-1}).
\]

## 误差

对 \(|j|\le n/2\) 的整数，用阶乘商逐项估计可得
\[
 |\log M_j|\le C_0 k(|j|+j^2)/n .
\]
一次主项因 \(\log n=k\log2\) 抵消。选 \(j=\lfloor c_0 n/k\rfloor\)，其中 \(c_0>0\) 充分小。对 \(R^j,R^{-j}\) 用 Markov 不等式，得到
\(\Pr(|\log R|>\log(3/2))\le 2e^{-c_1 n/k}\)。
在余下区域，两项 Taylor 积分余量至多 \(4\cdot2^{-d}\)。在例外区域同[前文](gamma_tensor_two_scales_zh.md)用 Cauchy–Schwarz，贡献至多 \(4d\,3^d\exp((-c_1/2+O(\alpha^2))n/k)\)。因此两端误差均为 \(e^{-\Omega(n/k)}\)。

取每个 \(X_i\) 位于 \(ne^{2/k}\) 至 \(ne^{2/k}+1\) 内，每个 \(Y_i\) 位于 \(2n\) 至 \(2n+1\) 内，则 \(R>3\)。每个 \(X_i\) 满足条件的概率至少为 \(\exp(-O(n/k^2+\log n))\)，由 Stirling 公式及 \(e^{2/k}-1-2/k=O(k^{-2})\) 得到。每个 \(Y_i\) 满足条件的概率至少为 \(e^{-O(\log n)}\)。联合概率至少为 \(e^{-O(n/k)}\)，故下端误差至少有此量级。把指数 \(2/k\) 改为 \(-2/k\) 同理得到上端误差下界。

## 端点的分母

对 \(1\le j\le d\)，有
\[
 M_j=j!\binom{n+j-1}j^{k+1}\binom{2n-1}j^{-k},\qquad
 M_{-j}=\frac{\binom{2n+j-1}j^k}{j!\binom{n-1}j^{k+1}}.
\]
对固定 \(a\) 及 \(j\le d<a\)，所有 \(\binom aj\) 都整除
\(\binom ad\operatorname{lcm}_{0\le i\le d}\binom di\)，由 \(\binom aj\binom{a-j}{d-j}=\binom ad\binom dj\) 即得。对 \(\binom{a+j-1}j\) 也一样，因为
\(\binom{a+j-1}j\binom{a+d-1}{d-j}=\binom{a+d-1}d\binom dj\)。
按素数进位计数，\(\binom di\) 均整除 \(\operatorname{lcm}(1,\ldots,d+1)\)。故两端既约分母的对数至多
\[
 O(n+d\log d+kd\log(n/d))=O(n\log\log n).
\]
另一方面，每个 \(3n/2<p<19n/10\) 的素数仅在 \(H_{2n-1}\) 里贡献一个 \(1/p\)，所有矩和 \(P_d\) 的系数均在该处整，且 \(p>k\)。故两个端点的既约分母对数都至少为 \((2/5-o(1))n\)。这仍然超过误差负对数的量级 \(n/\log n\)。

## 调和项保留下来的全部大素数

实际上两个端点均满足 \(\log D_\pm\ge(2-o(1))n\)。固定 \(\epsilon>0\)，只看 \(\epsilon n<p<2n\)，取 \(n\) 足够大使得 \(p>d\)。去掉所有整除 \(\binom{2n-1}d\binom{n-1}d\) 的素数，对数损失至多 \(O(d\log(n/d))=o(n)\)。其余大素数不出现在矩分母中。

记 \(a=\lfloor(n-1)/p\rfloor,\ b=\lfloor(2n-1)/p\rfloor\)。有
\[
 pC\equiv H_a-k(H_b-H_a)\pmod p .
\]
\((a,b)\) 只有依赖 \(\epsilon\) 的有限多种取值，且 \(b>a\)。右端清分母后的整数对充分大的 \(k\) 非零且为 \(O_\epsilon(k)\)，故不被 \(p\) 整除。于是这些素数在两个端点里都恰好保留一次。由素数定理并令 \(\epsilon\downarrow0\) 即得结论。

## 若把所有矩同时清分母

设 \(L_+,L_-\) 分别为 \(M_1,\ldots,M_d\) 和 \(M_{-1},\ldots,M_{-d}\) 的最小公分母。则
\[
 \log L_\pm=(1+o(1))kd\log(n/d).
\]
上界已由二项式整除证明得到。下界看末项即可。对 \(p>4d\)，若 \(p\mid 2n-i\) 且 \(1\le i\le d\)，则对 \(0\le j<d\)，由 \(2(n+j)-(2n-i)=2j+i\) 得 \(p\nmid n+j\)。同理若 \(p\mid n-i\)，则 \(p\nmid 2n+j\)。所以末项分母中相应的大素因子没有约去。两组二项式 \(\binom{2n-1}d,\binom{n-1}d\) 的对数均为 \(d\log(n/d)+O(d)\)，而每个 \(p\le4d\) 对任一二项式贡献至多 \(\log(2n)\)，总贡献 \(O(d)\)。即得所需下界。这一步针对同时清分母，不能直接套到已加总的单个端点。

## 任意奇数截断次数

上述误差下界在任意允许的奇数 \(d\) 上都成立。更精确地，取同样两个事件，充分大的 \(n\) 时分别给出 \(R>4\) 和 \(1/R>4\)。把余量积分限制在 \([3,4]\) 得两个误差各自至少为 \(2^d e^{-C n/k}/4\)，其中 \(C\) 为绝对常数。故只要误差趋零，就必有 \(d=O(n/k)\)，前文大素数保留论证仍适用。这样排除了通过改变奇数截断次数使既约分母乘误差趋于零的可能。

[精确分数检查](verify_gamma_tensor_scales.py)取 \(k=9,\ldots,14\)。在 \(n=16384,\ d=59\) 时，两个端点的既约分母对数约为 \(38196.4,\ 37903.2\)，宽度负对数约为 \(100.5\)。
