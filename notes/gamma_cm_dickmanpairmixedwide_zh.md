# 全范围的实误差与同余限制

[三列构造](gamma_cm_dickmanpairmixednecessary_zh.md)中的上限 \(\sigma<1\) 可以去掉。相应地，[同时逼近公式](gamma_cm_dickmanpairmixeddual_zh.md)最后一节的 \(\lambda\) 可取任意固定非负实数。

## 超过模数的高度

对 \(\tau>1\)，取 \(J=\lceil\tau N\rceil,\ B=J-N,\ k=3J-N-\lceil N/\sqrt{\log N}\rceil\)。沿用原构造的 q,t，再令
\[
 p=[q\widehat F]_{\ge0}+s,\qquad \deg s\le B .
\]
三个自由多项式都采用阶乘基。仅要求 \(L_x(q,p,t)\) 在 0 至少消失 k 阶。未知数有 \(2(J+1)+B+1\) 个，仍可取高度 \(\exp(o(N\log N))\) 的非零整数解。

若 \(q=0\)，则 \(p=s\)。对 \(J+2\le l<k\) 取 \(e^{-x}s\) 的第 l 次系数乘 \((-1)^l l!\)，得到次数至多 B 的 l 的多项式。零点超过 B 个，所以 \(s=0\)，进而 \(t=0\)，矛盾。

形式余项次数至多 B，迭代两次后至多 \(B+2\)。于是非零三行行列式次数至多 \(2J+B+2\)，在 1 处的重数仍是 \(o(N)\)。乘 \(J!\) 后，在 \(s\) 中各项带有 \(J!/j!\) 因子，\(j\le B\)，故均能被 \(N!\) 整除。负次项已有 \(J!\) 因子。形式余项的迭代只涉及 \(\theta-x\)，保留整除性。由原法得到三个独立整数行，满足
\[
 v\equiv T_N u\bmod N!,\quad
 \|(u,v,w)\|_\infty\le (N!)^{\tau+o(1)},\quad
 |w+e^{-1}v-(\operatorname{Ein}(1)-a)u|\le (N!)^{1-2\tau+o(1)}.
\]
此处 a 为任意固定有理数。于是原来的行列式和对偶比较均适用，包括 \(\sigma=1\) 或 \(\lambda=1\) 时取略大的 \(\tau\)。

## 同时逼近结论

若 \(\gamma\) 有理，设 \(D=N!\)，则对任何固定 \(\lambda\ge0\)，
\[
 \min_{1\le l\le D^{1+\lambda}}\max\left(
 \left\|\frac{le}{D}\right\|,\left\|\frac{l}{D}
 \int_0^\infty\frac{x^N e^{-x}}{1+x}\,dx\right\|\right)
 =D^{-(1+\lambda)/2+o(1)} .
\]
这里 \(\|\cdot\|\) 表示到最近整数距离。若将积分换为
\((-1)^N(e(\operatorname{Ein}(1)-a)-T_N)\)，对任意固定有理数 a 此公式无条件成立。
