# 变号伯努利余项的临界位置与二进分离

沿用[截断记号](gamma_mixed_binet_obstruction_zh.md)。固定非零整系数多项式 \(P(z)=\sum_{i=0}^r a_i z^i\)，令
\[
 A=\sum_{i=0}^r a_i4^{mi} A_{k+i,m},\quad Q=\operatorname{den}A,\qquad
 E=\sum_{i=0}^r a_i4^{mi}(\gamma-z+(k+i)\log2)-A .
\]
这里 \(X=2^k\)，\(m\ge0\) 可任意变化，\(z\) 是任意固定有理数。以下以[整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184)及其对圆周率的适用性为前提。所需的 \(\pi\) 来自 \(\mathbb G_m\) 上 \(dx/x\) 的环路周期 \(2\pi i\) 及代数因子。

目标是证明即使积分核变号，也有 \(Q|E|\to\infty\)。

## 鞍点与临界位置

写 \(f(y)=\sum_i a_i/(4^i+y^2)\)。Binet 积分中令 \(t=(Y/(2\pi))^2\)，得到
\[
 E=(-1)^m\frac{2\Gamma(2m+2)}{(2\pi X)^{2m+2}}\,
 \mathbb E\left[\frac{f(Y/(2\pi X))}{1-e^{-Y}}\right],
 \qquad Y\sim\mathrm{Gamma}(2m+2,1).
\]
\(f\) 不是零函数，由不同极点的留数可知。期望中去掉因子 \(1/(1-e^{-Y})\) 的绝对误差至多
\(\|f\|_\infty\sum_{j\ge2}j^{-2m-2}=O_f(4^{-m})\)。

先令 \(m/(\pi X)\to\alpha\in(0,\infty)\)。若 \(f(\alpha)\ne0\)，期望趋于此数。否则 \(\alpha\) 为代数数。写 \(s\) 为根的重数，\(f_j=f^{(j)}(\alpha)/j!\)，\(u=m-\pi\alpha X\)，\(W=Y/2-\pi\alpha X\)。当 \(s=2l+1\) 为奇数且 \(u\) 有界，有
\[
 \mathbb E f(Y/(2\pi X))=
 \frac{f_s(2l+1)!!(\pi\alpha X/2)^l}{(\pi X)^s}
 \left(u+1+\frac l3+\frac{\alpha f_{s+1}}{2 f_s}+O_f(X^{-1})\right).
\]
事实上 \(W\) 的均值为 \(u+1\)，第 \(j\ge2\) 阶累积量为 \((2m+2)(j-1)!/2^j\)。在 \(s\) 阶矩中，最高次的项来自一个单点和 \(l\) 个二元组，或一个三元组和 \(l-1\) 个二元组，后一类贡献 \(l/3\)。下一阶矩的首项只用二元组。Taylor 展开到 \(s+2\) 阶，利用有界的 \(s+3\) 阶导数及偶次矩估计即可控制余项。

记 \(c=1+l/3+\alpha f_{s+1}/(2f_s)\)，它是代数数。对任意固定 \(\epsilon>0\)，有
\[
 |m-\pi\alpha X+c|\ge X^{-\epsilon}
\]
对充分大的二次幂 \(X\) 成立。否则在整数向量 \((X,m,1)\) 上，无穷处取 \(X,m-\pi\alpha X+c,1\) 对应的三条线性形式，二进处取坐标型。乘积至多为 \(X^{-\epsilon}\)，向量高度量级为 \(X\)。子空间定理会给出某个固定有理平面包含无穷多个点。除以 \(X\) 取极限，与 \(\pi\alpha\) 无理矛盾。取 \(\epsilon=1/2\)，即可控制上式余项。

其余临界情形可将 \(u/\sqrt X\) 在扩充实数轴上取收敛子列。若极限有限且非零，\(W/\sqrt X\) 的各固定阶矩趋于均值为该极限、方差为 \(\pi\alpha/2\) 的正态矩，首项非零。偶数阶根也允许极限为零。若极限无穷，\(W/u\) 的各固定阶矩趋于 1。若 \(s\) 为奇数、\(|u|\to\infty\) 且 \(u=o(\sqrt X)\)，首项来自一个单点和 \(l\) 个二元组，量级为 \(|u|X^{-l-1}\)，其余含单点更多的项相对多出 \(O(u^2/X)\)，无单点的项相对为 \(O(1/|u|)\)，Taylor 余项也相对趋零。故当 \(m\asymp X\) 时期望绝对值有固定负幂下界。

## 远离临界尺度

若 \(m/X\to0\)，设 \(f(y)=c_0 y^{2a}+O(y^{2a+2})\)，\(c_0\ne0\)，该余项界可取遍整个正轴。带权期望的 \(j\) 次矩为
\[
 \frac{\Gamma(2m+2+j)}{\Gamma(2m+2)}
 \frac{\zeta(2m+2+j)}{(2\pi X)^j}.
\]
故期望绝对值量级为 \(((m+1)/X)^{2a}\)。若 \(m/X\to\infty\)，在无穷处写 \(f(y)=c_\infty y^{-2b}+O(y^{-2b-2})\)，余项界同样可延伸到整个正轴。用同一公式的负阶矩得到量级 \((X/m)^{2b}\)。

## 分母

若 \(m=o(X)\)，顶端节点 \(2^rX\) 的后半区间中所有充分大的素数都出现在分母，理由同[单点估计](gamma_mixed_binet_obstruction_zh.md)。由 Stirling 公式 \(\log |E|\ge-o(X)\)，故 \(Q|E|\to\infty\)。

当 \(m\asymp X\)，取最小的 \(l\ge0\) 满足 \(P(4^l)\ne0\)。展开中最后一个非零正阶修正为 \(j=m-l\)，系数为固定非零整数 \(P(4^l)\)。较低阶的系数 \(P(4^{m-j})\) 皆为整数，而 \(v_2(j)\le k+O(1)\)。故最后一项的二进赋值严格最小，\(\log Q\ge2(m-l)\log X-O(1)\)。临界估计给出 \(\log |E|\ge-O(X)\)，仍得发散。若 \(m/X\to\infty\)，由负阶矩与 Stirling 公式，\(|E|\) 本身趋向无穷。三类子列覆盖任意取法。

## 两个简单根的检验

对 \(P(z)=1-cz\)，\(c=2,3\) 时，正根分别为 \(\sqrt2,1/\sqrt2\)，相消位置分别为
\[
 m=\pi\sqrt2\, X-1/4+O(X^{-1}),\qquad
 m=\pi X/\sqrt2-29/36+O(X^{-1}).
\]
[数值积分](check_gamma_mixed_signed.py)对 \(k=5,8,11,14\) 选最接近预测零点的整数 \(m\)，核对了归一化首项，八次观测中误差乘 \(X\) 的绝对值均小于 \(0.12\)。程序在均值两侧各取十五个标准差作数值积分，只用于检验展开，不是余项的区间证明。
