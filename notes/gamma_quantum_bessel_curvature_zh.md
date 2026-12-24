# 贝塞尔方程的两个有限特征方向

在奇素数 \(p\) 处令 \(h=(p-1)/2,\ D=t\,d/dt\)。考虑
\[
 \nabla=D-\begin{pmatrix}0&1\\t^2&0\end{pmatrix},
 \qquad \Psi=\nabla^p-\nabla .
\]
由于 \(D^p=D\)，\(\Psi\) 是 \(\mathbb F_p(t)\) 线性算子。对 \(\sigma=\pm1\) 定义
\[
 P_\sigma=\sum_{j=0}^{h}\binom hj(2\sigma t)^j/j!,\qquad
 v_\sigma=\binom{P_\sigma}{DP_\sigma+\sigma tP_\sigma}.
\]
则
\[
 \nabla v_\sigma=-\sigma t v_\sigma,\qquad
 \Psi v_\sigma=-\sigma t^p v_\sigma,\qquad
 \det(v_+,v_-)=2t^p.
\]

第一式由 \(D^2P_\sigma+2\sigma tDP_\sigma+\sigma tP_\sigma=0\) 得到，逐项递推为 \((j+1)^2P_{\sigma,j+1}=-\sigma(2j+1)P_{\sigma,j}\)。第二式可由 \((D+\lambda t)^p1=\lambda t+(\lambda t)^p\) 得出。展开中各次系数为第二类 Stirling 数 \(S(p,j)\)，\(1<j<p\) 时对 \(p\) 个元素作循环移位，没有固定的这种分划。

行列式的 \(D\) 导数为零，常数项为零，次数至多 \(2h+1=p\)，而最高系数为 \(-2(-4)^h/(h!)^2=2\)，最后用 Wilson 定理。故两个方向在原点同为第一坐标轴。两条斜率的差恰为 \(2t^p/(P_+P_-)\)，这里取负号支的斜率减正号支。原点处的投影矩阵 \(v_+(v_{-,2},-v_{-,1})/(2t^p)\) 至少有一个条目的极点阶数恰为 \(p\)。

## 特征零提升

用相同有限和在有理数上定义 \(P_\sigma\)。此时
\[
 D^2(e^{\sigma t}P_\sigma)=(t^2+\sigma p t)e^{\sigma t}P_\sigma .
\]
特别是负号给出实端衰减的 \(e^{-t}L_h(2t)\)，其中 \(L_h\) 为 Laguerre 多项式。它在 0 正则，和原来的 \(K_0\) 在 0 的对数行为不同。微分方程中多出的 \(-pt\) 在模 \(p\) 后消失，在实数端随 \(p\) 增大。

[有限域核验](verify_gamma_quantum_bessel_curvature.py)对 3 到 257 的 54 个奇素数逐次计算连接和 \(p\) 次迭代，核对了两条特征向量及行列式。
