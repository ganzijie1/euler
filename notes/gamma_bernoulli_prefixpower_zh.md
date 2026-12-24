# 乘积为 \(2^N\) 的单列检验

取 \(N=2^j,\ Q=N/\sqrt{\log N},\ B=N\sqrt{\log N}\)。固定充分大的 \(k,C\)。在 \([2^{-k}N,N]\) 内要求整数权重满足
\[
 \#\operatorname{supp}w\le CN/\log N,\quad 0\le W_m\le B,
 \qquad s=\sum w_n>0,\qquad \sum w_nf_n\in\mathbb Z.
\]
下列条件等价。

1. \(\gamma\) 无理。
2. 无穷多个这样的 \(N\) 上，存在一列满足 \(\prod n^{w_n}=2^N\)。
3. 无穷多个这样的 \(N\) 上，对每个整数 \(|t|\le B\) 都存在一列满足 \(\prod n^{w_n}=2^t\)。

## 排除有理数时用到的有限素点

若 \(\gamma=u/v\)，令 \(a=\sum w_nf_n\)。由[前缀界](gamma_bernoulli_prefixbody_zh.md)中的分部求和，
\[
 |s\gamma+N\log2-a|\ll 1/Q.
\]
故 \(\|vN\log2\|\ll_v 1/Q\)。应用 OpenAI 的[曲线周期整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean)，在无穷处用 \(N,vN\log2-m\)，在二进处用 \(N,m\)。两个矩阵的行均线性独立，有限处系数为有理数，且 \(\log2=\int_1^2 dx/x\) 属于曲线周期域。取最近整数 \(m\)。因为 \(|N|_2=1/N\)，乘积至多为 \(O_v(1/Q)\)，小于整数向量高度的 \(-1/2\) 次幂。无穷多解会使某条有理直线包含无穷多个点，迫使 \(v\log2\) 为有理数。因此 2 推出 1。

## 无理情形下同时处理全部目标

对于 \(2^t\) 将[区域坐标](gamma_bernoulli_prefixbody_zh.md)换成
\[
 x=s/Q-t\log2/B,\qquad y=Q(s\gamma+t\log2-a).
\]
原来的内部实现证明仍适用。预留后所需的二进指数改为 \(js-t-kB_0\)。在固定内部紧集且 \(|t|\le B\) 时，\(s=O(Q)\)，故尾项仍是 \(O(1/\log N)\)。

取 \(\gamma\) 的收敛分母 \(q\)，选使 \(Q\ge q\) 的最小大二次幂窗口，故 \(q\le Q\le2q\)。对任意指定 \(t\)，要求 \(2\le x\le4\) 给出长度 \(2Q\) 的质量区间，全部为正。取其中连续 \(q\) 个整数。相应 \(s\gamma+t\log2\) 模一的最大间隙至多 \(3/q\)，因为去掉公共平移后，前 \(q\) 个倍数分别距均匀网格点不超过 \(1/q\)。可取 \(300\le y\le310\)，因为 \(10/Q>3/q\)。矩形 \([2,4]\times[300,310]\) 在 \(k\) 充分大时严格位于区域内部，其中 \((e^8-1)/12<300\)。即得 3，且 3 显然推出 2。

上述曲线周期定理只用于 \(\log2\)。无穷多次成功的证明仍以 \(\gamma\) 有无穷多个收敛分母为前提。
