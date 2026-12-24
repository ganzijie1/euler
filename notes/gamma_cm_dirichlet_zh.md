# 原始奇特征的对数导数

以下采用 [Long 与 Le Blanc 定理 9.2](https://hexagonmath.org/pdf/2612.01535v1#page=25) 的全部假设，包括其中对 OpenAI 预印本结论的使用。记 \(E=\operatorname{ecl}(\varnothing)\)。对每个原始奇 Dirichlet 特征 \(\chi\) 定义
\[
 U_\chi=L'(1,\chi)/L(1,\chi),\qquad
 V_\chi=U_\chi-\gamma.
\]
则所有 \(V_\chi\) 连同所有大于 1 的奇数阶 zeta 值在 \(E\) 上指数代数独立。

## 共同行

从 [Dirichlet 函数方程](https://dlmf.nist.gov/25.15) 和 [Hurwitz zeta 在零点的导数](https://dlmf.nist.gov/25.11#E18) 得到，若导子为 \(q\)，
\[
 U_\chi=\gamma+\log(2\pi/q)-\frac{L'(0,\bar\chi)}{L(0,\bar\chi)}
 =\gamma+\log(2\pi)-
 \frac{\sum_{a=1}^{q-1}\bar\chi(a)\log\Gamma(a/q)}{L(0,\bar\chi)} .
\]
第一步的 Gamma 两项用 \(\psi(1)=-\gamma,\ \psi(1/2)=-\gamma-2\log2\)。第二步中 \(q^{-s}\) 的导数贡献抵消 \(-\log q\)，常数项因非主特征而消失。

## 选择指数导子

取有限个特征，令 \(N\) 是各导子的公倍数。对 \(u\in(\mathbb Z/N)^\times\) 可取指数导子 \(\partial_u\) 使奇数阶 zeta 值的导数为零，并在所有相关的有理参数上满足
\[
 \partial_u\log\Gamma(a/q)=\{ua/q\}-a/q .
\]
这里仅需指定有限个 zeta 值。由定理 9.2，投影权重独立的 Gamma 基与这些 zeta 值的指数微分独立。对基指定值并延拓到指数微分空间的基，其他 Gamma 值由清分母后的单项式关系确定，权重常数列的差为零。因此上述赋值相容。对 zeta 变量也可单独指定对偶导子。

用 \(\sum\bar\chi(a)a/q=-L(0,\bar\chi)\)，在求和中按乘 \(u\) 置换下标得到
\[
 \partial_u V_\chi=\chi(u)-1 .
\]
不同原始特征诱导出互异非平凡特征。由特征正交性，这些列线性无关。故对应指数微分独立，得到结论。

## 还缺少哪个方向

全部 \(U_\chi-U_{\chi_0}\)（排除固定下标）同样在 \(E\) 上指数代数独立。若 \(\gamma\in E\)，全部 \(U_\chi\) 在 \(E\) 上指数代数独立。因此找到这些 \(U_\chi\) 中任一非平凡的指数代数依赖便足以排除 \(\gamma\) 有理。但差值空间的独立性已经排除了仅靠消去共同常数的关系。
