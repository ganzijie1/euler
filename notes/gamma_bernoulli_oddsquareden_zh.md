# 乘积逼近的分母下界

对[奇数节点乘积](gamma_bernoulli_oddsquare_zh.md)的每个充分大阶数，有
\[
 \log D_m\ge(6-o(1))m^{3/2}/\log m.
\]
因此该式清分母后误差的绝对值趋于无穷大。

## 最上面的乘积节点

令 \(b=a+2m=3m+O(1),\ H=\lfloor\sqrt m/\log m\rfloor\)。从最大节点往下编号，写 \(c_i=C_{m-i}\)，则乘积节点为
\[
 (b-2i)(b-2j)=b^2-2bh+4ij,\qquad h=i+j .
\]
在 \(0\le h\le H\) 时，节点在 \([b^2-2bh,b^2-2bh+h^2]\) 内，各区间互不相交。更高 \(h\) 的节点由 \((b-h)^2\) 控制，均位于这些区间之下。

在 \((b^2-2bH,b^2)\) 里除去这些小区间。余下每个素数 \(p\) 对应某个 \(0\le h<H\)，在它以上的节点正是 \(i+j\le h\) 的乘积。因 \(p>b^2/2\)，且没有节点等于 \(p\)，有
\[
 pA_m\equiv-T_h\bmod p,\qquad T_h=\sum_{i+j\le h}c_i c_j .
\]
这里 \(A_m\) 沿用乘积笔记中的有理数定义。

## 尾和非零及其大素因子

设 \(B=b+m,\ D=b-m-1\)。则
\[
 c_i=(-1)^i\binom{B-2i}{m-i}\binom{D-i}i,\qquad
 \left|\frac{c_{i+1}}{c_i}\right|=
 \frac{(m-i)(B-m-i)}{(B-2i)(B-2i-1)}
 \frac{(D-2i)(D-2i-1)}{(D-i)(i+1)} .
\]
对 \(i<H\)，该比至少为 \(c m/H\)，其中 \(c>0\) 固定。因此 \(i+j=h\) 这一层的绝对值和至少为上一层的 \(cm/H\) 倍，只需将上一层的每个 \(i\) 加一。层内同号，末层支配此前各层，故 \(T_h\ne0\)。

将每个比值右侧分母的乘积记为 \(Q\)，取遍 \(0\le i<H\)。则 \(Q c_i/c_0\) 全为整数，绝对值为 \(e^{O(H\log m)}\)。因 \(c_0=\binom Bm\)，所有考察的素数都大于 \(B\)，故其中能整除 \(T_h\) 的素数必整除非零整数 \(Q^2 T_h/c_0^2\)。全部 \(H\) 个尾和至多损失 \(O(H^2\log m)\) 的素数对数权重。

## 素数总量

用 [Huxley 短区间素数定理](https://www.math.princeton.edu/events/primes-and-other-interesting-sequences-short-intervals-2020-05-27t170000)，长度 \(2bH\) 超过 \((b^2)^{7/12+\epsilon}\) 对某个固定 \(\epsilon>0\) 成立，故总素数对数权重为 \((1+o(1))2bH\)。被除去的小区间至多损失 \(O(H^3\log m)=o(mH)\)。余下除去尾和损失，每个素数都整除最简分母。这就给出下界。
