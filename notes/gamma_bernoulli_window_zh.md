# 两个尺度的 Bernoulli 和，以及每个区间的例外

这里检验整族 \(\alpha_z=\gamma+z\log 2\)。对目标 \(z=0\)，目前仍有一处无法排除的例外。以下是推导草稿，未作首创性判断。

## 只用 Bernoulli 数的整数运算

取 \(d\ge 8,\ h=\lfloor\log_2d\rfloor,\ s=\lfloor d/3\rfloor,\ D_d=4\operatorname{lcm}(1,\ldots,d)\)。令
\[
 C_{d,j}=D_d\frac{B_{2j}}{2j},\qquad
 A_d(z)=\sum_{j=1}^s C_{d,j}\,[1+(h-z)(4^j-1)]4^{h(s-j)},\qquad
 J_d(z)=\left\lfloor\frac{A_d(z)}{4^{hs}}+\frac12\right\rfloor .
\]
所有 \(C_{d,j}\) 为整数。由 von Staudt–Clausen 定理，奇素数 \(p\) 若在 \(B_{2j}\) 的分母中，则 \(p-1\mid 2j\)，故 \(p^{1+v_p(2j)}\le3j\le d\)。二次幂分母可由 \(D_d\) 吸收。

对任意固定整数 \(z\)，
\[
 \alpha_z\notin\mathbb Q
 \iff
 \text{有无穷多个 }d=p^k\text{ 满足 }p\nmid J_d(z).
\]
证明时注意不能直接丢掉任意整数。记 \(H_v=\sum_{i=1}^v1/i,\ f_v=H_v-1/(2v)\)，令 \(n=2^h\)，
\[
 I_d(z)=D_d[(1-h+z)f_n+(h-z)f_{n/2}].
\]
当 \(d=p^k\) 时，\(p\mid I_d(z)\)。事实上两个 \(v=n,n/2\) 都不超过 \(d\)，且 \(2v\mid D_d/p\) 在 \(p=2\) 或 \(p\) 为奇素数时都成立。对于 \(H_v\) 中的分母，奇素数幂处用 \(n<d\)，二次幂处用额外的因子 4。

由调和数的 Euler–Maclaurin 公式，
\[
 \left|I_d(z)+\frac{A_d(z)}{4^{hs}}-D_d\alpha_z\right|
 \le (1+2h+2|z|)\exp(-(\delta+o(1))d),\quad
 \delta=\tfrac23\log(3\pi e/4)-1>0.23 .
\]
因为 \((1-h+z)h+(h-z)(h-1)=z\)，余项可按最小尺度 \(v=n/2>d/4\) 和首个省略阶 \(m=2s+2\) 估计为 \(D_d\,2(m-1)!\zeta(m)/(2\pi v)^m\)。这里和下文使用素数定理 \(\log D_d=d+o(d)\)。

若 \(\alpha_z\) 有理，则最终 \(I_d(z)+J_d(z)=D_d\alpha_z\)，它在素数幂处被 \(p\) 整除。反之若 \(p\mid J_d(z)\) 最终成立，则用[相邻素数幂的取整论证](gamma_binary_jump_zh.md)，可知 \((I_d(z)+J_d(z))/D_d\) 沿素数幂最终恒定，故 \(\alpha_z\) 有理。

## 在每个区间里至多一个例外

对一切充分大的 \(N\)，在整数 \(|z|\le e^{0.04N}\) 中，至多有一个满足
\[
 p\mid J_d(z)\quad\text{对每个素数幂 }N<d=p^k\le M=\lfloor1.9N\rfloor .
\]
事实上，如果都整除，沿相邻素数幂回推至 \(N\)。第一步可直接用 \(N\) 作为前驱，因为 \(D_d/p=D_N\)。最后一个素数幂的 \(D_d=D_M\)。一致误差趋于零，故存在整数 \(a_z\) 使
\[
 |D_N\alpha_z-a_z|\le (1/2+o(1))D_N/D_M.
\]
两个不同例外相减，得到整数 \(a,b\)，其中
\[
 0<|b|\le2e^{0.04N},\qquad |bD_N\log2-a|\le e^{(-0.9+o(1))N}.
\]

为排除它，取 \(m=\lfloor0.11N\rfloor,\ y=3-x-2/x,\ P(y)=y^4(1-6y+y^2)\)。考虑
\[
 F_m=\int_1^2 P(3-x-2/x)^m\,\frac{dx}{x}
 =A_m\log2+B_m .
\]
Laurent 展开的常数项 \(A_m\) 为整数。负次项 \(x^{-j}\) 的系数含 \(2^j\)，故 \(D_N B_m\) 是整数，因为 \(6m\le N\)。在实区间上 \(0\le y\le3-2\sqrt2\)。在圆 \(|x|=\sqrt2\) 上，\(3-2\sqrt2\le y\le3+2\sqrt2\)。由常数项的圆周积分，
\[
 0<F_m\le(\log2)e^{-9.57m},\qquad
 |A_m|\le e^{7.84m}.
\]
这两个界可直接在 \(P'(y)=2y^3(2-15y+3y^2)\) 的两处非零根 \((15\pm\sqrt{201})/6\) 代入验证。实区间内除有限点外被积函数为正。

于是整数
\[
 a A_m+bD_N B_m=bD_NF_m-A_m(bD_N\log2-a)
\]
的绝对值至多
\[
 e^{(1.04-0.11\cdot9.57+o(1))N}
 +e^{(0.11\cdot7.84-0.9+o(1))N}=o(1).
\]
同一估计对于 \(m+1\) 也成立。故这两个整数同时为零，得到
\[
 bD_NF_i=A_i(bD_N\log2-a),\qquad i=m,m+1.
\]
左侧均非零且同号。右侧系数 \(A_i\) 等于圆周上 \(P(y)^i\) 的角平均，而 \(P(y)\) 在该圆上除两个端点外严格为负。因此 \(A_m,A_{m+1}\) 异号，矛盾。

## 局限

上面的区间估计在把 \(\gamma\) 换成任意实数、同时有同样精度的取整输入时仍成立。特别地，如果公共常数真是一个有理数，那么 \(z=0\) 就会是每个充分大区间的唯一例外。要排除这个情形，仍须利用 \(A_d(0)\) 本身的结构。

[核验脚本](check_gamma_bernoulli_window.py)对 \(8\le d=p^k\le512\) 的 112 个素数幂，分别核对 \(z=-1,0,1\) 的整数条件与取整结果。在 \(z=0\) 时只有 \(25,27,32\) 三处整除。脚本也通过区间运算检查积分上界用到的两个极值。
