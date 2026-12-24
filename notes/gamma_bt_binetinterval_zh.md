# 正性允许的实数区间

沿用[正矩公式](gamma_bt_binetmom_zh.md)。记 \(J(P)=P(1)+2P'(1)\)，\(B(\sum a_j u^j)=\sum a_jb_j\)。令
\[
 I_N=\{c\in\mathbb R:cJ(P)-B(P)\ge0
 \text{ 对每个在 }[0,1]\text{ 非负、次数至多 } N\text{ 的实多项式成立}\}.
\]
它是包含 \(\gamma\) 的闭区间，且两端到 \(\gamma\) 的距离均为
\[
 \asymp \frac1{N^4\log^2 N}\qquad(N\to\infty).
\]

## 密度与下界

设 \(\eta\) 的密度为 \(f\)，则 \(f(s)\asymp(1+s^2)^{-1}\)，且 \(s^2 f(s)\to1\) 当 \(|s|\to\infty\)。这是因为卷积积分可按 \(|y|\le|s|/2\) 与补集拆开，前者用支配收敛，后者用指数尾。换元 \(u=\tanh^2(s/2)\) 后，
\[
 \frac{d\nu}{du}=\frac{f(2\operatorname{arctanh}\sqrt u)}{8\sqrt u}
 \asymp \frac1{\sqrt u\log^2(e/(1-u))}.
\]
对非负 \(P\) 令 \(M=\max_{[0,1]}P\)。由 Markov 不等式 \(\max|P'|\le2N^2 M\)，有 \(|J(P)|\le(1+4N^2)M\)，且在一段长度 \(1/(4N^2)\) 的区间上 \(P\ge M/2\)。故
\[
 \int P\,d\nu\gg \frac{M}{N^2\log^2 N}.
\]
于是 \(c\) 在 \(\gamma\) 两侧距离不超过充分小常数乘 \(N^{-4}\log^{-2}N\) 时均满足正性。

## 两侧的有理证书

令 \(m=\lfloor N/3\rfloor\)，\(T_m\) 为第一类 Chebyshev 多项式。置
\[
 K_m(u)=\frac{1-T_m(2u-1)}{2m^2(1-u)},\qquad
 P_+=K_m^2,\qquad P_-=(1-u)K_m^3.
\]
由三角函数表达式，
\(0\le K_m\le\min(1,1/(m^2(1-u)))\)，\(K_m(1)=1\)，\(K_m'(1)=(m^2-1)/3\)。因此 \(J(P_+)\asymp m^2\)，\(J(P_-)=-2\)。由密度上界，
\[
 \int P_+\,d\nu\ll\frac1{m^2\log^2m},\qquad
 \int P_-\,d\nu\ll\frac1{m^4\log^2m}.
\]
事实上在 \(1-u\le1/m\) 用 \(\log(e/(1-u))\ge\log m\) 后于 \(m^{-2}\) 处分段。在 \(1-u>1/m\) 直接积分 \(u^{-1/2}(1-u)^{-2}\) 得 \(O(m)\)。故两侧都被有理数 \(B(P_\pm)/J(P_\pm)\) 限制在所述距离内。

所有有限阶正性条件仍允许一个有理数区间。二进反射对于有理参数全部成立，故将它加入同一有限阶检验仍不能排除这一区间。无理性需要证明这些收缩区间没有共同的有理点。
