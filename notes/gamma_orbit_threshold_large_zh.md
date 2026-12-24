# 大素数处的半平方上界

设 \(0<\epsilon<1/10,\ c=1/2+\epsilon,\ n=d+2,\ M=\lfloor cn^2\rfloor\)。在[整数格对偶](gamma_orbit_threshold_zh.md)中把允许范围改为 \(1\le i\le M\)。对每个 \(p>n/2\)，当 \(n\) 充分大时仍有 \(b_0\in\mathbb Z_p\)。

若 \(p\ge n\)，对 \(1\le a\le cn\) 用 \(i=1,\ldots,n-1\) 插值 \(Q_a\)，所有系数均整。模 \(p\) 时由这些 \(a\) 生成的乘法群含 \(1,\ldots,n-1\) 中所有合数及 1，因为真因子至多为 \(n/2\)。它也包含 \(cn\) 以内的素数。为使群大小严格超过 \(d\)，若 \(p\le(1+\epsilon)n\)，则已有超过 \((p-1)/2\) 个生成元，故群为全群。若 \(p>(1+\epsilon)n\)，则它包含 \((1+\epsilon)n\) 以内的全部合数，由素数定理个数超过 \(d\)。因此每个 \(1\le j\le d\) 均有 \(a^j\not\equiv1\bmod p\)，所有 \(b_j\) 整。

若 \(n/2<p\le cn\)，直接在 \(1,\ldots,n-1\) 上插值 \(Q_p\)，每个 Lagrange 基的系数赋值至少为 \(-1\)，故 \(v_p(b_j)\ge j-1\)。

## 最高若干次的系数

以下 \(cn<p<n\)。由于 \(2M_p\le n^2/2\)，\(Q_2\) 的所有系数整，故
\[
 v_p(b_j)\ge -v_p(2^j-1)>-n\log 2/\log p\qquad(1\le j\le d).
\]
还可对 \(1\le a\le cn\) 在 \(i=1,\ldots,n-1\) 插值 \(Q_a\)。每个 Lagrange 基的系数赋值至少为 \(-1\)。这些 \(a\) 在模 \(p\) 的单位群中超过一半，因而生成整个群。对 \(1\le j<p-1\) 可选 \(a^j-1\) 为单位，得到 \(v_p(b_j)\ge-1\)。

置 \(m=\lfloor M/p\rfloor,\ h=2,\ r=d-p+1\)。令 \(I=\{1,\ldots,\min(m,p-1)\}\)。在 \(i\in I\) 上 \(i^d Q_p(1/i)\) 为整，其表达式为
\[
 L(p)i^d+\sum_{j=1}^d b_j(p^{-j}-1)i^{d-j}.
\]
设这些系数的最小赋值 \(v\le -(p-1)\)。乘以 \(p^{-v}\) 后模 \(p^2\) 化，由上界可略去 \(j<p-1-h\) 的项。故有整系数多项式 \(B\) 次数至多 \(r+h\)，及 \(a\in\mathbb Z_p\)，使
\[
 B(i)+ai^d\equiv0\pmod{p^2}\quad(i\in I),
\]
且系数中至少有一个单位。以下所用点数估计均由
\[
 \frac{cn^2}{2p}-(n-p)\ge(2\sqrt{c/2}-1)n,\quad
 2cn^2/p-n\ge2\epsilon n,\quad 2p-n>2\epsilon n
\]
及 \(h=o(n)\) 得到。

模 \(p\) 时 \(i^d=i^r\)，且 \(|I|>r+h\)，故 \(B(X)\equiv-aX^r\bmod p\)，\(a\) 必为单位。令 \(U=(B+aX^r)/p\)，在 \(I\) 上有
\[
 U(i)\equiv-a i^r f(i),\qquad f(i)=(i^{p-1}-1)/p\bmod p .
\]
利用 \(f(2i)=f(2)+f(i)\) 在模 \(p\) 下成立。若 \(m>p-1\)，原同余对 \(i\le m\) 的所有单位仍成立。取 \(1\le i\le\min(\lfloor m/2\rfloor,p-1)\)，得到多项式恒等式
\[
 U(2X)-2^r U(X)=-a 2^r X^r f(2)\quad\bmod p,
\]
因为点数超过 \(r+h\)。特别地，\(U\) 的 \(X^{r-1}\) 系数在 \(r\ge1\) 时为零。

对 \(i,p-i\in I\)，二项展开给出 \(f(p-i)=f(i)+1/i\bmod p\)。于是
\[
 i(U(-i)-(-1)^r U(i))=-a(-1)^r i^r\bmod p .
\]
点数至少 \(2|I|-p+1>r+h+1\)，故为多项式恒等式。但左边的 \(X^r\) 系数为零，右边非零。矛盾。

## 剩余系数

因此 \(v>-(p-1)\)，对 \(j\ge p-2\) 有 \(v_p(b_j)\ge j-p+2\ge0\)。对 \(1\le a\le\lfloor cn\rfloor\)，在 \(i=1,\ldots,p-1\) 上从 \(Q_a\) 中删去已整的高次项。余下次数小于 \(p-1\)，由插值得系数全整。因这些 \(a\) 生成全部单位群，剩余 \(b_j\) 也全整。代入 \(i=1\) 即证。
