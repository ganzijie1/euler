# 在同一个 Jacobi 空间内叠加不同阶的正解

取充分大的整数 \(N\)，\(H=\lceil N^{0.51}\rceil,\ B=\lfloor N^{0.55}\rfloor\)。沿用[整数 Jacobi 变换](gamma_jacobi_log_zh.md)，取 \(H\le m\le N-H\)，消去所有对数并要求 \(A\in\mathbb Z\)。记格的实张成为 \(V\)。取范数与线性式
\[
 J(R)^2=\int_0^1 R(y)^2\frac{dy}{y},\qquad E(R)=\int_0^1 R(y)\omega_N(y)dy.
\]
在格上 \(E=S\gamma-A\)。下文得到
\[
 \|E|_V\|_{J^*}\asymp\frac{1}{N(\log N)^{3/2}}.
\]
此外有显式有理多项式 \(T_N\) 使
\[
 \|T_N\|_J\asymp\sqrt{\log N},\quad
 \operatorname{dist}_J(T_N,V)=o(1),\quad E(T_N)\gg 1/(N\log N).
\]
若 \(\gamma\) 有理且 \(V_{\rm small}\) 是 \(J\le N\) 的格向量张成空间，则必有
\(\operatorname{dist}_J(T_N,V_{\rm small})\gg\sqrt{\log N}\)。

## 积分上界

对所有次数至多 \(N\) 且 \(y^H\mid R\) 的多项式有 \(\|R\|_\infty\le (N+1)J(R)\)，由平移 Legendre 正交展开得到。逐次用 Markov 不等式在 \([0,1]\) 上给出
\[
 |R(y)|\le(N+1)J(R)(2N^2 y)^H/H! .
\]
为得到 \(H^2/N^2\) 的尺度，采用高阶 Markov 不等式
\(\|R^{(H)}\|_\infty\le2^HN^{2H}\|R\|_\infty/(2H-1)!!\)。
这里也可直接用 Chebyshev 展开，逐项估计，额外因子 \(2(N+1)\) 不影响。事实上 \(T_j'=jU_{j-1}\)，第二类多项式有非负的第一类展开系数，故每阶导数的最大绝对值在 1 达到，在 1 的导数公式由 Chebyshev 微分方程递推得到。于是当 \(0\le y\le y_0=H^2/(100N^2)\) 时有 \(|R(y)|\le e^{-cH}J(R)\)。这一段使用 \(\int\omega_N<1/(N+1)\)。

余下区间 \(y\ge y_0\)，将定义 \(\omega_N\) 时的积分按 \(1-v\le N^{-0.99}\) 分开。其上 \((1-v)(1-y)/y\le100N^{-0.01}\)，补集则有 \(v^N\le e^{-N^{0.01}}\)。故 \(y\omega_N(y)\ll 1/(N\log^2 N)\)。用 Cauchy 不等式与 \(\int_{y_0}^1dy/y=O(\log N)\) 得到所需上界。此上界对下文次数至多 \(2N\) 的多项式同样成立，必要时缩小 \(y_0\) 的常数。

## 明确的目标多项式

定义
\[
 T_N(y)=\sum_{h=H}^B y^h(1-y)^{N+1}/(h\,{\rm B}(h,N+2)).
\]
其系数中的常数因子为 \(\binom{N+h+1}{h}\)，由负二项级数有 \(0\le T_N\le(1-y)^{-1}\)。在 \(y\ge1/2\) 时用 \(\binom{N+h+1}h=e^{o(N)}\) 可见其指数小。因 \(\int T_Ndy/y=\sum 1/h\asymp\log N\)，得 \(J(T_N)\ll\sqrt{\log N}\)。在 \(y\in[y_0,1/2]\) 时，限定 \(1-v\) 在 \([1/(2N),1/N]\)，可见 \(y\omega_N\gg1/(N\log^2N)\)。在 \(y<y_0\) 处各 beta 分布的质量为 \(o(1)\)，因为 \(y_0\ll h/N\)，均值为 \(h/(h+N+2)\)，相对方差 \(O(1/h)\)。故得 \(E(T_N)\) 的下界，同时得到 \(J(T_N)\) 下界。
## 同一空间中的近似

令 \(K\) 为不超过 \(N/8\) 的最大二次幂。对每个 \(H\le h\le B\)，在同一区间 \([K/2,8K]\) 应用[正组合构造](gamma_positive_linear_zh.md)。其中 \(K/h\to\infty\) 且 \(K\le e^h\)。原证明中所有网格步长下界仍成立，误差 \((e^{c_6}h/K)^h\) 可以压过任意固定指数增长因子，最后 \(\log(2K)\le2h\)，故此处可以一致应用。使用该文[连续节点的留数](gamma_positive_density_zh.md)。将结果用 \(N\) 阶 Jacobi 基表示，节点下界保证 \(x^H\mid P\)，前 \(h\) 个正交条件保证只需 \(m\ge h\)。因此所得向量在 \(V\) 中，因为有理权重整体清分母即可满足整数条件。按 \(\int R\,dy/y=1\) 归一化，记为 \(R_h\)。

在 \(x=\log((1-y)/y)\) 坐标，记 \(f_h(x)=y^h(1-y)^{N+2}/{\rm B}(h,N+2)\)。由[Mellin 恒等式](gamma_jacobi_mellin_zh.md)，\(R_h(y)(1-y)\) 是 \(f_h(x+Z)\) 的平均。具体地，每组节点 \(s_i\) 的归一化 Mellin 变换为
\[
 \frac{\Gamma(h-z)\Gamma(N+2+z)}{\Gamma(h)\Gamma(N+2)}
 \prod_i\frac{s_i}{s_i+z}.
\]
故先按各列正质量取混合，再令 \(Z\) 为参数 \(s_i\) 的独立指数变量之和。节点数至多 \(h+2\)，参数至少 \(N/32\)，所以
\(\mathbb E[Ze^{Z/2}]\ll h/N\)。

密度范数 \(L^2((1+e^{-x})dx)\) 恰对应 \(J\)，因为 \(dy/y=-(1-y)dx\)。由
\[
 f_h'=((h+N+2)y-h) f_h,\qquad \|f_h\|_\infty\ll\sqrt h
\]
得该加权范数下 \(\|f_h'\|\ll h^{3/4}\)。后一个上界由峰值处 Stirling 估计给出，求导后平方积分时可用 \(\|f_h\|_\infty f_h\) 控制 \(f_h^2\)。剩余积分等于 Beta\((h,N+2)\) 变量的 \(((h+N+2)y-h)^2/(1-y)\) 期望，改成 Beta\((h,N+1)\) 后用均值和方差得到 \(O(h)\)。向左平移 \(u\ge0\) 使加权范数至多乘 \(e^{u/2}\)。故
\[
 J\left(R_h-\frac{f_h}{1-y}\right)\ll h^{7/4}/N,\qquad
 J\left(\sum_{h=H}^B R_h/h-T_N\right)\ll B^{7/4}/N=o(1).
\]
将积分上界用于差即可得到 \(E|_V\) 的匹配下界。

## 与整数短向量的距离

若 \(\gamma=a/b\)，对 \(J\le N\) 的格向量有 \(|E|\ll(\log N)^{-3/2}<1/b\)，故 \(E\) 在 \(V_{\rm small}\) 上为零。把积分上界用于 \(T_N-R,\ R\in V_{\rm small}\)，便得所述距离下界。

因此若沿无穷多个阶数能证显式 \(T_N\) 到短向量张成空间的距离为 \(o(\sqrt{\log N})\)，即推出无理性。到全实空间的距离估计使用了清分母后任意的实数缩放，尚不能保证短向量张成的空间有此性质。
## 换成同阶整数多项式

可把 \(T_N\) 换成
\[
 Q_N(y)=\sum_{h=H}^B\binom Nh y^h(1-y)^{N-h}.
\]
事实上令 \(g_{h,k}=y^h(1-y)^{k-1}/{\rm B}(h,k)\)。则 \(J(g_{h,k+1}-g_{h,k})\ll h^{3/4}/N\) 对 \(N-h+1\le k\le N+1\) 成立。两项之比为 \((1+h/k)(1-y)\)，在 Beta\((h,k)\) 下均值为 1，方差为 \(O(h/N^2)\)，且 \(g_{h,k}\) 的上确界为 \(O(\sqrt h)\)。将差的平方中一个密度因子换成其上确界即得。逐次求和得到
\[
 J(Q_N-T_N)\ll\sum_{h=H}^B h^{3/4}/N\ll B^{7/4}/N=o(1).
\]
因此全部距离和积分估计保持。\(Q_N\) 对应整数权重 \(w_h=(-1)^h\binom Nh\)，但尚未施加对数条件和调和数整性。



