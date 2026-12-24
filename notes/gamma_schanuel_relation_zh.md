# Schanuel 与欧拉常数的关系

Schanuel 主要控制
\[
 z_1,\ldots,z_m,\ e^{z_1},\ldots,e^{z_m}
\]
的代数独立性。欧拉常数
\[
 \gamma=\lim_{n\to\infty}(H_n-\log n)
\]
或
\[
 \gamma=\int_0^\infty\left(\frac1{e^x-1}-\frac{e^{-x}}x\right)\,dx
\]
不是有限个代数点的对数或指数值的表达式。它却是广义指数周期，Fresán–Jossen 已构造二维欧拉–马歇罗尼动机 \(M(\gamma)\)。即使假设 Schanuel，也没有一个标准推理把这个指数相对上同调对象纳入其结论。

因此“先证明 Schanuel，再立即得到 \(\gamma\) 无理”仍缺少额外桥接定理。已知的正确桥梁是指数周期猜想，它对 \(M(\gamma)\) 预测 \(\gamma\) 与 \(2\pi i\) 代数独立。当前没有把普通 Schanuel 推出该指数周期猜想的定理。

具体的动机构造和 OpenAI 周期方法的范围比较见[文献中的欧拉–马歇罗尼动机](gamma_exponential_motive_exact_zh.md)与[OpenAI 周期轨道定理的适用范围](gamma_openai_period_scope_zh.md)。

这也解释了为什么当前阶乘格路线仍然独立研究 \(\gamma\)。它控制的是
\[
 eE_1(1),\quad \operatorname{Ein}(1),\quad
 \text{阶乘同余}
\]
之间的混合算术，而普通 Schanuel 不直接提供这些局部同余估计。
