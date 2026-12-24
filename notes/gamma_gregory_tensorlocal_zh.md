# 大素数处的二次整除可达与高度的第二项

继续使用[整数对称幂的记号](gamma_gregory_tensorheight_zh.md)。设 \(p\ge5,\ d\ge\lfloor n/(p-1)\rfloor\)。则每个 \(m_j(n,d)\) 的 p 指数至多 2。如果另有 \(p>j+2,\ jp+1\le n\)，则指数恰好为 2。

## 在较小半径反解

令 W 是 V 截断至 \(p-2\) 次，\(U=V-W\)。在半径 \(r=p^{-2/p}\) 的 p 进闭盘上，U 只有 p 次项达到 Gauss 范数 1。因为
\[
 v_p([z^l]U)+2l/p\ge 2l/p-\lfloor l/(p-1)\rfloor-v_p(l).
\]
对 \(l\ge p-1,\ l<p^2\) 的验证同前文，等号为零仅在 \(l=p\)。当 \(l\ge p^2\)，有 \(l(p-2)/(p(p-1))>\log_p l\)，由 \(p\ge5\) 得到。并且该差趋于无穷。

取 \(\pi^p=p\)，令 \(z=\pi^2 X\)。在 X 单位闭盘上有 \(\widetilde U=U(\pi^2 X)\equiv cX^p\bmod\pi\)，c 是单位。故存在唯一收敛展开
\[
 z^p=\sum_{i\ge0,\,0\le l<p} b_{i,l}z^l U(z)^i,\qquad
 v_p(b_{i,l})+2l/p\ge2 .
\]
证明是以 \(X^l\widetilde U^i\) 为基。这个基与 \(c^i X^{pi+l}\) 的差在算子范数下至多 \(|\pi|_p<1\)，因此由几何级数可逆且保持范数。换回后各系数在 \(\mathbb Q_p\) 中，由展开唯一性及在分裂域上的共轭不变性可见。对 \(z^p/p^2=X^p\) 的首项约化还给出 \(v_p(b_{1,0})=2\)。且 \(b_{0,0}=0\)。

将等式移项，把 U 替为 \(Y-W\)。丢弃 \(i>\lfloor n/(p-1)\rfloor\) 不影响代回 V 后的截断。得到整系数（局部意义）关系，其 z 常数部分为 \(p^2 Y\) 乘一个常数项为单位的多项式。可在 \(Y-W\) 的截断多项式环内乘以单位的逆并乘以 \((Y-W)^{j-1}\)，只保留到 \(\lfloor n/(p-1)\rfloor\) 次，代回后仍为零至 n 阶。去掉 Y 的零次项即为所需向量。若 \(j>\lfloor n/(p-1)\rfloor\)，直接用 \((Y-W)^j\) 即可，甚至无需因子 \(p^2\)。

## 固定坐标的线性项

固定 j，令 \(d\to\infty,\ d\le\log^2 n\)，则
\[
 \log m_j(n,d)=\frac{n\log n}{d+1}+\frac{2n}{j}+o(n).
\]
在 \(p\le n/d^4\) 处使用[保留 d 依赖的估计](gamma_gregory_tensorheight_zh.md)。它对 \(d\le\log^2 n\) 原样有效，因为有关行列式最大项的下标仍由 n 的固定幂控制。总误差为 \(O(n/d^2)\)，主项为 \(n\log n/(d+1)+O(n\log d/d)\)。

在 \(n/d^4<p\le1+n/d\) 处选用
\(k=\max(j,\min(d,\lceil\sqrt{n/(p-1)}\rceil))\)
的较小格。原加权上界在这一区间至多
\(O_j(n\log d/d+n/\sqrt d)=o(n)\)。
最后 \(p>1+n/d\) 的贡献为 \(2n/j+o(n)\)，因为到 \((n-1)/j\) 为止均恰有两个 p 因子，超过 \(1+n/j\) 后不再有 p 因子，中间长度有界。

特别地 \(d=\lfloor\log^2 n\rfloor\) 时前两个坐标分别有对数高度 \(2n+o(n)\) 与 \(n+o(n)\)。第二个数低于区间首一多项式对应的 \(n\log4\) 尺度。这里比较的只是可行常数坐标的代价，尚未同时控制其余多项式在区间上的范数。

[局部对偶格消元](check_gamma_gregory_tensorlocal.py)在 \(n\le72\) 的测试中检查了 3835 个指数下界和 10390 个指数上界，其中 2468 个同时适用的指数均为 2。
