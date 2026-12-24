# 有理斜率时二进单位圆上的全部极点系数

取 \(x=A/(2^s q)>0\)，其中 \(q>1\) 为奇数且 \((A,q)=1\)。令
\[
 B_x(z)=\sum_{m\ge0}H_{\lfloor 2^m x\rfloor}z^m,\qquad
 T=\min\{t>0:2^t\equiv\pm1\bmod q\}.
\]
在二进绝对值下，单位圆上的极点恰为全部 \(T\) 次单位根，均为单极点。以 [OpenAI 关于二进对数代数关系的预印本](https://raw.githubusercontent.com/openai/math/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex) 为前提，这 \(T\) 个留数在 \(\overline{\mathbb Q}\) 上代数独立。以下的非消失结论只需该预印本中线性独立的部分。

## 有限和与对数

对每个模 \(q\) 的可逆剩余类 \(a\) 记
\[
 D_a=\sum_{\zeta^q=1,\ \zeta\ne1}(\zeta^a-1)\log_2(1-\zeta)
\]
其中 \(\log_2\) 表示二进对数。由 \((1-\zeta^{-1})/(1-\zeta)\) 为单位根可知 \(D_{-a}=D_a\)。置 \(a_m=A2^{m-s}\bmod q\)，按周期向前延伸。则
\[
 B_x(z)-\frac{\sum_{m=0}^{T-1}D_{a_m}z^m}{1-z^T}
\]
在某个半径严格大于 1 的同心圆盘内亚纯，并且在单位圆上无极点。

为证此式，取 \(M=A2^{m-s}\)，对 \(m>s\) 分离偶数项。由单位根筛选，
\[
 [z^m](1-z/2)B_x(z)=
 \sum_{\zeta^q=1}\sum_{\substack{1\le j<M\\ j\ {\rm odd}}}\zeta^j/j.
\]
其中 \(\zeta=1\) 的项是[奇数调和和](gamma_mantissa_binary_zh.md) \(S(M/2)\)，赋值至少 \(2(m-s-1)\)。其余项满足
\[
 \sum_{j<M,\ j\ {\rm odd}}\zeta^j/j
 \equiv (1-\zeta^M)\frac12\log_2\frac{1+\zeta}{1-\zeta}
 \pmod{2^{m-s}} .
\]
这里 \(j\) 从 1 开始。事实上形式幂级数
\[
 \sum_{j\ {\rm odd}>0}\frac{X^j}j
 =\sum_{h\ge1}\frac{(-1)^{h-1}2^{h-1}}h
 \left(\frac X{1-X}\right)^h
\]
的右侧模 \(2^{m-s}\) 只剩有限项。左侧乘 \(1-X^M\) 后由 \(1/j\equiv1/(j-M)\) 消去高次奇数项。清除 \(1-X\) 的幂后代入 \(\zeta\) 即可，因为 \(1-\zeta\) 为二进单位。再用
\(\frac12\log_2((1+\zeta)/(1-\zeta))=\frac12\log_2(1-\zeta^2)-\log_2(1-\zeta)\)
得到总和为 \(D_{a_m}-D_{a_{m-1}}/2+O_2(2^{m-s})\)。因 \(1-z/2\) 在单位圆上无零点，得证。

## 对数的秩

在二进对数 \(\log_2(1-\zeta)\) 的有理张成空间上可作两个操作。

1. 把每个 \(\zeta\) 换成 \(\zeta^u\)，其中 \(u\) 是模 \(q\) 的单位。
2. 把每个对数送到复端的 \(\log|1-\zeta|\)，在这里固定相容嵌入。

确实，任一有理关系清分母后给出的乘积是二进单位，且对数为零，故为单位根。这两种操作都保持该关系。由所引的二进对数定理，有理基在代数数上仍线性独立，故将操作作代数系数线性延拓时可以保持系数不动。

令 \(G=(\mathbb Z/q)^\times/\{\pm1\}\)。若 \(\sum_{a\in G}c_a D_a=0\) 且 \(c_a\) 为代数数，则对每个 \(u\in G\) 有 \(\sum_a c_a d_{a/u}=0\)，其中
\[
 d_a=\sum_{\zeta\ne1,\ \zeta^q=1}(\zeta^a-1)\log|1-\zeta|
 =\frac12(\psi(a/q)+\psi(1-a/q))+\gamma .
\]
后式由[有理点对数公式](gamma_dwork_rational_zh.md)取对称部分得到，也可将 \(\log|1-t\zeta|\) 展开再令 \(t\uparrow1\)。每个 \(d_a<0\)，主特征分量非零。对非主偶特征 \(\chi\bmod q\)，由 digamma 级数及 Dirichlet 非消失定理，
\[
 \sum_{a\in G}\chi(a)d_a=-\frac q2 L(1,\chi)\ne0 .
\]
在 \(G\) 上做有限 Fourier 变换可知全部 \(c_a=0\)。

因此 \(D_a\) 是独立二进对数的满行秩代数线性组合。由所引预印本对多项式关系的结论，它们在代数数上代数独立。周期中的 \(D_{a_m}\) 彼此不同，极点的留数由可逆 Fourier 矩阵和非零对角因子给出，故上述极点全部出现且各留数代数独立。

对[取整下标](gamma_mantissa_binary_zh.md)，若 \(\gamma\) 有理且分母有奇因子，则充分大时其下标就是 \(\lfloor2^m\gamma\rfloor\)，这里的结果适用。分母为二次幂时，下标最终为 \(2^m\gamma-1\)，此时分离偶数后的二进常数项为零，单位圆上没有极点。

[整数检验](../check_gamma_mantissa_cyclotomic.py)直接在模 \(2^k\) 且模 \(1+X+\cdots+X^{q-1}\) 的多项式环内计算对数展开，对 \(3\le q\le25\) 的奇数、\(3\le k\le12\) 和每个可逆剩余类共核验 1360 组。

## 任意素数处

取 \(x=A/(p^s q)>0,\ (p,q)=(A,q)=1,\ q>1\)，将公式中的 2 换成 \(p\)。令 \(M=A p^{m-s}\)，\(a_m\equiv M\bmod q\)。仍有
\[
 B_{p,x}(z)-\frac{\sum_{m=0}^{T-1}D_{a_m}z^m}{1-z^T}
\]
在单位圆上无极点，其中 \(T\) 是 \(p\) 在模 \(q\) 可逆类群商去正负号后的阶，\(D\) 用 \(p\) 进对数定义。此时单位根筛选所需的幂级数为
\[
 L_p(X)=\sum_{p\nmid j,\ j\ge1}X^j/j
 =\frac1p\log\frac{1-X^p}{(1-X)^p}.
\]
因为 \((1-X^p)-(1-X)^p\) 的整系数均为 \(p\) 的倍数，右侧按对数展开后模任意 \(p^k\) 均只需有限项。以 \(1-X^M\) 相乘并取 \(k=m-s\)，在所有非平凡 \(q\) 次单位根上得所需有限和同余。平凡单位根的贡献是所有 \(j<M,\ p\nmid j\) 的 \(1/j\) 之和，由 \(j\) 与 \(M-j\) 配对，赋值至少为 \(k-v_p(2)\)。故余项赋值至少 \(m-O(1)\)。此后与二进证明相同。若 \(q=2\)，对数只剩 \(D_1=-2\log_p 2\)，应单独看作一维情况。

[模素数幂的多项式核验](../check_gamma_mantissa_allp.py)覆盖 2、3、5、7、11，\(2\le q\le19\)，\(1\le k\le5\)，共 2460 组。核验显式加入平凡单位根项，包含 \(p=2,k=1\) 的例外。
