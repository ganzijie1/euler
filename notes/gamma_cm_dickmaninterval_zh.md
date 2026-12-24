# 只要求区间非负的整系数证书

设 s 是固定非负整数，\(r=s+1\)。采用[端点舍入](gamma_cm_dickmanjetround_zh.md)的 A、B、\(\mathcal L\)，取整数 a、b，令 \(\delta=a-b\gamma\)。要求次数不超过 n 的整数多项式 U 满足
\[
 A(U)=a,\quad B(U)=b,\quad P=\mathcal LU\ge0\text{ 在 }[0,1],\quad
 \operatorname{ord}_1P=s.
\]
必要条件为
\[
 s!\mid b,\qquad \delta\gg_s n^{-2r}\log n .
\]
反向对任意固定 D，若 \(|b|\le n^D,\ s!\mid b,\ \delta\ge C_s n^{-2r}\log n\)，则充分大 n 时存在上述证书，且 P 在开区间严格为正。

## 下界

整除条件如前。写 \(h=1-t,\ P=h^s Q\)，有 \(Q(1)\ge1\)。若 \(\max Q\ge\log n\)，由 Markov 不等式，在长度 \(\gg n^{-2}\) 的一段有 \(Q\gg\log n\)。因权重 w 有正下界，积分至少 \(\gg_s n^{-2r}\log n\)。否则考察 \(t^n Q\)，它在 1 的值仍至少 1，最大点距 1 不超过 \(2\log n/n\)。再用 Markov 不等式取得长度 \(\gg n^{-2}\) 的一段，其上 \(Q\gg1\) 且 \(w\gg\log n\)。结合[正积分公式](gamma_cm_dickmanround_zh.md)可得相同结论。

## 端点附近的多项式

取 \(k=2r+2,\ J=k+2r+5\)。定义 \(g=t^k(2-t)^M\)，固定 M 足够大，使
\[
 -\mathcal Lg=g(1-(k+1)t+Mt^2/(2-t))\gg_s t^k.
\]
令 \(m=\lfloor n/(4J+20)\rfloor,\ \epsilon=m^{-2}\)。取 Chebyshev 多项式
\[
 W(h)=\frac{\epsilon}{h+\epsilon}
 \frac{T_m(1+2\epsilon)-T_m(1-2h)}{T_m(1+2\epsilon)-1}.
\]
分子在 \(-\epsilon\) 消失，故 W 是多项式。\(W(0)=1\)，且在单位区间 \(W\asymp(1+n^2h)^{-1}\)，用 \(T_m(1+2/m^2)\to\cosh 2\) 即得。

对 \(r\le j\le J\)，取
\[
 Z_j(t)=-j g(t)\int_t^1(1-x)^{j-1}W(1-x)^{J+2}\,dx .
\]
次数小于 n。它在 1 的首项是 \(-h^j\)，且 \(\mathcal LZ_j\ge0\)，因为两项分别是 \(-\mathcal Lg\) 乘正积分及 \(jt^2g h^{j-1}W^{J+2}\)。因此
\[
 B(Z_j)=0,\qquad A(Z_j)=O_s(n^{-2j}\log n).
\]
积分部分一致为 \(O_s(n^{-2j})\)，第二项在权重 \(w=O(1+|\log h|)\) 下以 \(n^2h\) 换元得到界。
## 整数端点及精确调节

先取实多项式 V 逼近 \(bU_*\)，左端至 \(J\) 阶、右端至 \(J\) 阶完全吻合，且 \(A(V)=b\gamma\)。如[光滑逼近](gamma_cm_dickmanbern_zh.md)，用次数小于 \(n/2\) 即可使任一固定阶导数误差小于任一预先指定的负幂。端点条件可用 Hermite 插值修正，A 用 \(t^{J+1}h^{J+1}\) 修正。特别可令
\[
 |\mathcal LV|\le n^{-2r-2}t^k h^r .
\]

先加上 \(n^{-2r}Y,\ Y=-g h^{r+1}\)，有 \(\mathcal LY\gg_s t^k h^r\)。再加 \((\lambda/r)Z_r\)，其中 \(\lambda\) 是[端点同余](gamma_cm_dickmanjetround_zh.md)中的最小正代表。这样 1 处至 r 阶的系数整，且 P 在右端第 s 阶的系数恰为 \(\lambda\)。依次加上 \(Z_{r+1},\dots,Z_J\) 的 \([0,1)\) 倍，将 1 处直至 J 阶系数向下调到整数。

左端已有 k 阶零点。对 \(j=k,\ldots,J\) 加上 \(-t^j h^{n-j}\) 的 \([0,1)\) 倍，将左端相应系数向下调到整数。此项的像为
\[
 t^j h^{n-j-1}(h^2-jth+(n-j)t^2)\ge0
\]
对充分大 n 成立。其 A 值为 \(O_s(n^{-j-1})\)，且右端条件不变。记所得实多项式为 \(V_1\)，则
\[
 0<A(V_1)-b\gamma=O_s(n^{-2r}\log n),\qquad
 \mathcal LV_1\gg_s n^{-2r}t^k h^r .
\]
若 a 满足所列下界，继续添加 \(-t^{J+1}(2-t)^{M'}h^{J+1}\) 的非负实倍数使 A 恰为 a。固定 \(M'\) 充分大后，此项的像非负且 A 严格为正。端点整数系数均保留。

## 舍入

用[相邻向量舍入](gamma_cm_dickmanjetround_zh.md)，固定两端直至 J 阶的整数系数及 A。整数特解的构造同前，只需同时模 \(t^{J+1},h^{J+1}\) 插值。舍入增量形如
\(\sum_{i=J+1}^{n-J-1}e_i t^i h^{n-i}\)，其中 \(|e_i|\le n+1\)。其像除以 \(t^k h^r\) 后逐项至多为常数乘
\[
 n^2 t^{i-k}h^{n-i-1-r}.
\]
在左侧三分之一取出最小 t 幂再用几何级数，得到和为 \(O_s(n^{2-(J+1-k)})\)。右边同理为 \(O_s(n^{2-(J-r)})\)，中间指数小。三者均为 \(o(n^{-2r})\)。于是正性、消失阶和两个矩均保留。
