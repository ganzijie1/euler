# 欧拉常数研究进展｜指数积分的平移与极限关系

接续[连续积分](gamma_progress_20261223o_zh.md)。本轮仍未证明 \(\gamma\) 无理。下列推导需要独立复核。

## 周期路线的关键问题

[Fresán 和 Jossen 第 12.8 节](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf#page=283)给出一个指数动机，其周期包括 \(\gamma\)，并证明对应扩张非平凡。他们在指数周期猜想的前提下推出 \(\gamma\) 和 \(2\pi i\) 代数独立。我没有找到用 [OpenAI 周期预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)直接替换这一前提的依据。

## 通过普通积分逼近

[正多项式逼近](gamma_period_positive_limit_zh.md)把 \(\Gamma(1+s)\) 表成普通参数积分的局部一致极限，可指定[有限处的导数](gamma_period_positive_local_zh.md)并精确保留[整数点的 Gamma 递推](gamma_period_positive_recurrence_zh.md)。[固定底数](gamma_period_rational_fibres_zh.md)的平移与倍角公式冲突。

采用 Schanuel 预印本的结论，[变化素数的构造](gamma_period_moving_prime_zh.md)给出一组代数替换，最终逐个固定每个指定的素数对数，作用于逼近后却得到极限
\[
 e^{4\pi i s}\Gamma(1+s).
\]
它保留反射、递推及 Gauss 乘法公式，在零点的一阶导数由 \(-\gamma\) 变为 \(-\gamma+4\pi i\)。如果所有原有的有理线性关系也保留，就足以推出无理性。缺失的是从各项的代数作用得到极限点的关系保持性。两族近似取平均时已有具体的二阶关系失效例子。

## 整数检验

[Sondow 对数和的判据](gamma_sondow_jump_zh.md)把无理性转为显式整数倍率下到最近整数的距离上极限至少为 \(1/56\) 的问题。仍未证明所需的无穷多次大偏差。

[贝塞尔整数检验](gamma_eleven_million_bound_zh.md)已经完成。若 \(\gamma=u/v,\ v>0\)，则 \(v\ge 2^{36\,541\,309}>10^{11\,000\,000}\)。
