# 趋近临界增长时权重范数的下界

设 \(b\ne0\)，在[两伸缩分解](gamma_quantum_twoshifts_zh.md)中要求 \(h_n/(2^n-1)\in\mathbb Z\)，并设 \(\tau^2/8=4+\eta\)。则对充分小的正 \(\eta\) 有
\[
 \|w\|_{L^2(0,8+2\eta)}\gg_{a,b}
 \eta^{-1/4}\sqrt{\log(1/\eta)}.
\]
由平面 Fourier 变换的 Plancherel 等式，左侧也可换成 \(\|H\|_{L^2(0,\infty)}\)。

## 固定的周期项

按[区间构造](gamma_quantum_interval_zh.md)取初始权重 \(w_0\)，支撑紧含于 \((0,8)\)。令 \(g=w-w_0\)，其对数周期和为零，因为每个 Fourier 系数均由同一个 Mellin 条件指定。于是几乎处处有
\[
 q(t)=\sum_{j\ge1}2^jg(2^jt)=-\sum_{j\le0}2^jg(2^jt).
\]
第一式给出支撑在 \([0,4+\eta]\)，第二式给出 \(\|q\|_2\ll\|g\|_2\)，因第 j 项范数为 \(2^{j/2}\|g\|_2\)。置
\[
 Q_0(t)=t\sum_{j\ge1}2^jw_0(2^jt),\qquad C_n(t)=2T_n(1-t/2).
\]
则 \(Q_0+tq\) 各非负整数次矩都为整数。由 \(C_n(0)=2\)，多项式 \((C_n-2)/t\) 有整数系数。故
\[
 d_n+\int C_n(t)q(t)\,dt-2\int q(t)\,dt\in\mathbb Z,\qquad
 d_n=\int (C_n(t)-2)Q_0(t)\,\frac{dt}{t}.
\]
利用递推和[临界余弦系数渐近](gamma_quantum_criticalrate_zh.md)可得
\[
 d_{n+1}-2d_n+d_{n-1}=-\int C_n Q_0
 =-n^{-2}(\mathcal A(\log n)+o(1)).
\]
其中 \(\mathcal A\) 是固定的非零实解析周期函数。

## 在一段正比例的指标上离开整数

对充分大的 N，可在 \([N,2N]\) 内找到长度至少 \(\kappa N\) 的区间，使 \(\mathcal A(\log n)\) 同号且模长至少为某个固定正数。这是因为它的周期为 \((\log2)/2\)。取 \(h=\lfloor\epsilon N\rfloor\)，其中 \(\epsilon>0\) 固定且充分小。对该区间去掉两端各 h 后的每个 n，把二阶差分以权重 \(h-|j|\) 对 \(|j|<h\) 求和。所得
\[
 d_{n+h}-2d_n+d_{n-h}
\]
模长介于 \(c\epsilon^2\) 和 \(C\epsilon^2<1/2\) 之间，因权重总和为 \(h^2\)。于是对任意实数 M，三个数 \(d_{n+j}-M\)，\(j=-h,0,h\)，至少一个与整数的距离不小于 \(c\epsilon^2/4\)。每个指标最多被用三次。因此至少 \(c_1 N\) 个指标满足
\[
 \left|\int C_n q\right|\ge c_2>0
\]
（取 \(M=2\int q\)）。

## 超出临界区间的贡献

取 \(N=\lfloor\eta^{-1/2}\log(1/\eta)/16\rfloor\)。若 \(\|q\|_2\ge\sqrt N\) 已足够。否则当 \(n\le 2N\) 时
\[
 \left|\int_4^{4+\eta} C_n q\right|
 \le 2 e^{2N\sqrt\eta}\sqrt\eta\sqrt N=o(1)
\]
因为 \(\operatorname{arcosh}(1+\eta/2)\le\sqrt\eta\)。在 \([0,4]\) 上作 \(t=2-2\cos u\) 代换，由余弦正交性得到
\[
 N\ll\sum_{n=N}^{2N}\left|\int_0^4 C_nq\right|^2
 \ll\int_0^\pi|q(2-2\cos u)\sin u|^2du\ll\|q\|_2^2 .
\]
最后用 \(\|q\|_2\ll\|w\|_2+\|w_0\|_2\) 得证。

## 反向构造的范数上界

假设 \(a+b\gamma=0\)。给定 \(0<\eta<1\)，取 \(D=4+\eta\)，允许 \(\tau\le 2\sqrt{2D}\)。则可以做到
\[
 \|H\|_2\ll_{a,b}\eta^{-1/2}.
\]
取标准 Legendre 多项式 \(P_n(1)=1\)，在 \([0,D]\) 上置
\[
 B_n(t)=\sqrt{2n+1}\left(P_n(2t/D-1)-P_{n+1}(2t/D-1)\right).
\]
它在 D 处为零，低于 n 的矩为零。由 Rodrigues 公式分部积分 n 次，第 n 次矩为
\[
 \int_0^D t^n B_n(t)\,dt
 =D^{n+1}\sqrt{2n+1}\frac{(n!)^2}{(2n+1)!}
 \asymp D(D/4)^n.
\]
逐项取 \(q=\sum_{n\ge1}b_n B_n\)，令 \(w=w_0+q(t/2)/2-q(t)\)。第 n 步就近舍入 \(h_n/(2^n-1)\) 至整数可令
\[
 |b_n|\ll(4/D)^n .
\]
由 Legendre 正交性分别控制两组多项式，得
\[
 \|q\|_2^2\le4D\sum_{n\ge1}|b_n|^2\ll\eta^{-1}.
\]
每个固定 \(\eta>0\) 下，级数在闭区间上连同任意固定阶导数一致收敛，由多项式的 Markov 不等式和 \(\|P_n\|_{[-1,1]}=1\) 即得。向 D 以外延拓为零时连续。w 分段光滑且连续，分段对贝塞尔方程分部积分所得边界项只涉及 \(tw'\) 的跳跃乘以有界的 \(J_0\)，故 \(H=O(1/x)\)。这保证两伸缩判据所需的衰减。

所以固定允许的最大增长常数 \(2\sqrt{8+2\eta}\) 时，所有容许 H 的最小范数下确界夹在
\[
 c_{a,b}\eta^{-1/4}\sqrt{\log(1/\eta)}
 \quad\text{和}\quad C_{a,b}\eta^{-1/2}
\]
之间。上界以零积分为前提。
