# 平移差分给出非零质量与有方向的误差

取偶数 \(d=2s\to\infty\)，整数 \(a\asymp d^3\)，记
\[
 c_i=(-1)^{d-i}\binom di(a+i)^d,\quad x_i=a+i\quad (0\le i\le d),\qquad B=d!.
\]
取整数权重
\[
 w=\sum_{i,j}c_ic_j(e_{x_i}+e_{x_j}-e_{x_ix_j}),\qquad A=\sum_n w_n h_n.
\]
对数逐项抵消。由差分，\(\sum c_i=B,\ \sum c_i x_i^{-r}=0\ (1\le r\le d)\)，故质量 \(B^2\)，前 \(d\) 个倒数矩均消失，包括奇次矩。我们有
\[
 B^2\gamma-A
 =(-1)^s(1+O(d^{-1}))
 \frac{4B^2(d+1)(d+1)!}{(2\pi a)^{d+2}}.
\]
相同主项的绝对值也给出核的绝对积分渐近。当 \(a/d^3\to C>1/(2\pi e^3)\)，其对数为 \(-d\log(2\pi e^3 C)+o(d)\)。

## 一重差分

令 \(F(t)=\sum_i c_i t^2/(x_i^2+t^2)\)。多项式除法后取部分分式，得到
\[
 F(t)=(-1)^s B t^{d+1}\Im\prod_{i=0}^d(x_i-it)^{-1}.
\]
令 \(H=\sum x_i^{-1},\ U=\prod x_i^{-1}\)。把乘积写成 \(U\) 乘上 \(\prod(1-it/x_i)^{-1}\)。各因子模至多为 1，三阶导数用乘法法则估计至多为 \(6H^3\)。虚部在零点的二阶导数为零。于是对全部 \(t>0\)，
\[
 |F(t)-(-1)^s BUHt^{d+2}|\le BUH^3t^{d+4},
 \qquad |F(t)|\le BUHt^{d+2}.
\]
末式来自一阶导数。记 \(d\mu=2dt/[t(e^{2\pi t}-1)]\)，则 \(\int t^k d\mu=2(k-1)!\zeta(k)/(2\pi)^k\) 对 \(k\ge2\) 成立。故在绝对积分意义下相对误差为 \(O(H^2d^2)=O(d^{-2})\)。

## 二重差分

核恰为 \(2BF(t)-\sum_i c_i F(t/x_i)\)。后一项绝对值至多
\[
 BUHt^{d+2}\sum_i\binom di x_i^{-2}
 \le BUHt^{d+2}2^d/a^2,
\]
相对主项为 \(O(2^d/(Ba^2))\)。最后用 \(UH=(d+1)a^{-d-2}(1+O(d^2/a))\) 即得两条渐近。

## 原始分母的精确对数主项

令 \(D=\operatorname{den} A\)。对任意固定整数 \(k\ge1\)，取
\[
 \frac{(a+d)^2}{k+1}<p<\frac{a^2}{k}
\]
中的素数。充分大的 \(d\) 下，所有单下标小于 \(p\)，所有双下标均严格介于 \(kp\) 和 \((k+1)p\)。因而
\[
 p A\equiv -B^2 H_k\not\equiv0\pmod p .
\]
其中 \(k\) 固定，故 \(H_k\) 的分子没有充分大的素因子，且 \(p>d\)。对 \(1\le k\le K\) 的区间应用素数定理得 \(\liminf \log D/a^2\ge 1-1/(K+1)\)。另一方面 \(D\mid2\operatorname{lcm}(1,\ldots,(a+d)^2)\)，令 \(K\) 任意大即得
\[
 \log D\sim a^2.
\]
所以这族原始逼近即使有严格方向，直接清分母后误差仍然发散。

## 逐层修正后保留主项

取 \(a=d^3,\ T=8d+8\)，令 \(N\) 为至少 \((a+d)^2\) 的最小偶数。应用[逐层修正](gamma_inverse_repair_zh.md)，得到整数权重与调和值 \(A'\)，保持质量、零对数和及前 \(s=d/2\) 个倒数偶次矩。此时
\[
 |A'-A|\ll\sqrt d\,2^{-7d},\qquad
 \operatorname{den}(A')\mid
 2^{\lfloor\log_2(N-1)\rfloor}\operatorname{lcm}(1,\dots,T).
\]
由于 \(7\log 2=4.85203\ldots>3+\log(2\pi)=4.83787\ldots\)，有符号误差主项不变。这里只控制了修正后的有符号积分。新的允许公分母对数至多 \(8d+o(d)\)，原始分母对数则为 \((1+o(1))d^6\)。若直接使用该公分母，乘积的对数为 \((8-3-\log(2\pi))d+o(d)>0\)。还需控制实际约分。

数值核对见[平移差分检查](check_gamma_inverse_shift.py)，只涉及修正前的公式。



