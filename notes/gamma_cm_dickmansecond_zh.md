# 反函数系数的第二位同余

对素数 \(p\ge5\)，\(q\ge1,\ 1\le d<p\)，有
\[
 (pq)!p^q a_{pq+d}\equiv
 d^q\left(1+pq+\frac{3p q(q-1)}{4d}\right)a_d\pmod{p^2}.
\]
沿用[反演公式](gamma_cm_dickmaninverse_zh.md)，写 \(s=d-1,\ n=pq+d,\ z=-n\)。以块大小 j 的权重 \(z/j\) 定义完全集合划分和 \(m_h(z)\)。去掉公共符号和阶乘因子后，需要计算
\[
 V=p^q\frac{(pq)!s!}{(pq+s)!}m_{pq+s}(z).
\]
模 \(p^2\) 只保留块大小的 p 赋值之和至少 \(q-1\) 的划分。大小含 \(p^2\) 的块至少浪费 \(p^2-2p> s+p\) 个位置，大小为 \(jp,\ j\ge3,\ p\nmid j\) 的块也至少浪费 \(2p\) 个位置。因此只有三类。

1. q 个 p 元块。贡献为 \(R_q z^q m_s(z)\)，其中 \(R_q=(pq)!/((p!)^q q!)\equiv1\bmod p^2\)。按每 p 个连续因子分组，余下乘积为 \(\prod_{i=0}^{q-1}\prod_{j=1}^{p-1}(1+ip/j)\)，用倒数之和模 p 为零即可。
2. \(q-1\) 个 p 元块，余下 \(p+s\) 元内不许有大小为 p 的块。对应贡献为 \(pq z^{q-1}B\bmod p^2\)，因为与第一类的计数因子之比为 \(q/\binom{p+s}{s}\equiv q\bmod p\)。这里 B 为余下的加权和。让前 p 个元素作循环置换，模 p 只剩固定划分。它们要么含这 p 个单点，要么这 p 个元素同在一个块中并至少带上一个其余元素。因此
\[
 B\equiv z^p m_s(z)+\sum_{i=1}^s\binom si\frac zi m_{s-i}(z)
 \equiv z(m_s(z)+m'_s(z))\pmod p.
\]
3. \(q-2\) 个 p 元块和一个 \(2p\) 元块。把第一类的两个块合并，计数因子之比为 \(q(q-1)/\binom{2p}p\)，再乘权重比 \(p/(2z)\)。贡献为 \(p q(q-1)z^{q-1}m_s(z)/4\bmod p^2\)。若 q 为 1 则此项为零。

合并时 \(m_s(-d-pq)=m_s(-d)-pq m_s'(-d)\bmod p^2\)，导数项抵消。由
\( (pq)!p^q a_n=(-1)^{pq+s}V/(n s!) \)
及 \(n^{q-1}=d^{q-1}(1+pq(q-1)/d)\bmod p^2\)，得到所列同余。

[精确检查](verify_gamma_cm_dickmansecond.py) 覆盖至 220 阶的 5283 组。最初漏算第三类时 \(p=5,n=11\) 就出现反例。

上述公式也允许[改变端点](gamma_cm_dickmansieve_zh.md)。在每个 \(p\nmid n,\ p\ge5\) 处再指定一位，右端只依赖早期值，步长至多再乘 \(\prod_{p\le n}p=\exp(O(n))\)。按同样方法，给每个 p 指定任意固定的额外位数，只要所有要求相容且总步长仍足够小，就仍有实端自由。
