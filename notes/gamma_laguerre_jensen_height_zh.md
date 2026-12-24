# 对数矩阵有理逼近的分母条件

沿用[对数压缩差](gamma_laguerre_jensen_zh.md)，记 \(c=(14\zeta(3)-4)/\pi^2\)。有理矩阵的分母用
\[
 h(R)=\log[\mathbb Z^n:\{v\in\mathbb Z^n:Rv\in\mathbb Z^n\}]
\]
度量。格的交给出次可加性，取该子格的基矩阵得可逆时 \(\log|\det R|\ge-h(R)\)。

若无穷多个 \(n\) 有对称有理矩阵 \(Q_n\) 满足
\[
 0\preceq Q_n-\log T\preceq e^{o(n)} D,\qquad
 h(Q_n-A)\le(c-\epsilon)n^2
\]
其中 \(\epsilon>0\) 固定，则 \(\gamma\) 无理。事实上若 \(\gamma=a/b\)，则正定矩阵 \(Q_n-A+\gamma I\) 的分母高度至多 \(h(Q_n-A)+n\log b\)，行列式的对数至多 \(-cn^2+o(n^2)\)，矛盾。

## 分离估计

无条件有 \(h(A)\le(3/4+o(1))n^2\)。对 \(p\le n/2\)，每个坐标至多付出 \(\lfloor\log_p n\rfloor\log p\)，总计至多 \(n^2/2+o(n^2)\)。对 \(n/2<p<n\)，模 \(p\) 的 \(pA\) 只在下标 \(i,i+p\) 上分成 \(n-p\) 个块
\[
 \begin{pmatrix}0&-1\\-1&1\end{pmatrix}
\]
及剩余零块。因此该段贡献 \(2\sum(n-p)\log p=n^2/4+o(n^2)\)，两处用素数定理。于是单独控制 \(h(Q_n)\) 时，可用的充分条件为其归一化上限严格小于 \(c-3/4=0.54982886\ldots\)。

这里最难的是兼顾方向性的逼近误差与分母。上式给出充分条件，尚未构造满足条件的矩阵。
