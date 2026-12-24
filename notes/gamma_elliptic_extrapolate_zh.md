# 多层调和数的消去精度和约分代价

取固定素数 \(p\ge5\)，用[调和端点](gamma_elliptic_harmonic_zh.md)的 \(A_r,t_r\)，令 \(E\) 将 \(r\) 增加 1。对 \(s\ge1\) 置
\[
 P_s(X)=\prod_{j=1}^s\frac{p^{2j}X-1}{p^{2j}-1},
 \quad b=t_r+P_s'(1),\quad
 C_{r,s}=(1+b-bE)P_s(E)A_r .
\]
令 \(N=p^r,\ X=Np^{s+1}\)。当 \(r\to\infty,\ 1\le s=o(N)\) 时，有
\[
 \begin{aligned}
 C_{r,s}-\gamma&\sim
 \frac{2(p^{2s+2}-p)}{p-1}
 (1+b-bp^{-2s-2})
 \frac{(2s+1)!\zeta(2s+2)}{(2\pi)^{2s+2}}
 N^{-2s-2}p^{-s(s+1)},\\
 v_p(C_{r,s})&\ge 2r+1,\qquad
 \log\operatorname{den}(C_{r,s})\sim X.
 \end{aligned}
\]

## 实端

因为 \(P_s(1)=1\)，\(P_s(E)\) 将 \(t_r\log p+\gamma\) 送到 \(b\log p+\gamma\)。再做一次差分恰好消去对数。用 digamma 函数的 Binet 积分，
\[
 H_{N-1}-\log N-\gamma+1/(2N)
 =-2\int_0^\infty\frac{u\,du}{(e^{2\pi u}-1)(N^2+u^2)}.
\]
对固定 \(u\) 由逐次作差得
\[
 P_s(E)(N^2+u^2)^{-1}
 =\frac{u^{2s}}{\prod_{j=0}^s(p^{2j}N^2+u^2)} .
\]
在积分中以 \(p^{2j}N^2\) 代替各分母，造成的相对误差至多 \(O_p((s+1)^2/N^2)\)。这是因为 \(1-\prod(1+x_j)^{-1}\le\sum x_j\) 对非负项成立，且相邻偶次矩之比为 \(O((s+1)^2)\)。这里用几何级数逐项积分得到
\[
 \int_0^\infty u^{2s+1}/(e^{2\pi u}-1)\,du
 =(2s+1)!\zeta(2s+2)/(2\pi)^{2s+2}.
\]
对 \(N/p,N,pN\) 各用一次，代入 \(A_r\) 和最后的差分即可得到所述等价式。两次减法的主项比均一致小于 1，因而不放大相对误差。局部赋值由全部权重在 \(p\) 处整立即得到。

## 分母下界

所有有理权重的公共分母和清分母后高度的对数均为 \(O_p(s^2+\log(r+2))\)，故上界为 \(X+o(X)\)。固定 \(0<\epsilon<1\)，看 \(\epsilon X<q<X\) 中的素数。置 \(m=\lfloor X/q\rfloor,\ L(k)=\sum_{1\le i\le k,\ p\nmid i}1/i\)，记
\[
 D_s(Y)=\prod_{j=1}^s(1-p^{-2j}Y)=\sum d_jY^j,\quad
 F_s(m)=\sum_{j=0}^s d_j L(\lfloor m/p^j\rfloor).
\]
对不整除权重分母的 \(q\)，与调和端点相同的约化给出
\[
 qC_{r,s}\equiv
 \frac{p}{(p-1)D_s(1)}
 \big[F_s(\lfloor m/p\rfloor)-b(F_s(m)-F_s(\lfloor m/p\rfloor))\big]\pmod q.
\]
这里 \(X\) 的素因子只有 \(p\)，故取整没有端点误差。

对每个 \(m\ge1\) 有 \(L(m)-L(\lfloor m/p\rfloor)\ge 1/2\)。当 \(m<p\) 显然，否则区间内至少有 \(m-2\lfloor m/p\rfloor\) 个单位，每项至少 \(1/m\)。上界为 \(1+\log p\)，可用整数区间 \((m/p,m]\) 的调和和估计。而
\[
 \sum_{j\ge1}|d_j|\le\exp(1/(p^2-1))-1 .
\]
后者乘 \(1+\log p\) 在 \(p\ge5\) 时小于 \(1/4\)。故 \(F_s(m)-F_s(\lfloor m/p\rfloor)\ge1/4\)。对固定 \(\epsilon\)，\(m\) 有界且 \(b\to\infty\)，因此括号中的数最终均非零。每个这样的有理数的分子和分母对数至多 \(O_{p,\epsilon}(s^2+\log(r+2))\)。删去整除其中任何一个的素数，总共仅损失 \(o(X)\) 的对数质量。其余素数全部整除约分后的分母，用素数定理并令 \(\epsilon\downarrow0\) 得证。

因此在这个外推族中，误差的负对数至多为 \(O_p((s+1)(r+s))\)，分母的对数仍有 \(p^{r+s+1}\) 量级。
