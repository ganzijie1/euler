# 平方节点权重公分母的精确指数

令 \(D_m\) 是[平方节点权重](gamma_bernoulli_bary_zh.md)全部 \(c_n\) 的最小公分母，\(N=2m+1\)。令 \(D_m^+\) 同时清掉 \(H_m+H_N/2\)。则
\[
 \log D_m=(\pi/2+\log2+o(1))m,\qquad
 \log D_m^+=(4+o(1))m .
\]
因此保留调和项的有理分母时，严格误差乘 \(D_m\) 仍有 \(3\log2-\pi/2>0\) 的指数。将常数项一起整化后，误差反而发散。

## 每个素数幂

对奇素数幂 \(q\)，写 \(N=Lq+r,\ 0\le r<q,\ n\bmod q=y\)，并记 \(b=(n-m-1)\bmod q\)。Legendre 公式中这个幂的贡献为
\[
 2\mathbf1_{b+r\ge q}-\lfloor(r-y)/q\rfloor-\lfloor(r+y)/q\rfloor .
\]
故贡献至少为 \(-1\)，为负仅当 \(q-r\le y\le r\) 且 \(b<q-r\)。当 \(L\) 为奇数，\(y\) 来自 \((q+r+1)/2+b\) 模 \(q\)。若未绕回，则大于 \(r\)，若绕回，则小于 \(q-r\)。因此只有 \(L\) 偶数可能给出负贡献。

当 \(L\) 偶数且 \(2r>q\)，取 \(y=(q+1)/2,\ b=(q-r)/2\)。若 \(b\le m\)，则 \(n=m+1+b\) 符合全部条件。对 \(q\le N\) 显然成立，对 \(q>N\) 由 \(q<2N\) 也成立。故对 \(p>\sqrt{2N}\)，\(p\mid D_m\) 当且仅当 \(\lfloor N/p\rfloor\) 为偶数且 \(\{N/p\}>1/2\)。小素数合计至多 \(O(\sqrt m\log m)\)，包括 2。

## 素数求和

固定有限个区间求和再以素数定理控制尾部，得到
\[
 \lim\frac{\log D_m}m=\sum_{k\ge0}\left(\frac1{k+1/4}-\frac1{k+1/2}\right)
 =4\int_0^1\frac{1-x}{1-x^4}\,dx=\pi/2+\log2.
\]
对 \(p>N\) 直到 \(2N\) 的素数，权重已经要求一次。对固定 \(\epsilon>0\) 和 \(\epsilon N<p\le N\)，
\[
 p(H_m+H_N/2)\equiv H_{\lfloor m/p\rfloor}+H_{\lfloor N/p\rfloor}/2\pmod p.
\]
右边只有有限多个正有理数可能，充分大时均非零。因此所有这些素数都必须出现。反向由 \(D_m^+\mid2\operatorname{lcm}(1,\ldots,2N)\) 得证。
