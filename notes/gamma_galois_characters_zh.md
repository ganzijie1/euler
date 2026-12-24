# 从 Hodge 指标到伽罗瓦特征的同余限制

沿用[费马曲线张量](gamma_fermat_hodge_zh.md)。令 \(K\) 为含所有所需单位根的圆分域，导数的 2 部分取 \(Q=2^q\)，奇数部分取所有节点所需的最小公倍数。固定在 2 上的一个完备化 \(E\)。将系数扩张到 \(E\)，各费马曲线的一阶 étale 上同调按两个坐标的单位根作用分成特征线。由算子在 \(K\) 上定义，这些线在 \(G_K\) 下稳定。对给定的张量列 \(u\)，记相应的一维特征为 \(\rho_u\)，另取把所有单位根指标取负的线的特征 \(\rho_u^-\)，令 \(\chi_u=\rho_u/\rho_u^-\)。

## 局部对数

对 \(v\mid2\)，令 \(\mathrm{rec}_v\) 为局部互反映射。对 \(x\in\mathcal O_{K_v}\)，有
\[
 \log_2\chi_u\big(\mathrm{rec}_v(\exp_2(4x))\big)
 =4\sum_{\sigma:K_v\to E} d_{\sigma,u}\,\sigma(x).
\]
此处 \(\log_2\) 表示 2 进对数，单位上的挠子被消掉。按 \(v\) 汇合所有行，矩阵 \(d\) 等于前文 \(D\) 的行置换，允许整体符号改变。

这里使用光滑射影簇的 de Rham 比较与一维 Hodge–Tate 特征的局部代数性，参阅 [Conrad 附录 B](https://math.stanford.edu/~conrad/papers/locchar.pdf#page=32)。具体而言，固定几何底域嵌入后，分别按系数域的各个嵌入分解。根特征的系数在该嵌入下变为相应的单位根幂，所以 de Rham 滤过的跳跃指标为该幂编号的全纯或反全纯指标。与负指标线作商，跳跃指标相减得到 \(p-q\)。互反公式把系数嵌入换成逆嵌入，并可能改变符号。底域和系数域均为同一圆分域的完备化，因此各 \(v\) 给出分解群的各个陪集，合起来遍历所有行。局部代数性先给出在足够小开子群上的公式。将任意 \(\exp_2(4x)\) 提到适当的 2 次幂后应用公式，再在特征零的对数等式中除回，即得上述结论。

## 分歧的代价

若整数列 \(m_u\) 满足
\[
 \prod_u\chi_u(g)^{m_u}\equiv1\pmod{2^k\mathcal O_E}
 \qquad(g\in G_K),\quad k\ge2 ,
\]
则在每个 \(v\) 处
\[
 \sum_\sigma c_\sigma\sigma(x)\in2^{k-2}\mathcal O_E
 \quad(x\in\mathcal O_{K_v}),\qquad c_\sigma=\sum_u d_{\sigma,u}m_u.
\]
取整数基 \(x_i\) 及其迹对偶基 \(x_i^*\)，则
\(\sum_i\sigma(x_i)\tau(x_i^*)=\delta_{\sigma,\tau}\)。每个 \(K_v\) 是在非分歧扩张上添加 \(Q\) 次单位根，局部不同理想由 \(\Phi_Q'(\zeta_Q)\) 生成，故 \(2^{q-1}x_i^*\) 整。于是 \(c_\sigma\in2^{k-2-(q-1)}\mathcal O_E\)。这里不损失奇数圆分部分的剩余域次数。

由[二次幂层左逆](gamma_dyadic_projection_zh.md)，
\[
 m_u\equiv0\pmod {2^{\max(0,k-q-2-b-\nu)}} .
\]
总损失 \(q+2+b+\nu=O(\log T)\)。在单个指数坐标的模同余意义下，列的独立性由此传到伽罗瓦特征。这里的结论不包含复数绝对值的分离估计。

