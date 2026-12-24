# 指数精度下一个根分支的质量限制

固定 \(0<\alpha<\beta<1,\ N\asymp k\)，取数域中的 \(z=3u^N\)，\(u\ne0\) 且不是单位根。若有比例 \(\delta\) 的嵌入将 \(u\) 送入同一半径 \(\exp(-k^\beta)\) 的圆盘，则充分大的 \(k\) 不可能满足
\[
 1+\log k+h(z)\le \delta k^\alpha .
\]
圆心可以变化。此处的指数精度是本测试的额外假设。普通的实收敛允许[截然不同的例子](gamma_kummer_packet_upper_zh.md)。

## 控制次数

设 \(D=[\mathbb Q(u):\mathbb Q]\)。若满足高度预算，则
\[
 h(u)\ll\delta k^{\alpha-1},\qquad \delta\ge k^{-\alpha}.
\]
由 [Voutier 的高度下界](https://matwbn.icm.edu.pl/ksiazki/aa/aa74/aa7417.pdf#page=1)，\(D h(u)\gg(\log\log D/\log D)^3\) 对 \(D\) 充分大成立。有界次数由 Northcott 定理排除。当 \(D\le k^4\)，得到 \(D\delta\ge k^{1-\alpha-o(1)}\) 和 \((\log D)/D\le\delta k^{\alpha-1+o(1)}\)。当 \(D>k^4\)，由 \((\log D)/D\) 最终递减和 \(\delta\) 的下界，同样成立。

## 判别式

列出 \(D\) 个不同共轭，前 \(r\ge\delta D\) 个落在指定圆盘中。取其中至少一半同在闭单位圆内或同在单位圆外。后一种情形把 \(u\) 换成倒数，距离不会增大。故可设有 \(s\ge\delta D/2\) 个共轭在单位圆内，彼此相距至多 \(2\exp(-k^\beta)\)。

在范德蒙德行列式中，对这 \(s\) 行作逐次差商变换，提出它们之间所有两两之差。第 \(j\) 阶差商行的每个条目是单项式的差商，绝对值至多 \(\binom{D-1}j\)，因为是 \(j+1\) 个单位圆内变量的完全齐次对称多项式。其余行的欧氏范数至多 \(\sqrt D\max(1,|u_i|)^{D-1}\)。由最小多项式判别式是非零整数、Hadamard 界及高度公式，
\[
 \binom{s}{2}(k^\beta-\log2)
 \le D(D-1)h(u)+\tfrac D2\log D+
 \sum_{j=1}^{s-1}\log\binom{D-1}j.
\]
末项为 \(O(s^2\log(eD/s))=O(s^2\log k)\)。因 \(s\to\infty\)，吸收后得到
\[
 \delta^2 k^\beta\ll h(u)+\log(D)/D
 \le \delta k^{\alpha-1+o(1)}.
\]
故 \(\delta\ll k^{\alpha-1-\beta+o(1)}\)，与 \(\delta\ge k^{-\alpha}\) 矛盾，因为 \(2\alpha<1+\beta\)。

同样的论证允许至多 \(k^{o(1)}\) 个圆盘，只须取质量最大的一个。该证明不排除许多不同根分支的聚集，也没有说明 \(\gamma\) 有理会产生这种高精度数据。
