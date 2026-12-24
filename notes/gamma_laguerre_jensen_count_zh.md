# 用对数矩阵的整数点计数判别欧拉常数

下面的计数只需代数数及其对数。沿用[对数压缩差](gamma_laguerre_jensen_zh.md)中的矩阵。令 \(H=\log T-A\)，在其定义所用的 \(T\) 特征基中取 \(C_{ij}=\pi/(a_i+a_j)\)，再转回 Laguerre 基，记 \(B=C/\pi\)（因此 \(B\) 只用代数数）。具体地，特征向量是多项式 \(a_i L_n(t)/(t-x_i)\) 在 Laguerre 基中的系数列。

置 \(\delta=1/100\)，令 \(N_n\) 计数所有满足下式的整数向量对 \((v,w)\in\mathbb Z^n\times\mathbb Z^n\)
\[
 v^t Bv\le e^{-2\delta n},\qquad
 \|Hv-w\|_2\le e^{-\delta n}.
\]
记 \(c=(14\zeta(3)-4)/\pi^2\)，则
\[
 \begin{array}{ll}
 \gamma\in\mathbb Q &\Longrightarrow\quad \liminf n^{-2}\log N_n\ge c/2-0.010,\\
 \gamma\notin\mathbb Q &\Longrightarrow\quad \liminf n^{-2}\log N_n\le c/2-0.014.
 \end{array}
\]
因此阈值 \(c/2-0.012\) 可以区分两种情况。尚缺对该计数独立于 \(\gamma\) 算术假设的充分上界。

## 有理时的体积下界

由二次型比较，\(H=D-\gamma I\) 且 \(\|Dv\|\le n^{O(1)}\sqrt{v^tBv}\)，这里 \(\|B\|\) 至多多项式增长。若 \(\gamma=a/b\)，取 \(v\in b\mathbb Z^n,w=-\gamma v\)，将椭球半径再缩小一个足够大的多项式因子即可。对称凸体中格点个数至少为其体积除以 \(2^n b^n\)，因为半尺度凸体的某个平移至少包含平均数目的格点，取与其中固定点的差。用 \(\log\det B=-cn^2+o(n^2)\) 即得。

## 椭球长轴

记 \(B\) 的特征值为 \(e^{-2s_i n}\)。则 \(s_i\ge-O(\log n/n)\)，平均趋于 \(c/2\)。其中至少 \(0.70n\) 个满足 \(s_i\ge0.02\)，对充分大 \(n\) 成立。事实上只保留 \(y_i=\sqrt{x_i/n}\ge0.2\) 的主块，损失比例至多 \(0.4/\pi+o(1)\)。在此块中把
\[
 \frac1{y_i+y_j}=\frac1{1.1+y_j}
 \sum_{k\ge0}\left(\frac{1.1-y_i}{1.1+y_j}\right)^k
\]
截为前 \(\lceil0.15 n\rceil\) 项，所得秩至多为项数，余项算子范数至多 \(O(n)(9/13)^{0.15n}\)。因 \(0.15\log(13/9)>0.04\)，主块有足够多的小特征值，交错性给出全矩阵结论。

## 无理时的间距上界

取 \(\gamma\) 的连分数收敛分母 \(q\to\infty\)，选 \(n=\lceil(\log q+\sqrt{\log q})/\delta\rceil\)。每个可计数的 \(v\) 唯一决定 \(w\)，并满足
\(\|\gamma v+w\|\le n^{O(1)}e^{-\delta n}=o(1/q)\)。
任意整数 \(0<|m|<q\) 都有 \(\|m\gamma\|_{\mathbb R/\mathbb Z}>1/(2q)\)，由前一收敛分数的最佳逼近性可知。故不同的 \(v\) 之间距离至少为 \(q\)。

以这些点为心作半径 \(q/2\) 的球，内部不交。在椭球主轴方向上，并集被半边长 \(e^{(s_i-\delta)n}+q/2\) 的长方体覆盖。比较体积，利用 \(\log q=\delta n+o(n)\)，得到
\[
 n^{-2}\log N_n\le n^{-1}\sum_i(s_i-2\delta)_++o(1)
 \le c/2-0.70\cdot 2\delta+o(1).
\]
这证明所述下极限估计。

## 无条件下界与精确斜率

若将 \(\delta\) 改成任意充分小的正常数，记 \(F(\delta)=\liminf n^{-2}\log N_n(\delta)\)。在 \(2n\) 维直接用半尺度凸体平移，因变换 \((v,w)\mapsto (B^{1/2}v,Hv-w)\) 的绝对行列式为 \(\sqrt{\det B}\)，无条件有
\[
 F(\delta)\ge c/2-2\delta.
\]
若 \(\gamma\) 有理，上述 \(n\) 维论证给出更强的 \(c/2-\delta\)。相应上界也可统一得到。将长轴证明中 \(0.2\) 改为 \(h=\sqrt\delta\)，将 \(1.1\) 改为 \(1+h/2\)，截断秩取 \(\lceil4hn\rceil\)。几何级数公比至多 \((1-h/2)/(1+3h/2)\)，故除 \(O(\sqrt\delta)n\) 个外，其余 \(s_i\ge2\delta\)（先固定 \(\delta\)，再取充分大 \(n\)）。有理时取间距 1，无理时沿上述子列取间距 \(q\)，两种装球估计分别给出
\[
 F(\delta)=c/2-\kappa\delta+O(\delta^{3/2}),\qquad
 \kappa=\begin{cases}1&\gamma\in\mathbb Q,\\2&\gamma\notin\mathbb Q.\end{cases}
\]
因此可以只研究右端斜率。此结论仍然依赖对计数本身的估计才能用于判定。
