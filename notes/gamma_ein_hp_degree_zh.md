# 指定两个归一化整数时所需的最低次数

取[归一化构造](gamma_ein_hp_lift_zh.md)中的整数值多项式
\[
 T=\sum_{j=0}^d c_jR_j,\qquad
 R_j=\binom{t-n+j-1}j,\qquad c_j\in\mathbb Z .
\]
假设 \(A(T)=n!a,\ B(T)=n!b\)，其中 \(a,b\) 是不全为零的整数，且
\(\max(|a|,|b|,\max_j|c_j|)\le e^{Cn}\)。则
\[
 \boxed{d\ge 2n-O_C(n/\log n).}
\]
反方向，对每个固定的 \((a,b)\)，次数 \(2n\) 即可做到，系数为 \(O_{a,b}(n^3)\)。前文只写 \(|a-b\gamma|\le1\)，对固定 \(a,b\) 只需改变常数。

## 完整积分给出的分母限制

只须讨论 \(d\le 2n\)，设 \(l=\max(d,\lceil3n/2\rceil)\)，\(m=l-n\)。记 \(I\) 为[完整 Mellin 积分](gamma_ein_hp_mellin_zh.md)，\(Z=eI(T)-GB(T)\)。有
\[
 \frac{l!}{(n!)^2} Z\in\mathbb Z.
\]
证明先将 \(l!T\) 写成
\[
 l!T=\alpha+\beta t+\mathcal D S,\qquad
 \mathcal D S=(t-n)^2S(t+1)-tS(t).
\]
因 \(l!T\) 是整系数多项式，\(\mathcal D\) 作用于单项式得到次数加二的首一多项式，可以整系数逐次消去最高项。因此 \(\alpha,\beta\in\mathbb Z,\ S\in\mathbb Z[t]\)。移位算子在 \(I,B\) 上都取零。对 \(1,t\)，用 \(I(1)=(q_nG-s_n)/e\)，以及 \(I(t)=I((t-n)^2)=n^2(q_{n-1}G-s_{n-1})/e\)，得到
\[
 l!B=\alpha q_n+\beta n^2 q_{n-1},\qquad
 -l!Z=\alpha s_n+\beta n^2 s_{n-1}.
\]
前式是 \((n!)^2\) 的倍数，因为 \(l\ge n\) 且 \(B=n!b\)。又 \(q_n,n^2q_{n-1}\) 互素，两行构成的行列式绝对值为 \((n!)^2\)。故第二式也被 \((n!)^2\) 整除。

## 连接两个阶乘尺度

记 \(X=e,\ Y=e\operatorname{Ein}(1)\)。由[留数修正项](gamma_ein_factorial_tail_zh.md)及 \(|T(-r)|\le e^{Cn}2^{n+r}\)，
\[
 |Z+n!(bY-aX)|\le e^{O_C(n)}.
\]
两边乘 \(l!/(n!)^2\)，使用刚得到的整数性和 \(l!/n!=m!\binom ln\)，得
\[
 \operatorname{dist}\left(m!\binom ln(bY-aX),\mathbb Z\right)
 \le e^{O_C(n)}\frac{m!}{n!}.
\]
因 \(n/2\le m\le n\)，两个整数系数均至多为 \(e^{O_C(m)}\)，且不同时为零。[阶乘尾项分离定理](gamma_ein_factorial_tail_zh.md)给出左侧至少 \(e^{-O_C(n)}\)。所以 \(\log(n!/m!)=O_C(n)\)，从而 \(n-m=O_C(n/\log n)\)。这迫使充分大时 \(l=d\)，结论成立。

关键的消去是 \(G=Y-\gamma X\)。无论 \(\gamma\) 是否有理，两个坐标经过同样的消去，因此这个次数界还不能分辨有理方向是否造成零积分。

## 固定方向时可以少掉 \(n/\log n\) 量级的次数

取固定整数 \(a,b\)，不同时为零，令 \(r=2+\lfloor c n/\log n\rfloor\)，其中 \(c>0\) 固定。存在满足所需坐标的整数值多项式，次数至多 \(d=2n+2-r\)，系数满足 \(\max |c_j|\le \exp(O_{a,b,c}(n))\)。

先取 \(T_0(t)=\prod_{i=1}^n(i-t)\)。则 \(B(T_0)=n!\)，且 \(A(T_0)\in\mathbb Z\)，因为导数取整数值，调和数项仅在 0 留下 \(2n!H_n\)。以 \(\mathcal D 1\) 调整第一坐标，得到所需整数初解。再取
\[
 W_r(t)=(t)_r\binom{t-r}{n+1-r}^2,\qquad C_r=\left(\frac{n!}{(n+1-r)!}\right)^2 .
\]
这是次数 \(d\) 的整数值多项式。由 \(K(t)W_r(t)=C_r\Gamma(t+1-r)\)，有
\[
 B(W_r)=0,\quad A(W_r)=C_r\sum_{j=0}^{r-1}\frac{(-1)^j}{j!}\in\mathbb Z,\quad I(W_r)=C_r/e .
\]
整数性来自 \((r-1)!\mid n!/(n+1-r)!\)。以 \(\mathcal D1\) 消去第一坐标，不改变 \(I\)。由于 \(\log C_r=O_c(n)\)，调整完整积分的步长至多为指数级。

现在沿用[整数构造](gamma_ein_hp_lift_zh.md)，用 \(R_0,R_{n+1}\) 先取满足 \(B\) 且 \(I=n!(a-b\gamma)\) 的实向量，再选择最接近的整数步数。所需的 \(R_{n+1}\) 系数改变量至多为 \(O((n+1)C_r/n!)\)，最终 \(\mathcal D1\) 系数至多为 \(O(C_r+1)\)。用 \(\mathcal D(tR_j)\)，\(0\le j\le d-3\)，完成取整，得到所称指数高度。故在允许某一固定指数高度的条件下，\(2n\) 与可行次数之差恰能达到 \(n/\log n\) 量级。

## 次数与最小高度的统一公式

进一步，固定不全为零的整数 \(a,b\)，在 \(n\le d\le2n\) 范围内，记实现该归一化坐标的最小 \(\max |c_j|\) 为 \(M(n,d)\)。则
\[
 \log M(n,d)=(2n-d)\log n+O_{a,b}(n).
\]

下界用 \(l=d\)，\(m=d-n\)，包括 \(m=0\)。[阶乘尾项证明](gamma_ein_factorial_tail_zh.md)中，阶乘指标为 \(m\le n\) 时，系数高度仍可允许为 \(e^{Cn}\)，结论下界仍有 \(e^{-O_C(n)}\)。具体地，保持辅助次数为 \(\lceil K n/\log n\rceil\)，系统参数换为 \(m\)。所有最小公倍数、矩阵系数及余项上界仍成立。列独立性用到的第二个解的消失阶至多为辅助次数减 \(m\)，仍严格低于目标消失阶。故
\[
 e^{-O(n)}\le
 \operatorname{dist}\left((d-n)!\binom dn(bY-aX),\mathbb Z\right)
 \le M(n,d)e^{O(n)}(d-n)!/n!
\]
给出下界。

在 \(d\ge n+1\) 时令 \(r=2n+2-d\)，将上述 \(W_r\) 改为
\[
 \widehat W_r=r\binom tr\binom{t-r}{n+1-r}^2=W_r/(r-1)!.
\]
它仍是整数值多项式。由 \(((r-1)!)^2\mid C_r\) 知 \(A(\widehat W_r)\in\mathbb Z\)，故所用步长降为 \(C_r/(e(r-1)!)\)，其对数为 \((2n-d)\log n+O(n)\)，而 \(C_r/(r-1)!\le n!2^n\)。照前法在核中取整即可得到上界。这里即使 \(r\) 与 \(n\) 同阶也适用，\(v\) 的改变量至多为 \((n+1)2^n\)，最后的 \(\mathcal D1\) 调整高度至多为 \((1+C_r/(r-1)!)\exp(O(n))\)。

在 \(d=n\) 时，\(T_0=(-1)^n n!R_n\) 仍是整数初解的来源。其 \(A\) 坐标可能很大，不能直接用粗略高度估计。改用
\[
 W'=L(R_{n-1}+n(n+1) R_n),\qquad L=\operatorname{lcm}(1,\ldots,n).
\]
因 \(B(R_n)=(-1)^n,\ B(R_{n-1})=(-1)^{n-1}(n^2+n)\)，此时 \(B(W')=0\)。各 \(R_j\) 在整数点的导数乘 \(L\) 为整数（对 \((1+z)^t\) 关于 \(t\) 求导后比较系数即可），故 \(A(W')\) 为整数。又 \(I(W')>0\)，由正实积分逐项看出，且 \(I(W')\le n!\exp(O(n))\)，可将积分下限内的 \(1/x,1/x^2\) 因子以 1 控制。因而可沿此方向调整 \(I\)，并用 \(\mathcal D1\) 矫正 \(A\)。

在小实解中以 \(R_n-(-1)^n R_0/q_n\) 替代 \(R_{n+1}\)。其 \(I\) 坐标至少为 \(n! \exp(-O(n))\)，因为 \(I(R_n)=\int_1^\infty e^{-x}(x-1)^n dx/x\) 可限制到 \([n+1,n+2]\)，被减项的绝对值趋零。故相应系数至多为 \(\exp(O(n))\)，经留数界和 \(\mathcal D1\) 调整后，高度为 \(n!\exp(O(n))\) 以内。最后仍可沿相同整数核方向取整。

## 低于 \(n\) 次时的交错阶乘

对固定整数 \(a,b\) 且 \(b\ne0\)，同一个公式
\[
 \log M(n,d)=(2n-d)\log n+O_{a,b}(n)
\]
也适用于 \(2\le d<n\)。以下证明中 \(Z=eI-GB\) 为前述有理坐标。

先令 \(S_n=\sum_{i=0}^{n-1}(-1)^i i!\)。对 \(T_0=\prod_{i=1}^n(i-t)=(-1)^n n!R_n\)，有 \(B(T_0)=n!\)，\(Z(T_0)=-n! S_n\)。后者由积分 \((-1)^n e\int_0^\infty e^{-u}u^n/(1+u)\,du\) 的多项式除法得到。\(d!(T-bT_0)\) 有普通整数系数且 \(B=0\)，故由齐次行列式得到
\[
 \frac{d!}{(n!)^2}Z(T)\equiv-\frac{b\,d!}{n!} S_n\pmod{\mathbb Z}.
\]
令 \(l=n-d\)。按 \(i=l\) 拆分交错阶乘，得到
\[
 \frac{d!}{n!}S_n=\frac{1}{\binom nd}
 \left(\text{整数}+\frac{S_l}{l!}\right).
\]
当 \(l\) 大于仅依赖 \(b\) 的常数时，\(1/(2l)\le|S_l/l!|\le 2/l\)，且 \(|b S_l/l!|\le1/2\)。所以右侧乘 \(b\) 后到整数的距离至少为 \(|b|/(2l\binom nd)\)。这给出 \(|Z(T)|\ge(n!)^2 e^{-O(n)}/d!\)。

要确保该项压过 \(n!|bY-aX|\)，还需处理 \(l\) 缓慢增大的情况。保留未简化的下界，
\[
 |Z(T)|\ge n!\,|b S_l|,
\]
因 \(n!/(d!\binom nd)=l!\)。故只要 \(l\) 超过一个充分大的常数，就能用留数界得到 \(M(n,d)\ge(n!)^2 e^{-O(n)}/d!\)。有界 \(l\) 由单调性 \(M(n,d)\ge M(n,n)\) 处理。

上界先用 \(B(1),B(t)\) 互素取整数线性多项式满足 \(B=n!b\)，则 \(A\) 是整数，因为 \(A-2H_n B\) 为整数。用 \(\mathcal D1\) 调整 \(A\)。另取
\[
 W=L\left(B(R_{d-1}) R_d-B(R_d)R_{d-1}\right),
 \qquad L=\operatorname{lcm}(1,\ldots,n).
\]
其 \(B\) 为零且 \(A\) 是整数。由
\[
 B(R_j)=(-1)^j\frac{n!}{j!}\sum_{r=j}^n\frac{\binom nr}{(r-j)!},
\]
两项符号相反，\(I(R_j)>0\)，故 \(I(W)\ne0\)。又 \(|B(R_j)|\le(n!/j!) e^{O(n)}\)，\(I(R_j)\le n!\) 对 \(1\le j\le n\) 成立。于是可以把 \(I\) 调整到离 \(n!(a-b\gamma)\) 至多 \((n!)^2 e^{O(n)}/d!\) 的范围。

使用实系数行 \(R_0,R_1\) 匹配 \(B,I\)，因为 \(I(R_1)-B(R_1) I(R_0)/q_n\ge I(R_1)\ge n!e^{-O(n)}\)，而 \(|B(R_1)|/q_n\le n\)，系数高度至多 \((n!/d!)e^{O(n)}\)。再用 \(\mathcal D1\) 匹配 \(A\)，其系数由留数界至多为 \((n!)^2e^{O(n)}/d!\)。最后按前述整数核取整即得上界，\(d=2\) 时核维数为零，无须舍入。此处要求 \(b\ne0\)，纯有理坐标可直接用 \(-a n!\mathcal D1\) 实现。
