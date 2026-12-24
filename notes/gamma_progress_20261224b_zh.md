# 指数积分的有理截断与矩阵指数

尚未证明 \(\gamma\) 无理。以下为研究推导，附有可复查的公式与程序。

[固定 Kummer 对象](gamma_kummer_fixedgauge_zh.md)显示，即使算术作用完全不变，移动有理基仍可使实和各局部对数坐标趋于任意指定的整局部值。[多指数的水平换基](gamma_ein_horizontal_exact_zh.md)给出精确首项理想。[指数积分的共同分母](gamma_ein_horizontal_prime_zh.md)给出精确到线性项的对数高度。[单条方向](gamma_ein_horizontal_single_zh.md)则给出首项高度主项 \(\frac12N\log N\)。

在单条方向的插值行列式中，[二项式基](gamma_ein_horizontal_newton_zh.md)给出有理相似矩阵 \(M_n\)，表示节点 \(n,\ldots,2n-1\) 上乘调和数再减微分。其[指数迹](gamma_ein_horizontal_boundary_zh.md)为 \(e^\gamma(n^2+nE(1)+O(1))\)。[有理平移](gamma_ein_horizontal_translate_zh.md)可以改变极限。更精确的是[单个条目](gamma_ein_horizontal_entrysharp_zh.md)
\[
 \frac{(e^{M_n})_{00}}{n e^\gamma}-1\sim
 \frac1{2n\log n\binom{2n}n}.
\]
这提供了一个有限维矩阵指数版本的无理性问题。每个固定有理数 c 若能在无穷多个 n 上给出 \(|(e^{M_n-cI})_{00}-n|\ge\exp(-(\log4-\delta)n)\) 的下界，其中 \(\delta>0\)，即可排除。

[Taylor 截断的最简分母](gamma_ein_horizontal_taylordensity_zh.md)在 \(1\le k=o(n)\) 时对密度一的 n 有对数主项 \((2k-1)n\)，全部 n 上至少 \((1-o(1))nk\)。在[余项足够小时](gamma_ein_horizontal_barrier_zh.md)，直接以此清分母会放大误差。
