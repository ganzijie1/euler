# 沿两个对数的相邻分数观察调和数极限

对 \(\alpha\in(0,1)\) 无理，从 \(0/1,1/1\) 开始，每一步插入中分数，只保留夹住 \(\alpha\) 的一对。记分母为 \(q_j,r_j\)。每一步将其中一个分母替换成两个之和。两种更新均无穷次出现，否则夹住的点为有理数。

**有限聚点判据。** 对实数 \(x\)，两列 \(q_jx,r_jx\bmod1\) 合计只有有限多个聚点，当且仅当
\[
 x\in\mathbb Q+\mathbb Q\alpha.
\]
以分母列刻画圆群中循环子群的相关方法见 [Bíró、Deshouillers、Sós 的工作](https://real.mtak.hu/110616/1/15882896-StudiaScientiarumMathematicarumHungaricaGoodapproximationandcharacterizationofsubgroupsofRZ.pdf#page=10)。以下给出有限聚点情形的直接证明。

写 \(v_j=(q_jx,r_jx)\bmod1\)，更新矩阵为 \(L=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\) 或 \(R=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)\)。若聚点集有限，将每个 \(v_j\) 替换成最近聚点 \(w_j\)。误差趋零，故 \(w_{j+1}-M_j w_j\to0\)，其中 \(M_j\) 为当步矩阵。差只能取有限个值，最终精确为零。取一个无限次出现的状态，两次出现之间包含两种更新。乘积矩阵 \(P\) 行列式为 1、迹大于 2，故 \(P-I\) 可逆。由 \(Pw=w\bmod1\) 知该状态坐标均为有理数。此后所有状态被同一正整数 \(b\) 消去。

故 \(b v_j\to0\)。对每对分母取 \(b q_jx,b r_jx\) 的最近整数 \(u_j,v'_j\)，误差充分小时，最近整数也精确按同样两种更新变换。设相应分子为 \(p_j,s_j\)。由于 \(q_js_j-r_jp_j=1\)，存在固定整数 \(A,B\) 使
\[
 (u_j,v'_j)=A(q_j,r_j)+B(p_j,s_j)
\]
对全部充分大的 \(j\) 成立。除以分母取极限得 \(bx=A+B\alpha\)。反向由 \(|q_j\alpha-p_j|\le1/r_j,\ |r_j\alpha-s_j|\le1/q_j\) 可知聚点包含在分母为 \(b\) 的网格中。

## 只用调和数作观测值

取 \(\alpha=\log2,\log3-1\) 各做一遍。令
\[
 Y_t=t(2H_{t^2}-H_{t^4})=t\gamma+O(1/t).
\]
两次试验中全部 \(Y_{q_j},Y_{r_j}\bmod1\) 的聚点合计为无限集，当且仅当 \(\gamma\) 无理。确实有限时 \(\gamma\) 同时属于两个有理线性空间。它们的交为 \(\mathbb Q\)，因为 \(1,\log2,\log3\) 有理线性无关，这由 Hermite–Lindemann 定理及唯一分解得到。

还可以只检验离零的距离。若对某正整数 \(b\) 两次试验都有
\[
 \limsup_j\max(\|bY_{q_j}\|,\|bY_{r_j}\|)<1/3,
\]
则最近整数更新中误差之和小于 1，同样推出 \(b\gamma\in\mathbb Z\)。所以只需证明每个 \(b\) 至少有一次试验的上极限达到 \(1/3\)。

## 只取普通连分数收敛分母

以 [OpenAI 周期子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 推出的 \(\log2,\log3\) 无理性指数 2 为前提。取 \(0<2\delta<\eta<1\) 且 \(\eta+\delta\le1\)。则 \(\gamma\) 无理等价于沿这两组收敛分母的并集，有无穷多个 \(t\) 满足
\[
 \min_{1\le d\le t^\delta}\|dY_t\|>t^{-\eta}.
\]
若 \(\gamma\) 有理，固定取分母即可，因为 \(\eta<1\)。反设两组最终都不满足。对其中任一组，记分母 \(t_j\) 和分子 \(p_j\)，取整数 \(d_j\le t_j^\delta\) 及最近整数 \(a_j\)，得
\[
 |t_j\gamma-a_j/d_j|\ll t_j^{-\eta}/d_j .
\]
相邻三个分母 \(t_{j-1},t_j,t_{j+1}\) 都是 \(T^{1+o(1)}\)，其中 \(T=t_j\)，且部分商 \(c_{j+1}=T^{o(1)}\)。由 \(t_{j+1}=c_{j+1}t_j+t_{j-1}\)，相应三个 \(a_i/d_i\) 的递推误差乘以这三个分母 \(d_i\) 的积，得到大小为 \(O(T^{2\delta-\eta+o(1)})\) 的整数，因此最终为零。于是有固定有理数 \(A,B\) 使 \(a_j/d_j=At_j+Bp_j\)，得到 \(\gamma=A+B\alpha\)。两组取交即得有理性。

[整数核验](../check_gamma_correlation_farey.py)取 \(2^{32}\le t<2^{1024}\)。分别有 587 和 625 个收敛分母，全部满足
\[
 \min_{1\le d\le t^{1/4}}\|dY_t\|>t^{-1/2}.
\]
这里实际取的上限为 \(2^{1+\lfloor\operatorname{bitlength}(t)/4\rfloor}\)，覆盖所需范围。用 \(S=2^{2176}\) 与 \(g=\lfloor S\gamma\rfloor\) 得 \(|Y_t-tg/S|\le1/t+t/S\)，对最近距离扣除上限乘这一误差后作整数平方比较。对两个对数用同一分辨率的上下端点，只保留相同的连分数前缀。数值检验覆盖 \(\delta=1/5,\eta=1/2\) 的判据，样本的更大分母范围碰到 \(2\delta=\eta\) 的边界，上面的递推证明未覆盖等号。

## 补上边界所需的额外下标

保留无理性指数 2 的前提。对每个固定 \(\kappa>0\)，对上述普通收敛分母 \(t\) 再取
\[
 T=2^s t,\qquad 0\le s\le\lfloor\kappa\log_2t\rfloor .
\]
则 \(\gamma\) 无理等价于无穷多个这样的 \(T\) 通过
\[
 \min_{1\le d\le T^{1/4}}\|dY_T\|>T^{-1/2}.
\]
事实上假定充分大的所有候选都未通过。对每个 \(s\)，有既约分数 \(a_s/d_s\) 满足 \(d_s\le T^{1/4}\) 及
\[
 |T\gamma-a_s/d_s|\le2T^{-1/2}/d_s .
\]
约分不会破坏这一估计。将相邻两式相减，得到
\[
 |2a_s d_{s+1}-a_{s+1}d_s|\ll T^{-1/4},
\]
故最终 \(a_s/d_s=2^sa_0/d_0\)。由 \(d_s\ge d_0/2^s\) 得
\[
 |t\gamma-a_0/d_0|\le2(2^s t)^{-1/2}/d_0 .
\]
取最后一个 \(s\)，有效误差指数升至 \((1+\kappa)/2>2\cdot(1/4)\)，可用上节三个分母的整数递推。反向仍由取固定分母立即得到。

更一般地，若 \(0<\delta<\eta,\ \eta+\delta\le1,\ (1+\kappa)\eta>2\delta\)，同样的论证适用于 \(T^\delta,T^{-\eta}\)。两处严格不等式分别用于相邻倍增和相邻收敛分母。该证明说明为何只添加对数个下标就能进入先前未覆盖的边界。

## 每个收敛分母只加一个下标

在 \(\delta=1/4,\eta=1/2\) 时，只需要 \(t\) 和 \(Mt\)，其中 \(M=2^{\lfloor(\log_2t)/10\rfloor}\)。若都未通过，记近似分数为 \(a/d,a'/d'\)，则
\[
 |Ma d'-a'd|\le 2M t^{-1/2}(Mt)^{1/4}+2t^{1/4}(Mt)^{-1/2}
 \ll t^{-1/8}.
\]
因此 \(a'/d'=Ma/d,\ d'\ge d/M\)，进而 \(|dt\gamma-a|\le 2(Mt)^{-1/2}\ll t^{-11/20}\)。这个指数已经严格超过 \(1/2\)。

一般情形 \(0<\delta<\eta,\ \eta+\delta\le1\)，取 \(0<c<(\eta-\delta)/(1+\delta)\)。从 \(t_0=t\) 开始递推 \(t_{i+1}=2^{\lfloor c\log_2 t_i\rfloor}t_i\)，只需固定步数 \(r\) 使 \((1+c)^r\eta>2\delta\)。上式整数误差为 \(O(t_i^{c(1+\delta)+\delta-\eta})\)，仍趋于零。故只需固定个附加下标。

[同一程序](../check_gamma_correlation_farey.py)对 \(Mt\) 也逐项计算。两组新增检验分别为 587 和 625 次，全部通过。球算术与整数误差检查对放大后的下标仍有效，因为实际扣除了 \(T/S+1/T\) 乘以候选分母上限的误差。
