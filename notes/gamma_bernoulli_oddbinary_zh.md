# 二元有理二次型与整数权重

取[有理矩阵](gamma_bernoulli_oddrational_zh.md)产生的二元型 \(T_N(s,a)\)，即把右端约束向量改成 \((s,a,0,\ldots,0)^t\)。写 \(\epsilon_N=\log N/N^2\)。则
\[
 T_N(s,a)\asymp (s\gamma-a)^2+s^2\epsilon_N^2 .
\]
这是前篇的齐次形式，\(s=0\) 由连续性得到。对整数 \(s,a\) 若要求节点权重也为整数，相应最小值仍与 \(T_N(s,a)\) 同阶。

## 取整

先按前篇构造质量一的实初始解。它具有 \([L]+(1-T_3)P\) 的形式，\(P\) 的质量为整数。按[端点取整](gamma_bernoulli_oddendpoint_zh.md)在第一条一阶差分及全部二阶差分上取整，\(L^2(x\,dx)\) 的误差为 \(O(N^{-2})\)，因为新增的指数和由 \(O(e^{-Ax}(x+Nx^2))\) 控制。因此得到质量 \(s\) 的整数初始解，其范数为 \(O(|s|\epsilon_N)\)。调和项距 \(a\) 至多 \(O(|s|\epsilon_N+|s\gamma-a|)\)。

用前篇的有界修正方向在实数上补齐差值，仍按同一方法取整，保留零质量和零赋值。此时投影差距为 \(O(N^{-3})\)，因为新增的绝对积分由 \(\int O(e^{-Ax}(x+Nx^2))g(x)dx\) 控制。最后对这个网格余量用[二次型精确修正](gamma_bernoulli_oddgram_zh.md)，其范数为 \(O(\sqrt N N^{-3})+e^{-\Omega(\sqrt N)}\)。对非零整数对该误差在所需范围内。

## 两个极小值

将 \(T_N\) 开方后在 \(\mathbb Z^2\) 上取逐次极小值 \(\mu_1,\mu_2\)。有
\[
 \mu_1\mu_2\asymp\epsilon_N.
\]
由二元格的面积公式或 Gauss 约化即得。若 \(\gamma\) 有理，第一极小方向最终为固定有理斜率，\(\mu_1\asymp\epsilon_N\)，\(\mu_2\asymp1\)。若 \(\gamma\) 无理，则 \(\mu_1/\epsilon_N\to\infty\)，因为有界子列会给出分母有界的有理逼近。因此无理性等价于 \(\mu_2\to0\)。

还可用更稀疏的检验。无理性等价于 \(\limsup\mu_1/\sqrt{\epsilon_N}>0\)。事实上若比值趋于零，相邻 \(N,N+6\) 的最短整数向量行列式绝对值为 \(o(1)\)，因为每个的首坐标为 \(o(1/\sqrt{\epsilon_N})\)，误差为 \(o(\sqrt{\epsilon_N})\)。于是最短方向最终相同，给出有理性。反向由有理情形的估计立即得到。

[有理矩阵](verify_gamma_bernoulli_oddrational.py)与[二元型约化](verify_gamma_bernoulli_oddbinary.py)的有限样本中，\(N=27,39,51\) 时最短方向对应 \(4/7\)，从 63 至 171 的八个取样点对应 \(15/26\)。\(N=147\) 时，实数中心的最简分母有 6108 个二进制位。此计算不能判定无限次换向。
