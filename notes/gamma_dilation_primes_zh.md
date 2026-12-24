# 从单位根对数得到伸缩取样的整除条件

设 \(w_n\) 是支撑在 \(1\le n\le M\) 上的整数，\(S=\sum w_n\)，满足[正整数取样的对数条件](gamma_integer_dilation_zh.md)。记 \(H=M+r-1\)。对任意奇素数
\[
 \sqrt H<p\le r
\]
有 \(p^2\mid S\)。更精确地，令
\[
 b_p=\min_{k\ge r+1}\left\lceil\frac{k-1}{p-1}-v_p(k)\right\rceil .
\]
则 \(p^{b_p}\mid S\)。这里无需调和数部分为整数。

## 证明

置 \(Z(X)=\sum w_n X^n,\ P_r(X)=\sum_{k=1}^r(1-X)^{k-1}/k\)。对数条件在素数 \(p\) 处给出
\(\sum_j v_p(j)[X^j]P_r Z=0\)，求和从 1 开始。因 \(p^2>H\)，仅需取下标为 \(p\) 倍数的系数。单位根筛给出
\[
 0=\sum_{\zeta^p=1}P_r(\zeta) Z(\zeta)
 = S+\sum_{\zeta^p=1,\ \zeta\ne1}P_r(\zeta)Z(\zeta).
\]
对本原 \(p\) 次单位根，\(v_p(1-\zeta)=1/(p-1)\)，由圆分多项式在 1 的值和所有共轭的等赋值得到。收敛的 \(p\) 进对数满足 \(p\log_p\zeta=0\)，故
\[
 P_r(\zeta)=-\sum_{k\ge r+1}\frac{(1-\zeta)^{k-1}}k .
\]
因 \(Z(\zeta)\) 整，且 \(v_p(S)\) 为整数，即得断言。若 \(k\ge p+1\) 且 \(p\nmid k\)，尾项赋值大于 1。若 \(v_p(k)=1\)，则 \(k\ge2p\) 亦成立。若 \(v_p(k)=a\ge2\)，则赋值至少 \(1+p+\cdots+p^{a-1}-a\ge2\)。

## 样本中的投影格

[整数格检验](check_gamma_integer_dilation.py)调用 \(\mathrm{search}(r,24,96,\text{“audit”})\)。以下数字为约化基中两个非零投影所成行列式的绝对值。其余向量投影均为零。

| \(r\) | 非零投影的行列式绝对值 |
|---|---:|
| 4 | 1 |
| 8 | 1 |
| 12 | \(11^2\) |
| 16 | \((11\cdot13)^2\) |
| 20 | \((11\cdot13\cdot17\cdot19)^2\) |

因上面的整除下界与行列式相同，这五组投影格均恰为 \(d\mathbb Z\times\mathbb Z\)，其中 \(d\) 为表中右列。这一结论不依赖约化基的唯一性。

## 对非负部分和的阶数限制

在 \(\sqrt H<p\le r\) 时，\(b_p\ge \lfloor r/p\rfloor\)。事实上 \(v_p(k)=0\) 时直接成立，\(v_p(k)=1\) 时 \(k\ge(\lfloor r/p\rfloor+1)p\)，而 \(v_p(k)\ge2\) 时赋值至少 \(p-1\)。于是当 \(S\ne0,\ r>\sqrt H\) 时
\[
 \log |S|\ge r\log(r/\sqrt H)-O(r).
\]
此处用 \(\sum_{p\le x}\log p/p=\log x+O(1)\)，也可从 \(\log(\lfloor x\rfloor!)\) 按素因子展开，利用 Chebyshev 上界和 \(\sum_p\log p/p^2<\infty\) 得到。

若进一步 \(W_n\ge0,\ S>0\)，只看[正余项公式](gamma_integer_dilation_zh.md)中 \(n=M\) 的一项，就有
\[
 S\gamma-A\ge \frac S{(r+1)M\binom{M+r}r}.
\]
由 \(\binom{M+r}r\le(e(H+1)/r)^r\)，得
\[
 \log(S\gamma-A)\ge 2r\log(r/H^{3/4})-O(r+\log H).
\]
因此若 \(r/H^{3/4}\to\infty\)，该类正部分和的误差必趋于无穷。这个限制只用到 \(W_n\ge0\)，并未覆盖[均值和方差判据](gamma_dilation_density_zh.md)允许的带符号部分和。
