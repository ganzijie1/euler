# 素数幂截断的局部步长

令 \(j\ge1,\ p\ge3j+2\) 为素数，\(q=p^j,\ m=pq,\ N=m-1\)。沿用[平方截断](gamma_cm_gregorymesh_zh.md)中 \(L=0\) 的差多项式及部分和 \(S\)。令
\[
 a_0=\min\{a\ge1:H_{\lfloor (p-1)/a\rfloor}\not\equiv0\bmod p\}.
\]
则使 \(S\) 为 \(p\) 单位且前 \(N\) 项整的最小次数恰为 \(q+a_0-1\)。有 \(2\le a_0\le(p+1)/2\)，由 \(H_{p-1}\equiv0,\ H_1=1\) 可见。

## 两个整除估计

首先 \(C\) 在模 \(p^{j+1}\) 下是 \(1-x^q\) 的倍数。取任意非平凡 \(q\) 次根 \(\zeta\)，其 \(v_p(1-\zeta)\ge1/\varphi(q)\)。与平方情形一样，截断乘积的尾项给出
\[
 v_p(C(\zeta))\ge\min_{n\ge pq}
  (n/\varphi(q)-\lfloor\log_p(n+1)\rfloor)
 \ge p^2/(p-1)-(j+1)\ge2j+1 .
\]
第二个不等式只需在 \(pq\) 和其后依次出现的 \(p^h-1\) 比较。根 1 处有 \(C(1)=0\)。对全部 \(q\) 次根作离散 Fourier 反演，除以 \(q\) 后各同余类的系数和仍被 \(p^{j+1}\) 整除。

其次对 \(s=0,\ldots,j\)，有
\[
 v_p(Q_i)\ge s\quad(0\le i<(p-s)q).
\]
对 \(s\) 归纳，并在固定 \(s\ge1\) 时对 \(i\) 递增归纳。考虑 \(AQ\) 的次数 \(i+q-1<pq-1\)。分母为 \(q\) 的项是 \(Q_i/q\)，分母为更大 \(q\) 倍数的项只涉及更早的 \(Q\)。其他项的分母赋值至多 \(j-1\)，所需的 \(Q\) 下标小于 \((p-s+1)q\)，由上一层已被 \(p^{s-1}\) 整除。乘 \(q\) 后即得结论。

## 确定最低次数

若次数不超过 \(q+a-1,\ a\le(p+1)/2\)，则由第一估计
\[
 C(x)\equiv(1-x^q)\sum_{b=1}^a c_b x^{b-1}\pmod{p^{j+1}}.
\]
对 \(1\le b\le a\)，第二估计给出 \(p^j\mid Q_{qb}\)，因 \(b<p-j\)。由原函数第 \(qb\) 项整性，\(\sum_{d\mid qb} d c_d\equiv0\bmod p^j\)。其中 \(q+1,\ldots,q+a\) 都与 \(p\) 互素且大于 \(b\)，不可能整除 \(qb\)。于是逐个得到 \(p^j\mid c_b\)，因而所有系数均被 \(q\) 整除。

令 \(W_n=\sum_{d\mid n}dc_d\)，则 \(Q_n\equiv W_n\bmod p^{v_p(n)}\)，故 \(v_p(Q_n)\ge v_p(n)\)。由于 \(\deg C<N\)，有 \(\sum_{n=1}^N Q_n/(pq-n)=0\)，所以
\[
 \sum_{n=1}^N Q_n/n=\sum_{n=1}^N pq Q_n/(n(pq-n))\equiv0\bmod p.
\]
最后得
\[
 S\equiv\sum_{b=1}^a(c_b/q)H_{\lfloor(p-1)/b\rfloor}\pmod p .
\]
这里用 \(qH_{\lfloor N/b\rfloor}\) 中只有分母为 \(q\) 倍数的项有贡献。故 \(a<a_0\) 不可行。取 \(C=q x^{a_0-1}(1-x^q)\)，则 \(Q=q^2 (1-z)^{a_0-1}z B(1-(1-z)^q)\) 在所需范围中系数赋值至少为 \(2j-1\ge j\)，由[乘积估计](gamma_cm_gregoryshift_zh.md)知之。原函数的各系数在 \(p\) 处整，且 \(S\) 为单位。清除其余素数的分母即得结论。

## 阈值的初等上界

有 \(a_0=O(p^{2/5})\)。设 \(M=\lceil C p^{2/5}\rceil\)，若 \(a_0>2M\)，则对 \(M\le a\le2M\)，\(r_a=\lfloor(p-1)/a\rfloor\) 互异且 \(H_{r_a}=0\bmod p\)。相邻差 \(d=r_a-r_{a+1}\) 在 \(1\) 与 \(1+p/M^2\) 之间。固定 \(d\) 时，\(r_{a+1}\) 是
\[
 \frac{d}{dX}\prod_{i=1}^d(X+i)
\]
的模 \(p\) 根，因为连续 \(d\) 个倒数之和为零。导多项式非零且次数为 \(d-1\)。故 \(M\le\sum_{d\le1+p/M^2}(d-1)\)，与 \(C\) 取充分大矛盾。

[核验](verify_gamma_cm_gregorymeshpower.py)直接计算八组截断的原函数有理系数，包括 \(m=11^3\)，并枚举 \(5\le p<5000\) 的调和数条件。只有 1093 和 3511 需要 \(a_0=3\)，对应非零余数分别为 625 与 1745。对这两个大素数仅作调和数检验。
