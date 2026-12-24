# 不扩大下标的实对数约束

在[有理修正与整数 Chebyshev 常数](gamma_bt_binetcheb_zh.md)中，可以把 \(U_i\) 换成单节点，要求 \(w_i=i^dc_i\) 直接满足 \(\sum_iw_i\log i=0\)。在 \(B\asymp d\log d\) 时，最小积分的 \(B\) 次方根仍趋于 \(t_{\mathbb Z}([0,1])\)，并可取全部 \(c_i\) 为整数。

## 构造

取 \(m=\lfloor B/\sqrt{\log B}\rfloor\)，以 \(G\) 表示次数不超过 \(B-m-d-2\) 的最优整数 Chebyshev 多项式。令
\[
 Q(x)=x(1-x)^{d+1}G(x)R(x),\qquad
 R(x)=\sum_{j=0}^m r_jx^j.
\]
对每个素数 \(p\le B\) 加入
\(\sum_{i=1}^B i^d[x^i]Q\,v_p(i)=0\)。
这是 \(O(B/\log B)\) 个整数线性条件，每个系数绝对值至多 \(e^{O(B)}\)。这里 \(i^d\le B^d=e^{O(B)}\)，而 \(\|G\|_\infty\le1\) 时平移 Chebyshev 展开和三项递推给出幂基系数 \(e^{O(B)}\)。

在 \(0\le r_j\le\lfloor\exp(B/(\log B)^{1/4})\rfloor\) 中，所有输出向量的个数至多 \(\exp(O(B^2/\log B))\)，小于输入个数。两个输入相减给出非零 \(R\)，且 \(\|R\|_\infty\le e^{o(B)}\)。故 \(\int|Q|dx/x\le t_{\mathbb Z}^{B}e^{o(B)}\)，下界沿用前篇。权重的质量和从 1 到 \(d\) 的倒数矩均为零。

## 与实际积分间的差别

由部分分式 \(i^dt^2/(i^2+t^2)\) 及矩消失条件，对偶数 \(d\)，
\[
 \sum_i w_i\frac{t^2}{i^2+t^2}
 =(-1)^{d/2}t^{d+1}\Im\int_0^1 Q(x)x^{-1-it}\,dx.
\]
因此在次数 \(B>(1+\epsilon)d\log d/(-\log t_{\mathbb Z})\) 且 \(B\asymp d\log d\) 时可以保持零对数和，同时使 Binet 核的绝对积分至多 \(e^{-\epsilon d\log d+o(d\log d)}\)。

但上述论证允许额外加上一行 \(\sum_i w_i h_i=0\)，因为乘以 \(2\operatorname{lcm}(1,\ldots,B)\) 后该行仍有整数系数且高度为 \(e^{O(B)}\)。所以这个计数本身无法保证调和值非零，尤其没保证某个指定素数处存在可用极点。
