# 单位根迹消去与奇素数处的整除下界

沿用[奇素数主极点](gamma_gregory_ptrace_zh.md)的记号。在 \(X/2<n\le X\)，取 \(h=\lceil\log_2 X\rceil\)。对 \(10^4h\le p\le X^{1/3}\) 的素数，至多除去 \(O(p^3)\) 个 n，就有
\[
 v_p(T_n)\le-\lfloor n/(p-1)\rfloor+O((p+h)h).
\]
因此当 \(S\in\mathbb Z,\ d\le n,\ (Y-1)^d\mid YC(Y)-L\) 时，非例外下标必有
\[
 v_p(L)\ge d/(p-1)-O((p+h)h).
\]
更小的奇素数沿用前文界。

## 同余类内的极点

设 \(e=p-1,\ n\equiv r\bmod e,\ 0\le r<e\)，将主极点式的参数改成
\(H_0=1000ph,\ J=eH_0\)。按模 p 分盘，选择 \(0\le a<ep\) 满足 \(a\equiv r\bmod e\)，令 \(x=a+pw\)。对每个 j 考虑
\[
 f_j(w)=\sum_\zeta \lambda^{j-r}u^{(a-r)/e}
       \exp(pw\log(u)/e).
\]
在 \(|w|_p\le p^{1/2}\) 上收敛，Gauss 赋值至少为 \(-1\)。对于 \(j\equiv a\bmod p\)，写 \(w_j=(j-a)/p\)。取唯一的 \(v\equiv1\bmod\lambda\) 满足 \(v^e=u\)。则 \(\theta_\zeta=\lambda v\) 遍历 \(Z^e=-p\) 的所有根，因为互比约化后恰给出全部非零剩余类。

因为 \(j-a\) 被 p 整除，\(\exp((j-a)\log v)=v^{j-a}\)，从而
\[
 f_j(w_j)=\sum_\zeta\theta_\zeta^{j-r}
 =\begin{cases}e(-p)^{(j-r)/e}&j\equiv r\bmod e,\\0&\text{其他}.\end{cases}
\]
所以盘上需要清除的极点只有 \(j=a+\ell ep,\ 0\le j<J\)，共 \(H_0/p=1000h\) 个。令 D 为这些 \(w-w_j\) 的乘积，R 为 D 乘以 \(F(a+pw)\)。在半径 \(p^{1/2}\) 的盘上，R 的 Gauss 赋值至少 \(-2-500h\)。这是因为同类项的分母是 \(p(w-w_j)\)，可消去时除去一次线性因子只会提高 Gauss 赋值，非同类项分母是单位。在 \(w=0\) 处
\[
 v_p(R(0))=(a-r)/e-1+v_p((1000h-1)!)\le p+1000h/e .
\]
故单位盘上最低赋值最后出现的次数至多 \(2(p+1000h/e+2+500h)\)。对 \(p\ge10^4h\)，它至多 \(3p\)。按前文的截断多项式计根论证（截到 \(4H_0\) 次），若 \(v_p(F(n))\ge H_0-h-2\)，就有一根与对应 w 的距离赋值至少 \(h+1\)。于是例外总数至多 \(3ep^2\)。

## 加总

设 \(X/2<n\le X\)，则除去 \(o(X)\) 个下标以外，对所有 \(X^\epsilon\le d\le n\) 及 \(d\le M\le A d\) 一致有
\[
 S\in\mathbb Z\quad\Longrightarrow\quad
 \log|L|\ge\frac12d\log d+d\log\min(X^{1/3},\sqrt d)-O_{A,\epsilon}(d\log\log X)
\]
其中 \(L\ne0\)，要求逐素数消对数和上述矩条件。

令 \(Y=X^{1/3}/h\)。每个 n 的坏素数指 \(10^4h\le p\le Y\) 中该 n 属于所述例外的素数。坏素数的 \(\sum(\log p)/(p-1)\) 在 n 上的平均为 \(O(Y^3/X)=o(1)\)，所以除去 \(o(X)\) 个下标后总和至多为 1。令 \(Z=\min(Y,\sqrt d/h)\)，对区间 \([10^4h,Z]\) 的好素数加总下界，误差为 \(O(h Z^2)=O(d)\)，主项至少为 \(d\log Z-O(d\log h)\)。再由[周期差分](gamma_ein_scale_powers_zh.md)加上 \(\sqrt M<p\le d\) 的贡献，得到结论。

若同时要求[绝对余项](gamma_ein_scale_gregory_zh.md)有界，且 \(M/d\to C>1\)，则对上述非例外长度，设 \(\beta=\liminf\log N/\log d\)，有
\[
 (C-1)(\beta-1)\ge \tfrac12+\min(\beta/3,1/2).
\]
沿逼近有限下极限的子列可取固定 \(\epsilon>0\)。尤其 \(C=2\) 时必须 \(\beta\ge2\)。

## 保留线性误差

上面的加总还可改进。对 \(p\ge10^4 h\) 单独使用
\(h_p=\lceil\log_p X\rceil\)
代替 h，特别 \(H_0=1000ph_p\)。所有需要 h 的地方只用到 \(v_p(k)\le h_p\) 对 \(k\le X\) 成立，以及不同 n 之差的赋值小于 \(h_p+1\)。因此例外数不变，损失降为 \(O(ph_p)\)。

对 \(3\le p<10^4h\) 用[初步界](gamma_gregory_ptrace_zh.md)，剔除各自例外集合的并，总共只去掉 \(O(h^8)\) 个 n。所有这些小奇素数的总损失至多 \(O(h^5)\)，为 \(o(d)\)。素数 2 整体略去只损失 \(O(d)\)。

若 \(X^\epsilon\le d\le X^{3/5}\)，则充分大时 \(\sqrt d\le Y\)。取 \(Z=\sqrt d\)，余下的总损失为
\[
 \ll \sum_{p\le Z} p h_p\log p
 \ll \log X\cdot Z^2/\log Z\ll_\epsilon d.
\]
因此在同一个密度一的集合上，
\[
 \boxed{\log |L|\ge d\log d-O_{A,\epsilon}(d).}
\]
这里仍要求 \(d\le M\le Ad\)、逐素数消对数、矩条件和 S 整性。小素数部分独立于 M，大素数部分使用 \(\sqrt M<p\le d\)。

现在令 \(M=2d\)，I 有界。上一节已得 \(\liminf\log N/\log d\ge2\)。当 \(N\ge d^2\) 时无需估计，否则充分大时 \(X^{1/3}\le d\le X^{3/5}\)。把新下界代入[正交投影](gamma_ein_scale_gregory_zh.md)即得
\[
 d\log d-O(d)\le(d+1)\log(e(N+1)/d)+O(\log N),
 \qquad N\gg d^2.
\]
以上结论仍允许密度为零的例外长度。
