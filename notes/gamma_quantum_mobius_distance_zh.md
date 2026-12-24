# 低维匹配与主单位对数的距离

固定奇素数 \(p\)，有限扩张 \(K/\mathbb Q_p\)，\(\lambda\in\mathbb Z_p^\times\)，记 \(U_K=1+\mathfrak m_K\)。给定 \(1\le d<p,\ N\ge d\)。下列条件等价。

1. 存在维数至多为 \(d\) 的连续 \(\mathbb Z_p\) 表示，系数在 \(K\)，某个矩阵系数的前 \(N\) 阶导数及函数值逐项与 \(\lambda^j\) 模 \(p\) 相等。
2. 存在 \(a\in U_K\)，满足 \(v_p(\log a-\lambda)\ge1/d\)。
3. 同一个这样的表示及矩阵系数可以匹配所有阶模 \(p\) 的导数。

取 \(\lambda=(p-1)b\)，这正是[修正阶乘样本](gamma_quantum_mobius_twist_zh.md)的模 \(p\) 匹配问题。

## 从表示取范数

沿用[特征多项式估计](gamma_quantum_mobius_abelian_zh.md)。设实际维数为 \(m\le d\)。由
\[
 \prod_{i=1}^m\frac{|\lambda-\log\beta_i|_p}{\max(1,|\log\beta_i|_p)}
 \le p^{-1}
\]
知至少一个 \(\beta\) 满足 \(v_p(\log\beta-\lambda)\ge1/m\)。这里 \(\beta\) 是主单位。设 \(E=K(\beta),\ s=[E:K]\le m\)。因 \(p\nmid s\)，可以取
\[
 a=\operatorname{Norm}_{E/K}(\beta)^{1/s}\in U_K
\]
（主单位上的 \(\mathbb Z_p\) 幂）。对数取迹并除以 \(s\)，共轭保持赋值，故 \(a\) 满足第二条。

## 从主单位构造表示

写 \(\alpha=\log a,\ \delta=\lambda-\alpha\)，则 \(\alpha\) 为单位。考虑函数
\[
 a^t\sum_{j=0}^{d-1}\delta^j t^j/j!.
\]
它是连续乘法特征与 \(d\) 维幂零矩阵指数的矩阵系数之积，仍是 \(d\) 维表示的矩阵系数。第 \(n\) 阶导数在零点与 \(\lambda^n\) 之差只涉及二项展开中含 \(\delta^j,\ j\ge d\) 的项，均被 \(p\) 整除。第三条推出第一条是直接的。

## 维数的三种可能

若 \(d<p-1\)，有 \(v_p(\delta)>1/(p-1)\)，用 \(a\exp(\delta)\) 即可得到对数恰为 \(\lambda\) 的主单位。因此全部阶模 \(p\) 的最小维数只有 \(1,p-1,p\) 三种可能。最后一种上界由[循环矩阵构造](gamma_quantum_mobius_rank_zh.md)得到。在任一固定的 \(K\) 上，更换有理单位斜率也不会改变答案，因为取 \(\mathbb Z_p^\times\) 幂可在两个斜率间转换。

这说明该模 \(p\) 条件对所有单位斜率完全一致。若要借此排除 \(\gamma=b\)，还须有依赖实端等式的理由，迫使相应表示在受限的域上出现。
