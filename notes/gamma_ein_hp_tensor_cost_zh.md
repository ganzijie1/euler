# 极限曲线的 Taylor 行列式

[平均消失阶](gamma_ein_hp_tensor_mean_zh.md)中的极限曲线是在参数 \(t\) 上取三个指数 \(e^{3\lambda_i t}\) 与 \(t\)，其中 \(\lambda=(1,\sqrt[3]2,\sqrt[3]4)\)。这一节计算其前 \(N=\binom{d+4}4\) 个 Taylor 系数的行列式。令
\[
 m_\nu=d+1-|\nu|,\qquad \rho_\nu=3\lambda\cdot\nu,\qquad |\nu|\le d.
\]
矩阵的列为 \(t^h e^{\rho_\nu t}\)，其中 \(0\le h<m_\nu\)，行对应 \(t^k,\ 0\le k<N\)。行列式除符号外为
\[
 \mathcal D_d=\frac{\prod_\nu\prod_{h<m_\nu}h!}{\prod_{k<N}k!}
 \prod_{\nu<\nu'}(\rho_{\nu'}-\rho_\nu)^{m_\nu m_{\nu'}}.
\]
因为第 \(k\) 个系数正是 \((\partial/\partial\rho)^h\rho^k/k!\)，对普通 Vandermonde 行列式合并各组变量即得。

对三次数域的每个嵌入 \(\sigma\)，
\[
 \log|\sigma\mathcal D_d|=-\tfrac32 N^2\log d+O(N^2).
\]
分母对数为 \(\tfrac12N^2\log N+O(N^2)\)，分子的阶乘项为 \(O(d^5\log d)\)。各差的模至多 \(O(d)\)，由数域范数给出下界 \(c/d^2\)。固定 \(\nu\) 和另外两个指标分量，满足 \(|\sigma(\rho_{\nu'}-\rho_\nu)|\le ud\) 的第一分量至多 \(1+O(ud)\)。所以按 \(m_{\nu'}\) 加权的非对角近邻总数为 \(O(N(u+1/d))\)。由 \(c/d^3\) 至 1 对 \(du/u\) 积分，得到归一化距离小于 1 的负对数加权总和为 \(O(N)\)。再按 \(m_\nu\) 求和，差的乘积对数等于 \(\tfrac12N^2\log d+O(N^2)\)，其中减掉对角权重平方和的代价是 \(O(d^5\log d)\)。

因此使 \(b\mathcal D_d\) 为代数整数的正整数 \(b\) 必须满足
\[
 \log b\ge \tfrac32 N^2\log d-O(N^2).
\]
这是对非零代数整数取范数的直接结果。特别是若逐阶乘以正整数 \(b_k\) 使整张 Taylor 矩阵整化，则 \(\sum_{k<N}\log b_k\) 有同一下界。即使只要求行列式整化，平均每单位消失阶的这项对数代价仍至少为 \(3\log d-O(1)\)。

该代价针对指定参数和单项式基。改用导数矩阵会消除行阶乘分母，同时改变复数端估计。这里没有得到一般基变换下的不可能性。
## 局部参数与消失阶分层

若 \(t=\phi(u)=a u+\cdots\)，则新行列式乘以 \(a^{N(N-1)/2}\)。这是截断代入矩阵的对角元乘积。特别是所有切向量固定的换参，其行列式完全相同。若 \(a\) 在数域 \(K\) 中非零，定义 \(S=N(N-1)/2\)，
\[
 B(a)=\frac1{[K:\mathbb Q]}\sum_{\mathfrak p}\max(0,-v_{\mathfrak p}(a^S\mathcal D_d))\log{\rm N}\mathfrak p .
\]
假定 \(K\) 包含三次数域。乘积公式给出
\[
 \frac{B(a)}S+\frac1{[K:\mathbb Q]}\sum_{\sigma:K\to\mathbb C}\log|\sigma a|
 \ \ge\ 3\log d-O(1).
\]
因此若要求各复嵌入下切向量有统一上界，换参后仍有相同主阶的有限处代价。

更精确地，在每个有限处把整数多项式格按消失阶过滤。第 \(k\) 层为前 \(k\) 个系数为零的子格，是饱和子格，可从最后一层逐步选取整基。令首个非零 Taylor 系数在相应秩一商上生成分式理想 \((b_{\mathfrak p,k})\)。适配基使截断矩阵三角化，基变换行列式为单位。因此
\[
 \sum_{k<N} v_{\mathfrak p}(b_{\mathfrak p,k})
 =v_{\mathfrak p}(a^S\mathcal D_d).
\]
这里假定换参系数在 \(K\) 中。取负部并按素理想范数加权，分层后累计的分母代价至少为 \(B(a)\)。这允许在各有限处分别选取适配整基。
