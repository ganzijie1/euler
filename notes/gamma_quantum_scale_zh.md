# 过收敛参数的 Gamma 导数公式

设 \(p=2,3\)。记 \(\log_p p=0\)，对根单位也取零。对[解析乘子](gamma_quantum_canonical_zh.md)中的参数有
\[
 \log_p c_*=\frac{2p}{p-1}\Gamma'_p(0),\qquad
 c_*=-p^{2/(p-1)}\exp_p\left(\frac{2p}{p-1}\Gamma'_p(0)\right).
\]
右侧在 p 为 3 时正好使用了[射影直线量子联络](gamma_quantum_line_zh.md)的 Frobenius 特征斜率。对 p 为 2，以下计算只使用单位乘积的极限。

## 求导

由 \(H(0)=0\) 和差分方程，
\[
 \log_p c_*=\lim_{k\to\infty}
 \frac1{p^k}\sum_{i=0}^{p^k-1}
 \log_p(12(12i+1)(12i+5)).
\]
写 \(u\) 为 2 和 3 中不同于 p 的那个素数。模 12 的剩余类 \(1,5\) 与 \(11,7\) 通过 \(j\mapsto12p^k-j\) 配对，两边的对数和之差除以 \(p^k\) 后趋于零。确实展开 \(\log_p(1-12p^k/j)\)，二阶以上项除后趋零，一阶项涉及 \(\sum_i(12i+a)^{-1}\)，对 \(a=1,5\) 都趋于零。对任意固定精度只需按 i 的剩余类分组，每组项数可被任意高的 p 幂整除。

令 \(d_p=\lim_{k\to\infty}p^{-k}\sum_{1\le i<p^k,\ p\nmid i}\log_p i\)。由 Morita 定义即 \(d_p=\Gamma'_p(0)\)。也可用单位乘积分块直接算极限。对任意固定正整数 m，将上限改为 \(mp^k\) 而保留原分母 \(p^k\)，极限为 \(md_p\)，平移每一块的误差仍按倒数和估计。减去 u 的倍数，得到
\[
 \log_p c_*=\log_p12+
 6\left((1-1/u)d_p-\frac1u(1-1/p)\log_p u\right).
\]
两种情形中对数项都抵消，给出第一式。由 \(60/p^{2/(p-1)}\) 在模 4 或模 3 下为负一，结合解析乘子的构造即得第二式。
