# 半点与原点导数的竞争

取 \(p\to\infty\) 为奇素数，\(b=(p-1)!\)，\(d\sim C p\log p\)。设
\[
 C>2/\log 6,\quad
 U=\|b\gamma\|,\qquad
 V=2^{-d}\|2^d b(3/2-\log2-\gamma)\|.
\]
这里 \(\|\cdot\|\) 表示到最近整数的距离。对[倒数点逼近误差](gamma_cm_dickmanrecipinteger_zh.md)有
\[
 \max(U,V,\exp(-p\log p-3p\log\log p-O_C(p)))
 \le e_d(b)
 \le\max(U,V,\exp(-p\log p-3p\log\log p+O_C(p))).
\]
在 \(1,1/2\) 的约束可以同时精确实现。若 \(\gamma\) 有理，充分大的 p 上必有 \(U=0,\ V=2^{-d}\|2^d b\log2\|\)。

## 精度与下界

[增长阶数插值](gamma_cm_dickmanrecipgrowing_zh.md)中 h 的复邻域半径 4 可换为 6，因为 \(6<2\pi\)。其 Hermite 误差上界变为
\(\exp((1-C\log 6+o(1))p\log p)\)，故小于上述第三项。按同一导数估计得其下界。1 与 \(1/2\) 的下界直接取值即可。

## 同时舍入

从上述插值多项式出发，在 1 处用 \(t^d\) 调到最近整数。在 \(1/2\) 用 \(t^{d-1}(1-t)\) 调到最近的 \(2^{-d}\) 格点，选取目标为最接近 \(bF(1/2)\) 的格点。因这两个点原来都精确插值，修正系数有界。在其余节点损失为 \(O(3^{-d})\)，由 \(C>2/\log 6>1/\log 3\) 可忽略。

接下来第 k 个系数调为整数时，所有修正须同时消失于 \(1,1/2\)。对 \(p-1\le k\le\lfloor d/3\rfloor\)，用[局部修正](gamma_cm_dickmanrecipmarkov_zh.md)，取 \(m=\lfloor d/2\rfloor,\ l=\lfloor d/(3k)\rfloor\)，多项式 \(t^kB(t)V_l(mt)^k\) 已满足要求，损失至多 \((C_1 k^2/d^3)^k\)。在这一区间上界递减，首项乘 d 可由 \(O_C(p)\) 的指数损失吸收。

对 \(d/3<k\le d-2\) 改用
\[
 t^k\prod_{i=1}^{d-k}(1-it).
\]
未被消掉的节点满足 \(t\le1/(d-k+1)\)，损失不超过 \((d-k+1)^{-k}\)。若 \(d-k\ge\sqrt d\) 则损失至多 \(d^{-d/6}\)，否则至多 \(3^{-d+\sqrt d}\)。两者均可忽略。末两项系数由既定的 1 和 \(1/2\) 处的值自动为整数，因为
\(\left(\begin{smallmatrix}1&1\\2&1\end{smallmatrix}\right)\)
行列式为 \(-1\)。
