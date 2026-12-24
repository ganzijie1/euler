# 树函数窗口中同时消去对数并使有理部分为整数

固定 \(1/2<\theta<1\)，置 \(n=\lceil\theta N\rceil\)，并取 \(1<c<\theta\log|\rho|\)，其中 \(|\rho|=8.075566\ldots\) 来自[收敛半径](gamma_tree_radius_zh.md)。对充分大 \(N\) 有非零整数向量 \(a=(a_n,\ldots,a_N)\)，满足
\[
 \max|a_m|\le e^{cN},\qquad
 \sum a_m S_m=B\in\mathbb Z,\qquad
 |B-A\gamma|\le e^{(c-\theta\log|\rho|+o(1))N},
 \quad A=\sum a_m .
\]
关键是该结论没有保证 \(B-A\gamma\ne0\)，甚至允许 \(A=B=0\)。

## 同余和计数

令 \(D=N!\operatorname{lcm}(1,\ldots,N)\)。按[有限差分公式](gamma_tree_window_zh.md)拆出 \(S_m=R_m-\sum_p L_{m,p}\log p\)，其中 \(D R_m\in\mathbb Z\)。又
\[
 K_{m,p}=\frac{N!}{p^n} L_{m,p}\in\mathbb Z
\]
因为每个出现的 \(j\) 满足 \(p\mid j\)，且 \(m\ge n\)。用 \(j^m/m!\le e^m\) 得
\(\log(1+|K_{m,p}|)\le N\log N-n\log p+O(N)\)。

让所有系数在 0 到 \(\lfloor e^{cN}\rfloor\) 间变化，记录每个素数对应的整数和 \(\sum a_m K_{m,p}\)，并记录 \(\sum a_m D R_m\bmod D\)。输出数的对数至多
\[
 \pi(N) N\log N-n\sum_{p\le N}\log p+O(N\pi(N)+N\log N)
 =(1-\theta+o(1))N^2 .
\]
输入数的对数为 \((c(1-\theta)+o(1))N^2\)。取相同输出的一对之差，再用实误差界即可。

## 退化解的维数

在计数时还可记录 \(\sum a_m\) 和完整的整数 \(\sum a_m D R_m\)。因 \(|R_m|\le (2e)^m H_m\)，新增记录总数的对数为 \(O(N\log N)\)。于是存在一个纤维，大小至少为
\(\exp(((c-1)(1-\theta)+o(1))N^2)\)。
固定其中一点，考虑其余各点与该点的差。若这些差张成的空间维数为 \(d\)，则某 \(d\) 个坐标已区分所有点。因此
\[
 d\ge ((1-1/c)(1-\theta)+o(1))N .
\]
这给出线性多个相互独立且 \(A=B=0\) 的短向量。

## 过强的精度也会迫使退化

当 \(2c<\theta\log|\rho|\) 时，任意两个符合条件的整数对 \((A,B)\) 的行列式绝对值至多 \(\exp((2c-\theta\log|\rho|+o(1))N)<1\)，故彼此共线。若 \(\gamma\) 无理，取连续分数收敛分母 \(q\to\infty\)，固定 \(c<d<\theta\log|\rho|-c\)，选 \(N=\lfloor(\log q)/d\rfloor\)。则 \(|A|<q,\ |A\gamma-B|<1/(2q)\)，最佳逼近性强迫所有符合条件的整数组合均为 \(A=B=0\)。因此若要在每个充分大维数找到两个独立输出，需至少留出 \(2c\ge\theta\log|\rho|\) 的范围。

## 用各列的更大公因子改进

受[末系数总量](gamma_tree_pivot_sum_zh.md)启发，前述 \(p^n\) 可替换为 \(p^{\max(n,p)}\)。因为 \(p\mid j\) 时 \(m\ge j\ge p\)。于是对任意固定 \(0<\theta<1\)，输出数的对数上界改为
\[
 \pi(N)N\log N-\sum_{p\le N}\max(n,p)\log p+O(N\pi(N))
 =\left(\frac{1-\theta^2}{2}+o(1)\right)N^2.
\]
因此只要 \((1+\theta)/2<c<\theta\log|\rho|\)，即可使用同样的计数，且 \(A=B=0\) 的独立向量数下界改成
\[
 \left(\left(1-\frac{1+\theta}{2c}\right)(1-\theta)+o(1)\right)N .
\]
例如 \(\theta=0.49,\ c=1.01\) 时，退化空间中可找到至少 \(0.13N\) 个这样的独立向量。

若令每项界分别为 \(\exp(c m)\)，则对任意 \(c>1\) 输入数的对数为 \(c(1-\theta^2)N^2/2+o(N^2)\)，仍然超过输出上界。此时若 \(c<\log|\rho|\)，整数线性式的绝对值至多为 \(\exp(-(\log|\rho|-c)\theta N+o(N))\)，同样存在退化问题。
