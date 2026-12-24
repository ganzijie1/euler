# \(p\)-进 Schanuel 对 Euler 常数路线的边界

OpenAI 的 \(p\)-进 Schanuel 版本处理的是收敛圆盘内的输入
\[
z_1,\ldots,z_n
\]
和
\[
\exp_p(z_1),\ldots,\exp_p(z_n).
\]
它给出这些有限指数数据的超越次数下界。

Morita 或 Diamond 归一化的 \(p\)-进 Euler 常数 \(\gamma_p\) 的自然定义却是单位平均或 Gamma 函数导数，例如
\[
\gamma_p=-\left.\frac{d}{ds}\right|_{s=0}
\left(
\frac p{p-1}\lim_{k\to\infty}p^{-k}
\sum_{\substack{1\le j<p^k\\p\nmid j}}
\exp_p(s\log_p j)
\right).
\]
这里的 \(\gamma_p\) 是一个极限的导数。它没有被表示成有限个代数 \(p\)-进输入及其指数的代数函数。

因此，\(p\)-进 Schanuel 不能直接推出 \(\gamma_p\) 的超越性，也不能把复数 \(\gamma\) 与各个 \(\gamma_p\) 识别为同一个全局数值。两者之间还缺少以下比较。

1. 复端指数周期与 \(p\)-进单位平均之间的共同模型。
2. Gamma 导数的归一化和 Frobenius 标记之间的兼容性。
3. 该兼容性在有理性假设 \(\gamma\in\mathbb Q\) 下产生非零代数关系的证明。

已有局部计算说明 \(p\)-进 Frobenius 斜率
\[
a_p=\frac{2p}{p-1}\Gamma'_p(0)
\]
能检验一个候选全球标记。它仍然不能把实端斜率 \(-2\gamma\) 与 \(a_p\) 直接等同。

所以同时接受复 Schanuel 和 \(p\)-进 Schanuel，仍然需要指数动机的全球比较定理才能触及 \(\gamma\) 的无理性。

