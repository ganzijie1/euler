# 素数平方截断下的整数步长

采用[原函数](gamma_cm_gregoryprimitive_zh.md)记号，取 \(m=p^2,\ N=m-1\)，其中 \(p\) 为奇素数。比较两个同乘数 \(L\) 且前 \(N\) 项整的解，下面用 \(C\) 指分子之差，因此 \(L=0\)。记 \(S=\sum_{n=1}^N[z^n]V\)。

若 \(\deg C\le p\)，则 \(p\mid S\)。在 \(H_{(p-1)/2}\not\equiv0\bmod p\) 时，次数 \(p+1\) 就能让 \(S\) 不被 \(p\) 整除。

## 部分和同余

从 \(AQ=C(1-z)\) 在截断范围内整可知 \(p\mid Q_i\) 对 \(0\le i\le p^2-p\) 成立。在次数 \(i+p-1\) 处，分母有 \(p\) 的项对应 \(Q_i/p,Q_{i-p}/(2p),\ldots\)，依次归纳即可，最后一项可能出现的 \(Q_0/p^2\) 为零。于是对 \(1\le j<p\)，由 \(jp\) 处的原函数整性得 \(\sum_{a\mid j}a c_a\equiv0\bmod p\)，即 \(p\mid c_1,\ldots,c_{p-1}\)。

若 \(\deg C<N\)，则
\[
 \sum_{n=1}^N\frac{Q_n}{p^2-n}=[z^N]AQ=0.
\]
故 \(\sum Q_n/n=\sum p^2 Q_n/(n(p^2-n))\equiv0\bmod p\)，因 \(p\mid n\) 时 \(p\mid Q_n\)。得到
\[
 S\equiv\sum_{a=1}^{N} c_a H_{\lfloor N/a\rfloor}\pmod p .
\]

## 低次数限制

对本原 \(p\) 次根 \(\zeta\)，令 \(z_*=1-\zeta\)。用 \(Q\) 的前 \(m\) 项组成多项式 \(Q_*\)，则 \(C(1-z)-AQ_*\) 从次数 \(m\) 开始。在 \(z_*\) 处 \(A(z_*)=0\)。每个次数 \(j\ge m\) 的项赋值至少为 \(j/(p-1)-\lfloor\log_p(j+1)\rfloor\)，因此 \(v_p(C(\zeta))\ge p^2/(p-1)-2\)（检查每个对数跳点 \(j=p^h-1,\ h\ge3\) 即可）。写 \(C=(1-x)E\)，得到 \(v_p(E(\zeta))\ge p-1\)。

若 \(\deg C\le p\)，则 \(E\) 模 \(p^2\) 为常数倍的 \(\Omega_p\)。确实，把它除以首一 \(\Omega_p\)，余式在 \(1-x\) 的幂基下各非零项在 \(\zeta\) 处赋值的小数部分两两不同，所以每项系数均被 \(p^2\) 整除。因此 \(C\equiv b(1-x^p)\bmod p^2\)，且 \(p\mid b\)。在上式中 \(H_{p^2-1}\) 为 \(p\) 整数，因为其非整项之和为 \(H_{p-1}/p\)，故 \(p\mid S\)。

反向取 \(C=p x(1-x^p)\)。由[乘积估计](gamma_cm_gregoryshift_zh.md)，\(Q=p^2(1-z)z B(1-(1-z)^p)\) 截断到 \(N\) 的各系数均被 \(p\) 整除。因此原函数的前 \(N\) 项在 \(p\) 处整，且
\[
 S\equiv pH_{\lfloor N/2\rfloor}-pH_{\lfloor N/(p+2)\rfloor}\equiv H_{(p-1)/2}\pmod p .
\]
乘上与 \(p\) 互素的公分母即可使所有系数在指定范围内整。

[有限格检验](verify_gamma_cm_gregorymesh.py)另计算了乘数最小且次数尽可能低时的部分和步长。在 \(3\le m\le35\) 范围内，除 \(m=4\) 时为 4，其他步长均为 1。上述定理解释的是更低次数下的局部限制。
