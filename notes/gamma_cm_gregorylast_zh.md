# 素数长度下只留下一个整数余数

沿用[末端构造](gamma_cm_gregoryterminal_zh.md)，令 \(N=p\) 为充分大的奇素数，\(n=p-1\)。以下允许后段修正引入对数项，直接控制 \(S\) 的增量。

## 后段相邻比

对 \(2\le r<n,\ d=n-r\) 有
\[
 b_r\mid r(r-1)\operatorname{lcm}(1,\ldots,\lfloor d/2\rfloor+1).
\]
由[原整除式](gamma_cm_gregoryradix_zh.md)，只需处理 \(\lfloor d/2\rfloor+1<q\le d+1\) 的素数，且 \(q\nmid r\)。此时 \(q^2>d+1\)，\(q-1\le d<2(q-1)\)。若 \(q\mid b_r\)，在
\(\sum_{j=0}^d T_{r+j}/(j+1)=1/r\)
中，乘 \(D_{r+1}\) 后，唯一能抵消首项分母 \(q\) 的是 \(j=q-1\)，故 \(D_{r+1}T_{r+q-1}\) 为 \(q\) 进单位。

令 \(i\) 为不超过 \(n\) 的最大 \(q\) 倍数。因 \(q\nmid r\) 有 \(i>r\)。又 \(n+1=p\) 为素数且 \(q<p\)，故 \(n-i\le q-2\)。因此 \(v_q(T_i)=-v_q(i)<0\)。若 \(i<r+q-1\)，则 \(T_{r+q-1}\) 在 \(q\) 处整，矛盾。若 \(i>r+q-1\)，则 \(T_{i-q+1}\) 的赋值恰为 \(-1-v_q(i)\)，因 \(i\) 为唯一能贡献此层的下标。然而 \(T_{r+q-1}\) 的赋值至少为 \(-v_q(i)\)，仍矛盾。仅剩 \(i=r+q-1\)，给出 \(q\mid r-1\)。

## 控制最后一步之前的全部误差

设 \(J=\lceil\sqrt p\log^2p\rceil\)，
\[
 B_p=(b_0/p)\prod_{r=1}^J\gcd(1-2^r,b_r).
\]
由[素数长度公式](gamma_cm_gregoryprime_zh.md)，\(p\nmid D_1,\ v_p(b_0)=1\)，因此 \(p\nmid B_p\)。由末端构造知 \(\log B_p=o(p)\)。任选 \(1\le k\le p^3\)，用该构造的初始项先乘 \(k\)，在前 \(J\) 步后即有 \(L=pkB_p\)，仍有指数小误差，且 \(S\) 分母整除 \(D_{J+1}\)。

对 \(J<r\le n-2\)，用 \(E=X^a(1-X)^r\)，即 \(C=X^{a-1}(1-X)^r\)，取 \(a=\lfloor d/2\rfloor\)。每行取 \(0\le c_r<b_r\) 的修正，保持参数 \(L\)，最后使截断值 \(S_*\) 分母整除
\[
 D_{n-1}=2(p-1)(p-2)=:M,\qquad T_{n-1}=p/M .
\]
所有 \(C\) 次数至多 \(p-2\)。证明
\[
 |L\gamma+S_*|\le p^{3-2\log2+o(1)} / p.
\]
在 \(d\ge\log^3p\) 的范围沿用前文相邻比估计和两个积分的绝对值界，总代价比任一固定负幂小。余下 \(2\le d<\log^3p\)，每个单位修正中对数项绝对值至多 \(\mathrm B(a,r)\)，割线积分至多
\[
 \frac1{2p}\max_{0\le t\le1} t^{d-a}(1-t)^{a-1}
 \ll 2^{-d}/p .
\]
这里用 \(t^p C(1-1/t)/t^2=\pm t^{d-a}(1-t)^{a-1}\)。对数项也满足同一量级，因为 \(\mathrm B(a,r)\le (a-1)!/r^a\)，且 \(r\sim p\)。由两条整除式及最小公倍数的渐近，
\[
 b_r 2^{-d}\ \le\
 \min\{p\exp((1-\log2+o(1))d),\
 p^2\exp((1/2-\log2+o(1))d)\}
 \le p^{3-2\log2+o(1)}.
\]
最大值在 \(d\sim2\log p\) 附近，有界 \(d\) 直接取第一条的常数倍。加总即得结论。

## 余数

取平衡代表
\[
 c\equiv-(M S_*)p^{-1}\pmod M,\qquad -M/2<c\le M/2 .
\]
加上 \(cT_{n-1}\) 即得整数 \(S\)。仍有 \(c_p=0\)（这里指 \(X^{p-1}\) 的系数），故 \(S\equiv L/p\bmod p\)。设 \(\ell=k B_p\)，得到
\[
 \left\|\ell(\gamma+1/p)-c/M\right\|_{\mathbb R/\mathbb Z}
 \le p^{1-2\log2+o(1)} .
\]
符号由 \(S=S_*+cp/M\) 决定。故若 \(\gamma=a/b\)，平移后的余数 \(c/M-\ell/p\) 必须在统一误差内落在分母为 \(b\) 的有理网格附近。要得到无理性，还需不依赖 \(\gamma\) 数值的余数分布估计。
