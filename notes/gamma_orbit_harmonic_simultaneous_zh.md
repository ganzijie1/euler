# 幂的同时逼近与普通系数分母

取[高次留数估计](gamma_orbit_harmonic_connection_zh.md)的标量 \(f\)，令 \(P_0=Q\ne0\)，\(\deg Q\le n\)，并要求
\[
 Q f^i-P_i=O(T^{-h-1}),\quad 1\le i\le d .
\]
有 \(dh\le n+O_d(\log(n+2))\)。若各 \(P_i\) 均为整数值多项式，则对 \(0\le dh\le n\)，\(Q\) 普通系数公分母的最大值满足
\[
 \max\log\delta(Q)=\frac{n-dh}{d+1}\log n+O_d(n).
\]

## 微分矩阵

沿用前篇的 \(g=pf,G=T^p-T\) 及 \(r\equiv g'\pmod{p^b}\)，分母为首一的 \(D\)。先设 \(0\le h\le2n+1\)。取 \(s=-v(Q)\)，归一化 \(U_i=p^{s+i}P_i\)，则 \(v(U_0)=0\)。由 \(U_i=[U_0g^i]_{\ge0}\)，各列赋值至少 \(-dL\)，其中 \(L=2+\lceil\log_p(4n+2d+4)\rceil\)。取 \(b=2+(d+1)^2L\)。

置 \((\mathcal DU)_i=U_i'-irU_{i-1}\)，在 \(i=0\) 只求导。构造行 \(D^{2d}\mathcal D^jU,\ 0\le j\le d\)，其多项式行列式记为 \(\Delta\)。将向量识别为
\[
 \sum_{i=0}^d(-1)^i\binom di U_iY^{d-i}
\]
后，\(\mathcal D\) 对应 \(\partial_T+r\partial_Y\)。故前篇的微分行列式估计给出 \(v(\Delta)\le0\)。

若用 \(g'\) 替代 \(r\)，则 \(\mathcal D\) 作用于 \(U_0(1,g,\ldots,g^d)\) 时只对 \(U_0\) 求导。减去首列的 \(g^i\) 倍后，第 \(i>0\) 列在乘 \(D^{2d}\) 前的次数至多 \(-h-1\)。因此替换后的行列式次数至多 \(n-d(h+1)+2d(d+1)\deg D\)。原行列式与它的差逐项含一个 \(r-g'\) 或其导数的因子，其余至多 \(d+1\) 个来自 \(U\) 的因子各损失至多 \(dL\)，故差的系数赋值至少 1。得到
\[
 dh\le n+O_d(pL).
\]
取固定 \(p\) 即得消失阶估计，如前篇可先排除过大的 \(h\)。

## 整数值限制

对 \(s>0\)，模 \(p^b\) 后 \(p^{dL}U_i\) 均含 \(G^u\)，其中 \(u\ge s(p-1)/p-O_d(L)\)。因而 \(p^{(d+1)dL}\Delta\) 模 \(p^b\) 后至少含 \(G^{(d+1)\max(0,u-d)}\)。该行列式赋值至多 \((d+1)dL\)，模 \(p^{1+(d+1)dL}\) 的次数由上段控制，推出
\[
 (d+1)s(p-1)\le n-dh+O_d(pL).
\]
求和给出上界。

反向取 \(k=\lfloor(n-dh)/(d+1)\rfloor\)。用 \(n-k+1>d(h+k)\) 个系数解齐次方程得到本原整系数 \(A\)，次数至多 \(n-k\)，使各 \(Af^i\) 前 \(h+k\) 个负次系数消失。各多项式部分的分母可由 \(M=\operatorname{lcm}(1,\ldots,n+1)^{2d}\) 清除。令 \(Q=M\binom Tk A\)，相应分子也为整数值。因 \(\delta(Q)=k!/\gcd(k!,M)\)，得证。
