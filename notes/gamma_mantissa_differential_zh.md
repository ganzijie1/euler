# 调和数生成函数在临界半径上没有线性微分关系

沿用[轨道估计](gamma_mantissa_orbit_zh.md)，设最高调和权重 \(D>0\)。记 \(R=2^{-D}\)，\(\mathcal K_R\) 为所有收敛半径严格大于 \(R\) 的 \(\mathbb C_p\) 系数幂级数的分式域。则 \(\mathcal G_P\) 的各阶导数连同零阶在 \(\mathcal K_R\) 上线性无关。因此 \(\mathcal G_P\) 在 \(\mathcal K_R\) 上超越。

## 取极限

反设存在关系，以 \(\theta=z\,d/dz\) 表示，清除系数分母及公共的 \(z\) 幂后，得到
\[
 \sum_{i=0}^l A_i(z)\theta^i\mathcal G_P(z)=0,\qquad
 A_i=\sum_{a\ge0}A_{i,a}z^a,\quad Q_a(X)=\sum_i A_{i,a}X^i,\quad Q_0\ne0.
\]
记原系数为 \(g_m\)。则 \(\sum_{a=0}^m Q_a(m-a)g_{m-a}=0\)。乘 \(p^{Dk_m}\)，其中 \(k_m=\lfloor m\log_p2\rfloor\)。第 \(a\) 项的绝对值至多为常数乘 \(\max_i|A_{i,a}|_p R^a\)，随 \(a\) 一致指数下降。

将[跳跃函数](gamma_mantissa_jump_zh.md)的定义扩展到所有整数 \(j\)，即 \(F_{j,r}(u)=F_{0,r}(2^ju)\)。沿某个固定 \(m\bmod p-1\) 的剩余类选取 \(m\to\infty\)，使 \(m\to w\) 于 \(\mathbb Z_p\)，\(2^m\to v\) 于 \(\mathbb Z_p^\times\)，\(u_m=2^mp^{-k_m}\to u\) 于实数。由[等分布](gamma_mantissa_orbit_zh.md)可任取 \(w\) 和任意共同连续点 \(u\in(1,p)\)，其中 \(v\) 由 \(w\) 与所选剩余类决定。逐项取极限得到
\[
 \sum_{a\ge0} Q_a(w-a)
 P_D\big(w-a,2^{-a}v,(F_{j-a,r}(u))_{j,r}\big)=0 .
\]
这里固定 \(a\) 时直接按层 \(k_m\) 截断，所以没有切换实数尾数区间产生的额外系数。

## 取跳跃

选 \(w\) 使 \(Q_0(w)\ne0\) 且 \(P_D(w,v,Y)\) 保持原有的调和单项式支撑，由[轨道估计](gamma_mantissa_orbit_zh.md)中解析系数非消失的证明可知可取。令 \(J\) 为 \(P_D\) 实际使用的最大下标 \(j\)，\(r_0\) 是该下标处的最小阶数。

取 \(z_b=c_b/(2^Jp^b)\in(1,p)\)，其中 \((c_b,2p)=1\)。上式的收敛在 \(u\) 上一致，由 \(F_{j-a,r}(u)\) 的 \(p\) 进绝对值为 \(O(2^{-ar})\) 可见。故在 \(z_b\) 的左右极限均为零。对 \(a\ge1\)，全部下标均严格小于 \(J\)，在此点没有跳跃。对 \(a=0\)，只有下标 \(J\) 的坐标可能跳跃，幅度为 \((p^b/c_b)^r\)。

将两侧之差除以 \(Q_0(w)(p^b/c_b)^{r_0}\)，令 \(b\to\infty\) 使 \(z_b\) 趋于任意共同连续点 \(u_0\)。则
\[
 \partial_{J,r_0}P_D(w,v,F(u_0))=0.
\]
非零偏导与[几乎处处的代数独立结论](gamma_mantissa_jump_zh.md)矛盾。最后，若函数代数，则其生成的有限扩域对微分封闭，各阶导数必有线性关系。
