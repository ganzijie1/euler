# 每个大素数对应一整组逼近欧拉常数的独立对数周期

给定充分大的素数 q，取大于 \(q/2\) 的最小素数 a，令 \(m=q-a+1\)。由素数定理 \(a\sim m\sim q/2\)。在节点 \(a,\ldots,q\) 上取[移位矩阵](gamma_ein_shift_log_zh.md)，以下用节点坐标。定义
\[
 A_{q,j}=H_{a+j}-(\log P\,\mathbf1)_j,\qquad 0\le j<m .
\]
有
\[
 0<(-1)^j(A_{q,j}-\gamma)
 \le \frac{\mathrm B(a,m)}{\binom m{j+1}}
 \le \exp(-q\log2+o(q)).
\]
所有这些数连同 1 在代数数域上线性无关。采用[OpenAI 预印本](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)的代数数对数独立性结论，则所有这些数联合代数独立。计至 \(q\le X\) 的逼近值数目渐近为 \(X^2/(4\log X)\)。

## 各行的误差

[首行的正积分](gamma_ein_shift_log_zh.md)中将起点改为 a，长度改为 m。节点上的预解式从第二行起按 \(-(a+j)/t\) 递推误差，故
\[
 (-1)^j(A_{q,j}-\gamma)
 =(a)_{j+1}\int_0^\infty
 \frac{t^{m-1-j}}{D(t)}
 \int_0^1 y^{a-1}(1-y)^m e^{-t(1-y)}dy\,dt ,
 \quad D(t)=\sum_{k=0}^m\binom mk(a)_k t^{m-k}.
\]
分母只取 \(k=j+1\) 项，再对 t 积分给出上界。

## 全部对数的独立性

D 在 a 处满足 Eisenstein 判别法，因为 \(q<2a\)，常数项 \((a)_m\) 在 a 处赋值恰为 1，且各个非首项均被 a 整除。因此伽罗瓦群在所有特征值上传递。另一方面 \((a)_m\) 恰含一次 q，D 的一次系数为 \(m(a)_{m-1}\)，是 q 处单位。故在任何 q 上方素位，恰一个特征值有正赋值，其余为单位。转动素位可逐一选中每个特征值。所有较早的组在这些素位都是单位。对有限个组从最大的 q 反向消元，得到全部特征值的乘法独立性。

各组的对数向量到 \(\log P\,\mathbf1\) 的变换矩阵以各谱投影作用于全 1 向量为列。因 \(\mathbf1,P\mathbf1,\ldots,P^{m-1}\mathbf1\) 对应下降阶乘，此向量为循环向量，故变换矩阵可逆。于是按[对数线性形式的论证](gamma_ein_shift_schanuel_zh.md)，由 Baker 定理得到线性无关，在 Schanuel 条件下得到联合代数独立。

这里 q 只需大于所有前组的末节点。相邻组的节点区间可以相交。

[复球算术核验](check_gamma_ein_shift_log.py)通过特征值隔离和 Vandermonde 方程计算各行的主对数。\(5\le q<80\) 的素数组中，378 个行坐标全部满足相应符号与 Beta 上界。另取 \(m=a=2,4,8,16,32\) 作方阵首行测试，误差与渐近主项的比值分别约为 1.208982、1.106997、1.054444、1.027524、1.013849。
