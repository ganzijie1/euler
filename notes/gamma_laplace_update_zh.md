# 从移位比较到十维格的无理性判据

目前没有证明欧拉常数无理。最接近可直接运算的问题在[十维格](gamma_laplace_ten_zh.md)的「计算中直接用十个 Taylor 系数」一节。它只使用有限调和和、有理系数和格基约化。设 \(T_N\) 为该节的缩放检验量，\(N=2^k\)。要推出无理性，仍须在不假设无理性的前提下证明
\[
 \liminf_{k\to\infty} T_{2^k}=0 .
\]
[精确检验](check_gamma_laplace_ten.py)在 \(3\le k\le18\) 检查了基变换和约化不等式。对照实验把近似值固定为 \(q_{2^{18}}\) 后，仍能下降到 \(k=80\) 的 \(2^{-207.482}\) 左右。在固定有理数情形，证明给出的分母奇偶性决定了最终是有界且远离零，还是与 \(N^2\) 同量级。

## 判据的来由

1. [归一化移位](gamma_laplace_shift_zh.md)若允许反复相乘，会吸收全部指数分母。[单条移位路径](gamma_laplace_path_zh.md)给出不同的格。对于 \(\gamma=a/b\) 时出现的 \(e^{at}\)，[只作一次比较](gamma_laplace_once_zh.md)已经需要对数指数 \(\tfrac14 m^2\log m+O_a(m^2)\)。这一步缺少来自真实比较的独立上界。
2. [周期扰动](gamma_laplace_periodic_zh.md)说明有限阶张量等式与移位等式仍允许改变一次项。[正测度](gamma_laplace_positive_zh.md)给出这个变化在有限个移位上能达到的指数尺度。
3. [有界扰动的对偶](gamma_laplace_dual_zh.md)给出只含常数和一次对数积分的逼近。[上下界](gamma_laplace_dual_sharp_zh.md)表明最小绝对积分的负对数与 \(N\sqrt m\) 同阶。[张量方法](gamma_laplace_tensor_rate_zh.md)中，固定符号时这个下界对任意张量个数成立。[正表达式](gamma_laplace_envelope_zh.md)与[整数符号检验](gamma_laplace_sign_zh.md)给出严格单侧逼近，分母尚未达到无理性要求。
4. 对整数系数限制，[局部阶数](gamma_laplace_integer_order_zh.md)和[显式公式](gamma_laplace_order_formula_zh.md)区分了每个固定候选成立与否时的衰减速度。[321 个整数方程组实例](check_gamma_laplace_integer_order.py)核对了边界。
5. 允许首坐标变化后，[有理二次型](gamma_laplace_primitive_zh.md)的原始性条件可简化为[只有一个坐标为奇数](gamma_laplace_parity_zh.md)。仅保留最后五个连续幂次就得到十维版本。

## 复核范围

[单路径检验](check_gamma_laplace_path.py)覆盖 110 组格指数。[正表达式检验](verify_gamma_laplace_positive.py)不依赖求解器。此前的[有限分母证书](gamma_10000_bound_zh.md)仍然只排除 \(10^{10000}\) 以下及等于该数的分母。十维实验与上述有限证书各自有不同的验证范围，都没有给出无限序列上的结论。

