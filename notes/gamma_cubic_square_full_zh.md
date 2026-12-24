# 平方卷积的分母对数可达全尺度

设大整数 \(M\) 给定，\(w\) 为支撑在 \([1,M]\) 上的整数向量。可选 \(O(\sqrt M)\) 个[零投影向量](gamma_cubic_square_primes_zh.md)的整数线性组合 \(z\)，使
\[
 \|z\|_1=O(M^{3/2}\log M),\quad
 \max\operatorname{supp} z\le 4M+O(\sqrt M),\quad
 \log\operatorname{den} Q(w+z)=(16+o(1))M^2.
\]

对 \(M_j=\lfloor M2^{-j/2}\rfloor\ge M/\log M\) 分别加入[两组下标](gamma_cubic_square_grid_zh.md)，重复下标只保留一次。总下标数由等比级数控制。各尺度的素数区间 \((8M_j^2,16M_j^2)\) 合起来覆盖到 \(16M^2\)，除去最下部 \(O(M^2/\log^2 M)\) 和取整造成的长度合计 \(O(M)\) 的间隙。间隙内所有素数对数之和至多 \(O(M\log M)\)，最下部用素数定理估计。

每个被覆盖的 \(q\) 均大于全部单个下标，且 \(q^2\) 大于全部下标乘积。故 \(qQ\bmod q\) 仍有原交叉项，其他尺度不改变该二次项系数。按原方法独立取值于 \(0,\dots,\lfloor\log M\rfloor\)，可使进入分母的素数对数之和至少为 \((16-o(1))M^2\)。反向用分母整除 \(2L_{(4M+O(\sqrt M))^2}\) 即得。

在[平方卷积的有理假设](gamma_cubic_square_zh.md)下，仍可以额外加入 \(x_*Z_{2R}\) 保证四次逆幂矩的大小。所有扰动保留三个线性投影，故平方误差有固定符号与可控大小，分母却可接近其通用上界。
