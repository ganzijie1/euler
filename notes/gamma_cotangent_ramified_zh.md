# 分圆对数取样在分歧层的精确赋值

取 \(p\ge5\)，\(p\nmid N,\ N\ge1,\ h\ge1\)。沿用[余切和取样](gamma_cotangent_gamma_zh.md)的局部值，则
\[
 v_p(Y_{Np^h,p})=1-h+
 \begin{cases}
 2/(p-1)& N\mid p-1,\\
 1/(p-1)& N\nmid p-1.
 \end{cases}
\]
特别地，\(N>1\) 时这与 \(Y_{N,p}\) 的整数赋值不能通过两个非零有理系数抵消。

## 第一层

写 \(\zeta_{Np}=\eta\xi\)，其中 \(\eta,\xi\) 的阶分别为 \(N,p\)，令 \(\lambda=\xi-1\)，\(v_p(\lambda)=1/(p-1)\)。当 \(N>1\) 时令 \(c=-\eta/(1-\eta)\)，则
\[
 \log_p(1-\eta\xi)=\log_p(1-\eta)+\log_p(1+c\lambda).
\]
第一项赋值至少 1。若 \(N\nmid p-1\)，第二项中只有一次和 \(p\) 次幂能给出最低赋值 \(1/(p-1)\)。除以 \(\lambda\) 后约化得到 \(\bar c-\bar c^p\ne0\)，因为 \(\lambda^{p-1}/p\equiv-1\) 模极大理想，且 \(\bar c\notin\mathbb F_p\)。

若 \(N>1,\ N\mid p-1\)，取整数 \(r\equiv c\bmod p\)。将 \(1+c\lambda\) 除以 \(\xi^r\) 不改对数，所得单位减 1 的首项是 \(-\binom r2\lambda^2\)，因为 \(\bar c\ne0,1\)。故对数赋值为 \(2/(p-1)\)。

当 \(N=1\)，由分圆方程
\[
 -\lambda^{p-1}/p=1+(p-1)\lambda/2+(p-1)(p-2)\lambda^2/6+O(\lambda^3).
\]
除以 \(\xi^{(p-1)/2}\) 后二次系数模 \(p\) 为 \(1/3-3/8=-1/24\)，非零。对数等于 \((p-1)\log_p(1-\xi)\)，得到同一赋值。

## 更高层

对阶 \(Np^h\) 的单位根 \(z\)，
\[
 p\log_p(1-z)-\log_p(1-z^p)=
 \log_p\frac{(1-z)^p}{1-z^p}.
\]
对 \(h\ge2\)，比值减 1 赋值至少 \(1-v_p(1-z^p)\ge1-1/(p-1)>2/(p-1)\)。故右侧同样达到该下界，归纳即得结论。
