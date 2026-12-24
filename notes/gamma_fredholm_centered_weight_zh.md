# 对称乘积的分圆权重与局部对数

沿用[统一缩放](gamma_fredholm_centered_scale_zh.md)的 \(B=D'\)，令 \(q=p^e\le 2n<pq,\ p\ge5,\ n=aq+b,\ 0\le b<q\)。令 \(p^h\Vert B,\ C=B/p^h>n\)。按[分圆权重](gamma_polynomial_cm_zh.md)取 \(u_p\) 的 \(p\) 分量为 2，其余分量为 1。令
\[
 W(u)=\sum_{j=1}^n Bw_j\big(\{-uj/B\}-\{uj/B\}\big),\qquad Z_p=W(1)-W(u_p).
\]
则
\[
 Z_p\equiv
 \begin{cases}
 1,&h>e,\\
 0,&h=e,\ 2b<q,\\
 C/(2a+1),&h=e,\ 2b>q
 \end{cases}\pmod p.
\]
当 \(n<p<2n,\ h=e=1\) 时，局部模型对数为 \(0\bmod p\)，而权重差为 \(C\bmod p\)，是单位。[此前的联合取值](gamma_polynomial_joint_zh.md)要求每个指数与节点之积为整数。这里仅指数为整数，故不受该同余约束。

## 化到一个插值多项式

取 \(tC\equiv1\bmod p^h\)，则 \(u_p\) 在模 \(B\) 下为 \(1+Ct\)。因为 \(j<C\)，\(\{u_p j/B\}=j/B+\{tj/p^h\}\)。故
\[
 Z_p=Ct-BP'(0),
\]
其中 \(P\) 是在 \(-n,\ldots,n\) 对奇函数 \(s(x)=\operatorname{sgn}(x)\lfloor t|x|/p^h\rfloor\) 的插值多项式。由[最小公分母](gamma_fredholm_centered_zh.md)知 \(qP'(0)\in\mathbb Z_p\)，证明了 \(h>e\) 的情形。

## 粗网格上的降次

以下 \(h=e\)。从 \(-n\) 开始作 Newton 展开。对整数 \(X\)，有
\[
 \binom{qX+n}{qk+r}\equiv\binom{X+a}{k}\binom br\pmod p,\qquad 0\le r<q.
\]
这是 \((1+T)^{q(X+a)+b}\equiv(1+T^q)^{X+a}(1+T)^b\) 的系数恒等式。同时有形式导数的同余
\[
 q\left.\frac{d}{dx}\binom{x+n}{qk+r}\right|_{x=0}
 \equiv\binom br\left.\frac{d}{dX}\binom{X+a}{k}\right|_{X=0}\pmod p,
\]
因为 Vandermonde 求导后只有分母为 \(q\) 倍数的项保留，且 \(qk+r<pq\)。故 \(P(qX)\) 在整数点的值以及原点的一次导数，模 \(p\) 都由同一个次数至多 \(\lfloor2n/q\rfloor<p\) 的多项式 \(R(X)\) 给出。对 \(-a\le k\le a\) 有 \(R(k)=tk\)。

若 \(2b<q\)，次数至多 \(2a\)，故 \(R=tX\)（此时 \(a\ge1\)）。若 \(2b>q\)，则
\[
 R(X)=tX+c\prod_{i=-a}^a(X-i).
\]
对 \(a\ge1\)，取 \(2a+1\) 阶差分。由于 \(2b-q<b\)，最高项的系数满足
\[
 (2a+1)!\,c\equiv
 \sum_{r=0}^{2b-q}\binom br
 \Delta^r\Delta_q^{2a+1}s(-n),
\]
其中 \(\Delta_q s(x)=s(x+q)-s(x)\)，且模 \(p\) 时 \(\Delta^q=\Delta_q\)。在 \(0\le j\le2b-q\) 时，从 \(-n+j\) 开始以步长 \(q\) 前进，第一差分等于 \(t\)，只有第 \(a\) 个位置（从零计）为 \(t-1\)。因此 \(\Delta_q^{2a+1}s(-n+j)=-(-1)^a\binom{2a}a\)，常数与 \(j\) 无关。只余 \(r=0\)，故
\[
 R'(0)=t+c(-1)^a(a!)^2=t-1/(2a+1).
\]
若 \(a=0\)，同样的计算直接给出一次项系数 \(t-1\)。代回 \(Z_p=C(t-R'(0))\) 即得。
