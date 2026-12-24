# 固定平方对数根次下的解析变化

取 \(L=\log X,\ M=\lceil L^2\rceil\)，沿用[有限代数乘积](gamma_cm_dickmanprimebase_zh.md)。对任意实数 \(\lambda\)，存在固定的代数数自同构 \(\sigma\)，固定所有单位根，满足对每个整数 n，
\[
 \lim_{X\to\infty}\frac{\sigma^n B(X,M)}{B(X,M)}
 =\exp\left(\tfrac12\operatorname{Ein}(-in\lambda)\right).
\]

## 选择相位

对每个素数 p 取最接近 \(\lambda(\log p)^2/(2\pi)\) 的偶整数 \(k_p\)。在全部根次 m 上指定 \(p^{-1/m}\) 的相位为 \(e^{2\pi i k_p/m}\)。这是相容的。具体地，在全体单位根生成域上，若一个正实根式单项式 \(\alpha=\prod p^{a_p/m}\) 属于该域，则它生成的实数域是有限阿贝尔扩张，全部共轭为实数。又 \(\alpha^m\) 有理，故全部共轭只能为 \(\pm\alpha\)，从而 \(\alpha^2\) 有理。于是 m 整除每个 \(2a_p\)，指定相位的乘积等于 1。有限多个根式的不同单项式若比值不在基域，则属于不同的 Galois 特征空间，故上述检查保留全部代数关系。各有限层相容，最后延拓至代数闭包。

## 极限

对比值按各因子对数展开，二次及以上项因固定 p 时相位趋于 1，由支配收敛消失。一次项可将 \(p^{-1/M}\) 换成 1，总代价 \(O(L/M)\)。舍入误差为 \(O_n((\log L)/M)\)。故剩余
\[
 \sum_{p\le X}\frac{1-\exp(in\lambda(\log p/L)^2)}p
 \to\int_0^1\frac{1-e^{in\lambda t^2}}{t}\,dt
 =\tfrac12\operatorname{Ein}(-in\lambda).
\]
极限由 \(\sum_{p\le X}\log p/p=\log X+O(1)\) 作分部求和得到。自变量由 n 延拓成复数后的有限指数和也在紧集上一致收敛。此处复数延拓只针对显式相位函数，只有整数 n 使用了数域自同构。

这组相位对紧邻根次路径相当稳定，但若令 \(M/L^2\to\infty\)，原来的变化趋于恒等。它不满足[全路径相容条件](gamma_cm_dickmanprimepaths_zh.md)。
