# 可直接使用二维格点的无理性充分条件

使用[二维投影](gamma_bernoulli_trim_project_zh.md)的记号及[曲线周期子空间定理](gamma_bernoulli_trim_pair_zh.md)的同一输入。设 \(N=2^k,\ m=N\) 或 \(2N\)，\(l,r=N+o(N)\)，令 \(\sigma=2(1+\log(\pi m/N))\)。若 \(\gamma\) 有理，每一个 \(B\ne0\) 且 \(C\equiv RB\bmod M\) 的点都满足
\[
 \log\big(|B|\mathcal N(B,C)\big)+s\log2\ \ge\ (\sigma-4)N-o(N).
\]
这里 \(0\le s<a_l\)。因此无穷多次以固定正比例突破下界就能推出无理性。

事实上取
\[
 V=B U_l+\frac{gC}{D2^{a_r}}.
\]
由同余可知 \(2^s D V\in\mathbb Z\)。由实权重的端点表示，
\[
 |V-B(\gamma+\log m)|\le\mathcal N(B,C)e^{-\sigma N+o(N)}.
\]
两个估计可以同时使用，不要求最小范数的实权重是整数。若 \(\gamma=u/v\) 为有理数，取整数
\[
 q=2^sDv B\log_2m,\quad a=2^sD(vV-uB).
\]
则
\[
 |q|\ |q\log2-a|\ |qa|_2
 \le |B|\,\mathcal N(B,C)\exp(s\log2+(4-\sigma)N+o(N)).
\]
若上式右侧沿子列小于 \(e^{-\epsilon N}\)，则两整数对数高度为 \(O(N)\)，且 \(a/q\to\log 2\)。与子空间定理矛盾。

## 最小范数的阈值

因 \(|B|\le\mathcal N\)，取 \(s=0\) 且 \(m=2N\)，若无穷多个尺度有
\[
 \log\mathcal N_{\min}/N\le\log(2\pi)-1-\epsilon
\]
就已足够。右边在扣除 \(\epsilon\) 前约为 0.83788。[已有样本](gamma_bernoulli_trim_project_zh.md)在 \(N=256,m=512\) 测得约 2.28361，尚未接近。更完整的检验应允许质量 \(|B|\) 远小于 \(\mathcal N\)。
