# 欧拉常数研究进展｜余切和、分圆对数与局部代数独立

尚未证明欧拉常数无理。以下为接续[双端消项](gamma_progress_20261223b_zh.md)的研究推导，尤其是局部代数独立性及其定量版本需要独立审阅。没有作首创性判断。

## 实数取样

从 [Bettin–Conrey 余切和](https://arxiv.org/abs/1111.0931)出发，考察[改变尺度后的泰勒级数](gamma_cotangent_orbit_zh.md)和[局部代入的差异](gamma_cotangent_local_zh.md)。用 \(c(x)\) 表示余切和，\(\zeta_N=e^{2\pi i/N}\)。[直接取样](gamma_cotangent_gamma_zh.md)满足
\[
 Y_N=\frac{\pi c(1/N)}N+\log|1-\zeta_N|
 =\gamma+\frac1N-\frac{5\pi^2}{36N^2}+O(N^{-4}).
\]
把单位根升到整数次幂并给 \(\pi\) 相同权重，可得到[显式平移](gamma_cotangent_shift_zh.md)，但第二次迭代会破坏已知关系。[交换作用的相容修正](gamma_cotangent_cocycle_zh.md)都来自一次坐标平移。

## 局部结果

对 \(p\ge5,\ p\nmid N\)，取统一的分圆嵌入，写
\[
 u_N=\lim_{h\to\infty}p^{h-1}\log_p(1-\zeta_{Np^h}).
\]
从[分歧层](gamma_cotangent_ramified_zh.md)与[惯性差值](gamma_cotangent_inertia_zh.md)出发，推得整族 \(u_N\) 在 \(\mathbb Q_p\) 上[代数独立](gamma_cotangent_independence_zh.md)。对固定有限个下标，有[多项式赋值线性上界](gamma_cotangent_linear_zh.md)，还得到[有限层无关系范围](gamma_cotangent_finite_zh.md)和[单变量最佳常数](gamma_cotangent_capacity_zh.md)。[惯性检验](../check_gamma_inertia.py)共 72 组，[剩余域秩检验](../check_gamma_cotangent_rank.py)覆盖六个素数。

## 如何理解这个差距

[驯惯性计算](gamma_cotangent_tame_zh.md)给出实极限为零、Kummer 平移固定非零且局部极限超越的例子。[整数高阶差分](gamma_cotangent_fast_zh.md)甚至可以在保持固定平移时达到指数小的实值。[数值核算](../check_gamma_cotangent_fast.py)覆盖 15 组参数。故不能只凭实端高精度、局部独立性和固定的非零平移，推断实数极限也满足相同的独立性。仍缺一个在特定极限上保持带常数有理关系的比较定理。
