# 变阶同余的最小范数

记 \(\rho_{N,s}(B,T)\) 为[带符号的最小范数](gamma_cm_harmonicnorm_zh.md)，额外要求前 s 阶导数在 1 处消失。对充分大的 N、整数 \(B\ne0,T\) 及 \(1\le s\le (N/32)^{1/3}\)，有绝对常数意义下的双边估计
\[
 \rho_{N,s}(B,T)\asymp |T-B\gamma|+
 |B|\frac{(s+1)^2\log N}{N^2}.
\]
下界由[统一代价](gamma_cm_harmonicflatcost_zh.md)给出。下面证明上界。

## 整系数条件

令 a 为不超过 \(N/16\) 的最大二次幂，\(r=\log_2 a,\ k=s+1\)。此处无需限制 a 落在 Pell 轨道附近。按[任意 B 的修正](gamma_cm_harmonicflat_zh.md)写
\[
 P=Bx^a+Q(x)-Q(x^2)+E(x),\qquad Q(1)=Br,
\]
其中 Q 的支撑在 \([a,8a]\)。固定文末所构造的整数 E。第 1 层系数为零，故
\[
 \int_0^1 |E|dx/x\le 2s\sum_{l=2}^s 2^l l! b^{-l-1}
 \ll s/b^3\ll k^2/a^2,\qquad b=\lfloor a/(s+2)\rfloor .
\]
这里相邻项之比至多 \(2k/b=o(1)\)。前文取得整数特解所需的不等式在此范围内仍然成立，特别地 \(\sqrt{2a+2s}>2s+2\)。可使用[统一取整](gamma_cm_harmonicround_zh.md)，故只须给出小范数的实解。

## 端点截断

取 \(m=\lfloor a/(10k)\rfloor,\ \delta=1/m^2,\ R=16\delta\)。令
\[
 J(x)=\frac{1-T_m(2x-1)}{2m^2(1-x)},\qquad
 C(x)=\sum_{i=2k}^{4k-1}\binom{4k-1}{i}J(x)^i(1-J(x))^{4k-1-i}.
\]
则 \(0\le C\le1\)，在 1 处 \(C=1+O((x-1)^{2k})\)，次数小于 a。因 \(J(x)\le\min(1,\delta/(1-x))\)，得
\[
 C(x)\le\min(1,(4\delta/(1-x))^{2k}).
\]
若在复圆盘 \(|x-1|\le R\) 上函数 H 解析且绝对值不超过 M，则令 \(V=x^a C[x^{-a}H]_{\le s}\)，截断点为 1。因 \(aR=o(1)\)，Cauchy 估计控制各系数为 \(O(MR^{-l})\)，故
\[
 V-H=O((x-1)^k),\qquad \int_0^1 |V|dx/x\ll M R .
\]
具体地，在 \(1-x\le R/2\) 处求几何级数。其余部分令 \(u=(1-x)/R\)，用 \(k\max(1,u^{k-1})(4u)^{-2k}\) 的积分在 \(u\ge1/2\) 上一致有界。

## 构造带端点条件的实解

取 \(K=2^v\) 为不超过 \(\min(1/R,a^2/(100\log a))\) 的最大二次幂。则 \(K>a\)，且 \(1/K\ll k^2\log a/a^2\)。先取
\[
 Q_0=-B\sum_{i=r}^{v-1} x^{2^i}.
\]
此时 \(Bx^a+(1-F_2)Q_0=Bx^K\)。用[余弦降次](gamma_cm_harmonicpositive_zh.md)在提出 \(x^a\) 后截断到 a 次，得到 \(Q_0+U\)。在实区间上有 \(|U(x)|\ll |B|a^{-10}x^a\)，且 \(U(1)=0\)。

在复圆盘 \(|x-1|\le R\) 上有 \(|U(x)|\ll |B|\log a\)。事实上 \(T_j(2x-1)\) 在 1 处的 Taylor 系数非负，故其模至多 \(T_j(1+2R)\le\exp(2j\sqrt R)\)。在 \(x^l\) 的余弦展开里，系数加权的该上界总和至多 \(2\cosh(\sqrt R)^{2l}\le2\exp(lR)\)，而 \(l\le K\)。提出的 \(x^a\) 也是一致有界的。

现在在该圆盘取
\[
 H(x)=Bv-U(x)+\sum_{i\ge1}
 \left[B(x^{K/2^i}-1)+E(x^{1/2^i})\right].
\]
所有幂均用 1 附近的解析分支。由 \(KR\le1\)，幂差的绝对值为 \(O(2^{-i})\)。又 \(|x^{g/2^i}-1|\ll gR2^{-i}\)，\(gb\le a\)，故每个 E 项的绝对值为 \(O(s^3 R^2 4^{-i})\)。所以 H 解析且有界于 \(O(|B|\log a)\)。

取上一节的 V，令 \(Q=Q_0+U+V\)。有 \(Q(1)=Br\)。在 1 附近，
\[
 (1-F_2)(H+U)=-B(x^K-1)-E(x),
\]
所以 \(P-B\) 在 1 至少有 k 重零。由积分估计，
\[
 \|P\|\ll |B|(1/K+R\log a)+k^2/a^2
 \ll |B|k^2\log a/a^2 .
\]

## 最后调节 T

在 Q 上加 \(x^a(1-x)^k\) 的实数倍不会改变指定导数。单位改变量的 T 增量为
\[
 \int_0^1 x^{2a}(1-x)(1-x^2)^{k-1}dx
 =\frac12\int_0^1\frac{y^{a-1/2}(1-y)^k}{1+\sqrt y}\,dy.
\]
它与 \(\int_0^1y^{a-1}(1-y)^kdy\) 一致可比，因为 \(\sqrt y\ge y\)，且增加一次幂后积分的比为 \(a/(a+k+1)\)。对应的范数代价至多为此积分的常数倍。由三角不等式，调至指定 T 的代价为 \(O(|T-B\gamma|+\|P\|)\)。再用统一取整即证。

