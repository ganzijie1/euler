# 将剩余分母限制在末端

沿用[相邻分母比](gamma_cm_gregoryradix_zh.md)。对于充分大的 \(N\)，令
\[
 J=\lceil\sqrt N\log^2 N\rceil,\qquad d_0=\lceil\log^3 N\rceil .
\]
存在显式正整数 \(L=\exp(o(N))\) 和有理数 \(S\)，满足
\[
 \operatorname{den}(S)\mid D_{n-d_0},\qquad
 0<L\gamma+S\le e^{-c d_0}.
\]
这个结论同时给出一套逐位递推，但单看逼近精度还不足以排除有理性。

## 最初的修正

取 \(b=2^h\) 在 \(N/8\) 到 \(N/4\) 之间，以 \(E=XC(X)=(h+1)X^b-hX^{2b}\) 起步。对数消失，\(L=1\)，乘以 \(b_0\) 后截断和分母整除 \(D_1\)。

对 \(1\le r\le J\) 用 \(U_r=H_r(X)-H_r(X^2),\ H_r=X^a(1-X)^r,\ a=\lfloor N/3\rfloor\)。把旧式乘 \(\gcd(1-2^r,b_r)\) 后按相邻比选取 \(0\le c<b_r\) 倍 \(U_r\)。累积放大满足
\[
 \log L=\log b_0+\sum_{r\le J}\log\gcd(1-2^r,b_r)=o(N).
\]

为证明此式，先排除 \(p\le 2\log_2 N+2\) 和所有整除某个 \(n+e,\ 1\le e\le\log_2 N\) 的素数。它们只有 \(O(\log^2 N)\) 个，每个总贡献至多 \(J\log N\)。其余素数中，若 \(p\le N^{3/5}\)，整个区间 \([1,n]\) 上的最大位置唯一，且大于 \(J\)，因为其下标至少为 \(n-(p-1)\log_p N\)。故只有一个模 \(p-1\) 的剩余类可能出现，贡献总和至多
\(\sum_{p\le N^{3/5}}(1+J/(p-1))\log N=o(N)\)。
若 \(p>N^{3/5}\)，则 \(r<p,\ h'\le n/(p-1)<p\)，其中 \(h'\) 满足最大位置为 \(r+h'(p-1)\)。最大位置必是 \(p\) 倍数。因此 \(r=h'\le 2N^{2/5}\)，所有这些行的最大公因数对数总和至多 \(\sum_{r\le2N^{2/5}}r\log 2=o(N)\)。

初值本身的误差指数小。对 \(U_r\) 的各伸缩项，取 \(s=(1-t)/t\)，有
\[
 t^N s^{ia-1}|1-(-s)^i|^r\le t^{N-i(a+r)+1}(1-t)^{ia-1}\quad (i=1,2).
\]
因此区间范数至多 \(\exp(-(H(1/3)+o(1))N)\)，其中 \(H(x)=-x\log x-(1-x)\log(1-x)\)。由于 \(H(1/3)>1/2\)，由相邻比上界及[割线积分](gamma_cm_gregorysmall_zh.md)，全部初段修正之后仍有 \(|L\gamma+S_{\rm early}|\le e^{-c_1 N}\)。
## 剩余修正都严格为正

对 \(J<r<n-d_0\)，置 \(d=n-r\)，取最接近 \(d/2\) 的正奇数 \(a\)。直接使用 \(H_r=X^a(1-X)^r\)，首项为 1，因此无须再乘旧式。由[相邻分母比](gamma_cm_gregoryradix_zh.md)取 \(Y=2\sqrt{d+1}\)，一致地有
\[
 \log b_r=O(\sqrt d\log N+\log^2 N)=o(\min(r,d)).
\]
取修正系数于 \(0,\ldots,b_r-1\)。单个修正对截断和的增量为
\[
 \int_0^1\frac{x^{a-1}(1-x)^r}{-\log x}\,dx
 +\int_0^1\frac{t^{N-r-a+1}(1-t)^{a-1}}{t^2(\log^2((1-t)/t)+\pi^2)}
 \sum_{l\ge0}\frac{t^l}{N+l}\,dt .
\]
这里第一项为负对数和，由 Frullani 公式得到，第二项由割线公式且 \(a\) 为奇数。两项皆正，分别以 \(\mathrm B(a,r)\) 和 \(\mathrm B(N-r-a,a-1)/(N\pi^2)\) 为上界，均为 \(O(e^{-c_2\min(r,d)})\)。故修正总和至多 \(e^{-c_3d_0}\)。

最后再加同一形式的 \(r=n-d_0\) 修正一次，仍不超出允许分母。第二积分限制在 \(1/3<t<2/3\) 上即至少为 \(e^{-O(d_0)}/N\)，超过初段误差，故严格为正。

\(D_{n-d_0}\) 整除
\(\operatorname{lcm}(n-d_0,\ldots,n)\,d_0!\,\operatorname{lcm}(1,\ldots,d_0+1)\)，由 Gregory 系数的二项积分可见。因此其对数为 \(O(\log^4N)\)。这个界仍大于实端节省的 \(c\log^3N\)，不能证明无理性。
## 公共分母的下界

记 \(d=d_0,\ P=\prod_{i=n-d}^n i,\ A_d=\operatorname{lcm}(1,\ldots,d+1)\)。有整除关系
\[
 P\mid d!\,A_d\,D_{n-d}.
\]
事实上由相邻比的卷积恒等式，\(A_d D_{n-d}\) 是所有 \(i\in[n-d,n]\) 的公倍数。而 \(P\) 除以这些整数的最小公倍数所得的整数整除 \(d!\)。逐个素数幂计数，每个 \(p^j\) 至多出现 \(1+\lfloor d/p^j\rfloor\) 次，其中一次由最小公倍数承担。与上界合并，
\[
 \log D_{n-d}=(d+1)\log N+O(d\log(d+1)).
\]
因此这里取 \(d=\lceil\log^3 N\rceil\) 时，公共分母乘误差趋向无穷，因为末端加的正项保证误差至少为 \(e^{-O(d)}/N\)。单个候选的既约分母还可能更小。

[逐步核验](verify_gamma_cm_gregoryterminal.py)在小规模取 \(J=\lfloor N/8\rfloor,d=\lfloor N/12\rfloor\)，检查每一步同余并重算总截断和。在 \(N=720\) 时，末端公共分母 578 位，实际分母 572 位，误差约 \(9.06\cdot10^{-19}\)。


