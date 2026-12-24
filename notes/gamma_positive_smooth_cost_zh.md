# 单个小素因子节点差商的分母

固定 \(1/2<\alpha<1\)，选[小素因子构造](gamma_positive_smooth_zh.md)中连续的 \(h+1\) 个可用节点，指在删去其余整数后的有序集合里连续。首末节点为 \(a,b\)，记 \(b-a=h+m\)。对这一组节点的原始留数
\[
 c_t=\frac{G(t)}{\prod_{u\ne t}(u-t)},\qquad
 G(t)=t(t+1)\cdots(t+h-1),
\]
记 \(D\) 为使所有 \(Dc_t\) 为整数的最小正整数。则
\[
 ((2\alpha-1)+o(1))m\log h\le\log D
 \le(1+o(1))m\log h,\qquad
 m\sim\frac{\log(1/\alpha)}{1-\log(1/\alpha)}h.
\]

首先 \(h\le b-a\le12h\)。每个被删的整数恰有一个大于 \(h^\alpha\) 的素因子，因为 \(N=O(h)<h^{2\alpha}\)。对其倍数计数得
\[
 m=(b-a)\sum_{h^\alpha<p\le N}1/p+O(\pi(N))
 =(h+m)(\log(1/\alpha)+o(1)).
\]
又节点差的乘积整除 \((t-a)!(b-t)!\)，继而整除 \((b-a)!\)。而 \(G(t)\) 含 \(h!\)，故 \(D\mid (h+m)!/h!\)。

对素数 \(N/h^\alpha<p\le h^\alpha\)，区间内任何 \(p\) 的倍数都是可用节点，因为余因子至多为 \(N/p<h^\alpha\)。选一个这样的倍数 \(t\)。在全部与 \(t\) 的节点差中，除自己外至少有 \((h+m)/p-2\) 个是 \(p\) 的倍数。分子 \(G(t)\) 的赋值至多 \(h/(p-1)+\log(2N)/\log p\)。于是
\[
 \log D\ge
 m\sum_{N/h^\alpha<p\le h^\alpha}\frac{\log p}{p}
 -O\left(h\sum_{p>N/h^\alpha}\frac{\log p}{p^2}+
 \pi(h^\alpha)\log(2N)\right).
\]
由 Mertens 估计得到下界。

故这类单列的逐个清分母会带来 \(\exp(\Theta(h\log h))\) 的乘数。多列有理组合可能存在共同消去，此估计不能用于其最小整数高度。
