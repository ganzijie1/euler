# 阶乘分母与增长的导数阶数

沿用[倒数点逼近](gamma_cm_dickmanrecipinteger_zh.md)及[相邻差分](gamma_cm_dickmanrecipdiff_zh.md)。令 p 趋于无穷的奇素数，\(b=(p-1)!,\ j=p-1,\ d=\lfloor p^L\rfloor,\ L>1\) 固定。若 \(\gamma\in\mathbb Q\)，则
\[
 \log e_d(b)=-(3L-2)p\log p+O_L(p),\qquad
 \log D_d(b)=-(3L-2)p\log p+O_L(p).
\]
下面还给出不假设有理性的两侧界。

## 增长阶数的插值常数

由[倒数点插值](gamma_cm_dickmanrecipmarkov_zh.md)，对次数至多 d 的多项式 P 有
\[
 |[t^j]P|\le C(j+1)\|P\|_E
      [u^j]\prod_{k=1}^d(1+16d^3u/k^2)
 \le (C_1 d^3/j^2)^j\|P\|_E.
\]
第一步中每个 j 元子集在非零节点贡献里至多计数 j 次，因为该节点的 \(n_k\) 必为乘积因子之一。第二步取 \(u=j^2/d^3\)，用递减函数积分比较
\(\sum_{k\ge1}\log(1+16j^2/k^2)\le C_2 j\)。

## 实多项式逼近的精度

令 \(h(v)=1/v-1/(e^v-1)\)，\(F(t)=t\int_0^\infty e^{-s}h(ts)\,ds\)。在到非负实轴距离不超过 4 的复区域内 h 解析有界。Cauchy 估计与逐项求导给出
\[
 \sup_{0\le t\le1}|F^{(k)}(t)|/k!\le C k!4^{-k}.
\]
在 0 取重数 \(j+1\)，再取 \(1,1/2,\ldots,1/(d-j)\) 作 Hermite 插值，得次数不超过 d 的 Q 逼近 \(bF\)。剩余节点上误差至多
\[
 C b\,(d+1)!\,4^{-d-1}(d-j)^{-j-1}/(d-j)!
 =e^{-(\log4+o(1))d},
\]
此处右侧表示上界量级。因为 \(p\log p=o(d)\)，指数误差比下文的误差小。

## 第一项非整系数

当 \(1\le k<j\) 时 \(b[t^k]F\) 为整数。用恒等式
\[
 B_k=\sum_{i=0}^k\frac{(-1)^i i!}{i+1}{k\brace i}
\]
即可。它由 \(\log(1+x)/x\) 代入 \(x=e^t-1\) 得到，花括号是第二类 Stirling 数。对素数 \(\ell\) 若 \(\ell^a\mid i+1\)，则 \(i!\) 至少含 \(\ell^{a-1}\) 作为因子，因为 \(\ell,\ldots,\ell^{a-1}\) 这些幂均不超过 i。故 \(B_k\) 的分母只含不超过 \(k+1\) 的素数的一次幂。奇数 \(k>1\) 的系数为零，k 为 1 时系数为 \(1/2\)。对偶数 k，若奇素数 \(\ell\mid k\)，则 \(2\ell\le k\)，故 \((p-1)!\) 中除了来自 k 的指数，还至少有来自 \(\ell\) 的另一次贡献；\(\ell=2\) 时对充分大 p 同样成立。故 \(bB_k/k\) 在小于 p 的所有素数处为整。当 \(k=j\) 时，和式中仅 \(i=p-1\) 那一项有分母 p，恰好一次。因此到最近整数距离至少 \(1/p\)。

于是对任何整系数 P，
\[
 \|P-Q\|_E\ge p^{-1}(j^2/(C_1d^3))^j.
\]
又在 1 处误差至少 \(\|b\gamma\|_{\mathbb R/\mathbb Z}\)。

## 舍入

先用 \(t^d\) 调整 1 处到最近整数，在其他节点的损失至多 \(2^{-d}\)。对 \(j\le k<C_Lj\) 用首项 \(t^k\) 的[局部修正多项式](gamma_cm_dickmanrecipmarkov_zh.md)逐阶舍入，每次损失至多
\((C k^2/d^3)^k\)，在此区间由首项控制。取固定 \(C_L>(3L-2)/(L-1)\)，剩余次数从 \(h=\lceil C_Lj\rceil\) 至 \(d-1\) 用 \(t^k(1-t)^{d-k}\) 舍入。和式在 \(t\le1/4\) 上至多为 \(2(h/d)^h\)，在 \([1/4,1/2]\) 上指数小。故
\[
 \max(\|b\gamma\|,e^{-(3L-2)p\log p-O_L(p)})
 \le e_d(b)\le
 \max(\|b\gamma\|,e^{-(3L-2)p\log p+O_L(p)}).
\]
由 \(\|\Delta\|\le2\) 及[反向求和](gamma_cm_dickmanrecipdiff_zh.md)有
\(e_d(b)\le Cd^3D_d(b)+e^{-c d}\)，得所述结论。
