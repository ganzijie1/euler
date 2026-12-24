# 逐阶的有限处分母代价

沿用[极限曲线行列式](gamma_ein_hp_tensor_cost_zh.md)，基域 \(K=\mathbb Q(\sqrt[3]2)\)，取原始参数 \(a=1\)。记
\[
 B_k=\frac13\sum_{\mathfrak p}\max(0,-v_{\mathfrak p}(b_{\mathfrak p,k}))\log{\rm N}\mathfrak p .
\]
以下推导逐阶下界及平均主项。对每个 \(0\le k<N\)，有
\[
 B_k\ge\tfrac34 k\log(k+1)-O(k+1),\qquad
 \sum_{k<N}B_k=\tfrac32N^2\log d+O(N^2).
\]
常数与 \(k,d\) 无关。

## 有控制的 Hermite 插值

取最小 \(D\) 使 \(\binom{D+4}4\ge k+1\)。故 \(D\le d\)，且 \(k+1\asymp(D+1)^4\)。从 \(D\) 次频率表中保留 \(k+1\) 项，每个频率保留的导数从 0 开始连续编号，重数记为 \(n_i\le D+1\)，频率为 \(\rho_i\)。考虑
\[
 V(t)=\sum_i\operatorname{Res}_{z=\rho_i}
 \frac{e^{zt}}{\prod_l(z-\rho_l)^{n_l}}\,dz .
\]
在无穷远处逐项求留数给 \(V(t)=t^k/k!+O(t^{k+1})\)。在各有限极点展开，得到 \(t^h e^{\rho_i t}\) 的线性组合。令
\[
 A_i(\mathfrak p)=\sum_{l\ne i}n_l v_{\mathfrak p}(\rho_i-\rho_l),\quad
 L(\mathfrak p)=\max_{i\ne l}v_{\mathfrak p}(\rho_i-\rho_l),
\]
空集取零。将 \(V\) 的坐标整化所需的局部赋值至多
\[
 E(\mathfrak p)=\max_i A_i(\mathfrak p)+D L(\mathfrak p)+v_{\mathfrak p}(D!).
\]
这是因为各项除指数展开的 \(h!\) 外，额外取出的逆差因子总数至多 \(n_i-1\)，其余二项式因子为整数。因此
\[
 B_k\ge\log k!-\tfrac13\sum_{\mathfrak p} E(\mathfrak p)\log{\rm N}\mathfrak p .
\]

## 比较最大密度与平均密度

先在完整的 \(D\) 次表中以重数 \(m_l=D+1-|\nu_l|\) 计算 \(A_i\)，只会增大上界。对 \(q={\rm N}\mathfrak p^l\)，忽略 2 和 3 的上方素理想时，条件 \(\rho_i-\rho_j\in\mathfrak p^l\) 在三维指标格上是一个指数 \(q\) 的格陪集。这是因为 \(1,\alpha,\alpha^2\) 的判别式为 \(-108\)，且 3 可逆。格最短长度至少 \(c q^{1/3}\)，由非零差的范数可知。由 Minkowski 第二定理，覆盖半径至多 \(Cq^{1/3}\)，取 Voronoi 基本域即可用这个量控制直径的常数倍。

非对角贡献要求 \(q\le C_0 D^3\)。在四面体 \(\nu\ge0,\ |\nu|\le r\) 中计数，任意两陪集的计数之差至多
\(O(1+r^2/q^{2/3})\)，由边界厚度 \(O(q^{1/3})\) 的体积除以 \(q\) 得到。对 \(r=0,\ldots,D\) 求和恢复重数，再删去中心项，各中心的非对角计数之差为
\[
 O(D+D^3/q^{2/3}).
\]
对全部素理想幂 \(q\le C_0D^3\) 以 \(\log{\rm N}\mathfrak p\) 加权求和得到 \(O(D^4)\)，用有理素数幂的 Chebyshev 界及分部求和即可。2 和 3 上方的有限多个素理想直接以最短距离打包，第 \(l\) 层至多 \(O(D+D^4/q)\)，总计也为 \(O(D^4)\)。

于是最大值的加权和与按中心重数平均的加权和相差 \(O(D^4)\)。后者除以 3 后至多为 \(\binom{D+4}4\log D+O(D^4)\)，因每个非零差的三个共轭模都至多 \(O(D)\)。又 \(D\sum L(\mathfrak p)\log{\rm N}\mathfrak p=O(D^4)\)，由同一个素理想幂范围得到。小 \(D\) 单列处理。综上，总代价至多 \(k\log D+O(k+1)\)，即得逐阶界。

## 为什么上界也匹配

记 \(a_{\mathfrak p,k}=v_{\mathfrak p}(b_{\mathfrak p,k})\)。上面构造给
\(a_{\mathfrak p,k}\le E(\mathfrak p)-v_{\mathfrak p}(k!)\)。
对 \(p\nmid6\) 和 \(\mathfrak p\mid p\)，每层 \(q=({\rm N}\mathfrak p)^l\le C_0D^3\) 的完整表非对角计数至多
\[
 \frac{\binom{D+4}4}{q}+O(D+D^3/q^{2/3})
 \le\lfloor k/p^l\rfloor+O(D+D^3/q^{2/3}).
\]
第一步是取全部陪集的计数平均再用上面的偏差界，第二步用 \(q\ge p^l,\ \binom{D+4}4-k=O(D^3)\)。因此 \(A_i\) 中主项逐层被 \(v_{\mathfrak p}(k!)\) 抵消。2 和 3 仍单列。累积其余误差得到
\[
 \tfrac13\sum_{\mathfrak p}\max(0,a_{\mathfrak p,k})\log{\rm N}\mathfrak p=O(k+1).
\]
最后将此式对 \(k<N\) 求和，用各层赋值和等于行列式赋值，以及前文的行列式范数估计，得分母代价总和的等式。
