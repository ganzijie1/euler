# 双极限逼近的分母障碍与指数矩的条件归约

## 结论范围

尚未推出 \(\gamma\) 无理。[周期轨道方法](gamma_openai_period_scope_zh.md)中的普通周期比较无法直接处理无穷远的快速衰减标记。现有两种检验分别尝试寻找局部标记之间的联系，以及用普通周期的独立性约束指数积分。

## 两处逼近

[短区间](gamma_quantum_convblocks_zh.md)和[递推](gamma_quantum_convfixed_zh.md)给出每 \(2p\) 个连续下标中一个赋值合适的卷积项。由此[构造](gamma_quantum_convall_zh.md)同一组有理数 \(T_n\)，每个固定素数 \(p\ge5\) 下都有
\[
 T_n\to\gamma\quad(\mathbb R),\qquad
 T_n\to-\frac{p}{p-1}\Gamma'_p(0)\quad(\mathbb Q_p).
\]
后一极限在 \(p\mathbb Z_p\) 内。若能证明实数极限有理时与无限多个这样的局部极限相同，则该有理数只能为零。文末的二项分布例子说明只用递推及收敛速度无法完成这一步。

[分母与振荡](gamma_quantum_convtwo_zh.md)还给出对首个构造的限制。设 \(D_n\) 为最简分母，则任意固定 \(M>0\) 有
\[
 \#\{n\le X:D_n|T_n-\gamma|\le M\}=o_{p,M}(X^{1/p}).
\]
这个上界无法保证存在使乘积非零且趋于零的子列。

## 指数积分

在[联合独立性前提](gamma_iterated_primefamily_zh.md)下，对
\(\int_0^\infty a e^{-ax}\log^n x\,dx/n!\) 作[向量场](gamma_iterated_lie_zh.md)和[混合阶数](gamma_iterated_mixedlie_zh.md)分析。[最小仿射空间](gamma_iterated_affine_zh.md)刻画了哪些尺度集合可承载关系。若 \(\gamma\) 代数，最小空间恰为原点，这与当前得到的约束相容。
