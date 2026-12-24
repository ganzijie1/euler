# 欧拉常数无理性研究记录 2026 年 12 月 22 日

尚未证明欧拉–马歇罗尼常数 \(\gamma\) 无理。下面列出本轮可复核的研究推导、计算和缺口。没有对首创性作判断。

## 张量算术几何能用在哪里

[OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)在引言中明确指出，张量算术几何通过周期估计进入论证。它把复数写成对数路径积分，比较代数关系和路径的算术轨道。对 \(\gamma\)，[指数动机中的缺口](gamma_openai_gap_matrix_zh.md)是零值关系能否沿非平凡平移保持。若 \(\gamma=u/v\) 而 \(vX-u=0\) 在 \(X=\gamma+b\) 也成立，便有 \(vb=0\)。单点保持本身还缺证明。

用 Schanuel 不等式可推出[素数的 \(\gamma\) 次幂判据](gamma_schanuel_prime_powers_zh.md)和[双伽马函数差值的独立性](gamma_schanuel_digamma_zh.md)。差值消掉了 \(\gamma\)。[保留常数的乘积判据](gamma_schanuel_digamma_product_zh.md)把无理性化成混合指数值的超越性，尚缺独立的超越性证明。

## 三项具体结果

1. [素数幂的次数下界](gamma_schanuel_degree_zh.md)使用六指数定理和此前的[一千万位检验](gamma_ten_million_bound_zh.md)。任意三个不同素数中，至少一个 \(p^\gamma\) 是超越数或代数次数大于 \(10^{10000000}\) 的数。此处无需 Schanuel。
2. 一族 [Binet 正多项式逼近](gamma_pollaczek_optimal_zh.md)在实数端有指数小误差，但其[典型既约分母](gamma_pollaczek_asymptotic_zh.md)的对数约为 \(2n\log n\)。[二次幂轨道](gamma_pollaczek_dyadic_large_zh.md)另有独立下界。改用[整数值原函数](gamma_pollaczek_primitive_zh.md)时，分母降低，绝对误差又受到限制。
3. [有理矩阵的广义特征值](gamma_gompertz_shift_law_zh.md)从上方同时逼近 \(\gamma\)。[矩形矩阵的整除性](gamma_gompertz_rectangle_zh.md)和[公因子比较](gamma_gompertz_fibres_zh.md)给出[每个维数只有一个候选的整数判据](gamma_gompertz_single_zh.md)。[核验程序](verify_gamma_gompertz_single.py)在 \(n=4,8,\ldots,32\) 全部通过。

## 尚待解决的步骤

在最后一个判据中，若 \(\gamma\) 有理，充分大时未通过且候选固定。若 \(\gamma\) 无理，[通过下标的上密度至少为 \(13/49\)](gamma_gompertz_persistence_zh.md)。需要从递推、整除或周期关系中独立排除永久固定。任何有限次数的通过都无法完成此步。
