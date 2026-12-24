# 奇数斐波那契层的二次共轭与反对称矩阵

设 \(F_n\) 为斐波那契数，\(n\) 只取奇数。假设实序列 \(X_n\) 有全阶渐近展开
\[
 X_n\sim x+\sum_{j\ge1} c_j F_n^{-j},\qquad c_j\in\mathbb Q.
\]
以 [OpenAI 整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 为前提，若 \(x\) 是无理实曲线周期域元素，则对任何固定 \(A,\epsilon>0\)，充分大的奇数 \(n\) 有
\[
 \min_{1\le d\le F_n^A} d\|d X_n\|>F_n^{-\epsilon}.
\]
若 \(x\) 为代数无理数，只需经典子空间定理。以下重点是 \(x\in\mathbb Q(\sqrt5)\setminus\mathbb Q\) 的情形。

## 有理函数及其分母

令 \(z=\phi^n,\ \phi=(1+\sqrt5)/2\)，故 \(F_n=(z+z^{-1})/\sqrt5\)。若结论失败，用[洛朗多项式引理](gamma_correlation_laurent_zh.md)。这里展开不含 \(n\) 的显式幂，引理中可直接只取 \(z^j\ (-M\le j\le M)\)，维数 \(2M+1\)，相邻两组维数差为常数。得到固定互素多项式 \(P,Q\in\mathbb Q(\sqrt5)[Z]\)，使无穷子列上 \(a/d=R(z)=P(z)/Q(z)\)。因此 \(R(\infty)=x\in\mathbb Q(\sqrt5)\)，且 \(t=\deg Q\ge\deg P\)。

设 \(\sigma\) 为二次共轭。由 \(a/d\) 有理且 \(\sigma(z)=-1/z\)，无穷多次等式给出有理函数恒等式
\[
 R(Z)=R^\sigma(-1/Z).
\]
所以 \(R(0)=x^\sigma\) 有限，\(Q(0)\ne0\)。同时可将 \(P,Q\) 乘同一常数使系数为代数整数，取整系数贝祖关系 \(UP+VQ=B\)，其中 \(B\) 是非零普通整数。在 \(Z=z\) 处得到 \(dB/Q(z)=U(z)a+V(z)d\) 是非零代数整数。取范数得
\[
 d^2 B^2\ge|Q(z)Q^\sigma(-1/z)|\asymp z^t .
\]
所以 \(|X_n-R(z)|\le d^{-2} F_n^{-\epsilon}\ll z^{-t-\epsilon}\)。

## 两个展开的兼容条件

记 \(b_j\) 为将 \(\sum_{i\ge1}c_i(\sqrt5/(Z+Z^{-1}))^i\) 在无穷远展开所得 \(Z^{-j}\) 的系数。因 \(b_j^\sigma=(-1)^j b_j\)，上述精度和共轭恒等式同时给出
\[
 R(Z)=x+\sum_{j=1}^t b_jZ^{-j}+O(Z^{-t-1})\quad(Z\to\infty),
\]
\[
 R(Z)=x^\sigma+\sum_{j=1}^t b_jZ^j+O(Z^{t+1})\quad(Z\to0).
\]
写 \(Q=\sum_{i=0}^t u_iZ^i\)。将两个展开乘上 \(Q\)，比较 \(P\) 的第 \(i\) 项得到
\[
 (x-x^\sigma)u_i+\sum_{j>i}b_{j-i}u_j-\sum_{j<i}b_{i-j}u_j=0 .
\]
乘以 \(u_i\) 后求和，交叉项两两相消，剩
\((x-x^\sigma)\sum_i u_i^2=0\)。系数均为实数，\(Q\ne0\)，故 \(x=x^\sigma\)，矛盾。

## 对平方调和截断的意义

令 \(X_n=2H_{F_n}-H_{F_n^2}\)。若 \(\gamma\) 属于实曲线周期域，以上结论将其无理性等价地写为奇数层上所有固定多项式分母范围都没有固定幂次节省。有理时固定分母已经给出 \(O(1/F_n)\) 的节省。尚未证明 \(\gamma\) 在该域中或已满足所需下界。
