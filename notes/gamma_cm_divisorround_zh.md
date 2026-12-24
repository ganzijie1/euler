# 平方多项式的统一取整

取[正对偶](gamma_cm_divisorpositive_zh.md)的记号。将 \(Q_*=\prod_{i=1}^m(1-X/X_i)\) 除常数 1 外的各系数舍入到网格 \(1/R\)，其中 \(R=2^{\lceil L\log_2 L\rceil}\)。记新多项式为 \(Q\)，定义
\[
 W_L=\tfrac12\left(A_0+\sum_{j=1}^{2m}[X^j]Q^2\,\mu_j\right).
\]
则
\[
 W_L>\gamma,\quad
 \log(W_L-\gamma)=-2L\log L+O(L),\quad
 \log\operatorname{den}(W_L)\le26L\log L+O(L).
\]

下界由最优解给出。上界在每个 \(X_n\) 用
\[
 |Q(X_n)|^2\le2|Q_*(X_n)|^2+2m^2R^{-2}X_n^{2m}.
\]
由 \(\mu_{2m}\le e^{O(L)}\) 得所需界。分母整除 \(2R^2(2B)^{12L}\operatorname{lcm}(1,\ldots,12L)\)，因为 \(D_x\) 把整系数多项式送到整系数多项式。由 \(B\asymp L^2\) 即得。

[同参数计算](verify_gamma_cm_divisorpositive.py)在 \(L=15,B=512\) 时，最优解最简分母有 12998 位，实误差约 \(2^{-160}\)。统一取整后有 2146 位，误差约 \(2^{-113}\)。这些数值按二进制计。

## 阶乘网格

第 \(j\) 个系数可改用 \(1/(R((2j)!)^2)\) 网格而不增加上述共同分母。因为
\[
 D_x^{2j}x^h=((2j)!)^2\binom h{2j}^2 x^{h-2j}
\]
（\(h<2j\) 时为零），且 \((2i)!(2j)!\mid(2i+2j)!\)。故平方后各项的阶乘分母全部抵消。在同一个 \(L=15\) 测试中，分母位数 2156，误差约为 \(2^{-152}\)。共同分母不变，最简分母可以不同。
