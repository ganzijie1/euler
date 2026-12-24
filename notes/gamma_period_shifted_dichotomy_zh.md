# 分母受限时移位对数积分的精确衰减率

采用[移位整数基](gamma_laplace_integer_order_zh.md)。固定 \(H=H(N)\to\infty,\ H=o(N)\)，令
\[
 m(N,H)=\min_{1\le b\le e^H,\ a\in\mathbb Z}D_N(a,b).
\]
这里没有互素条件，限制的是对数项系数之和。以下推导待复核。

若 \(\gamma\) 有理，则
\[
 \log(1/m(N,H))=(1+o(1))H\log(N/H).
\]
若 \(\gamma\) 无理且 \(H=\sqrt N\)，同一比值的下极限为零。这个方向不需要假定无理性指数有限。

## 有理假设下的下界

设 \(\gamma=u/v\) 既约。固定 \(\epsilon>0\)，令 \(K=\lfloor(1+\epsilon)H\rfloor\)。若 \(C(z)+(\log z-\gamma)B(z)\) 在 \(z=1\) 前 \(K+1\) 项全零，由[精确格指数](gamma_period_log_smith_zh.md)，\(M_K\mid b\)。因 \(\log M_K\sim K>H\)，这不可能。故某个 \(0\le j\le K\) 的系数绝对值至少 \(1/(v\operatorname{lcm}(1,\ldots,K))\)。由[柯西范数估计](gamma_period_shifted_primitive_zh.md)，其绝对值至多 \(e^{O(K)}(N/K)^K D\)，其中 \(D\) 为该函数绝对值积分。令 \(\epsilon\downarrow0\) 得到所需方向。

## 有理假设下的构造

改取 \(K=\lfloor(1-\epsilon)H\rfloor\)，令
\(b=v\operatorname{lcm}(1,\ldots,K),\ B=bz^J,\ J=\lfloor N/2\rfloor\)。
充分大时 \(b\le e^H\)。令 \(y=1-z,\ L=\lfloor N/10000\rfloor\)，则
\[
 b(\gamma-\log z)=b\gamma+b\sum_{j\ge1}y^j/j
\]
前 \(K+1\) 项均为整数。按[一致取整](gamma_period_shifted_uniform_zh.md)的 \(T_k=((1-z^{M_k})/M_k)^k,\ M_k=\lfloor N/(1000k)\rfloor\)，取整数 \(c_j\) 使
\[
 \sum_{j<L} c_jy^j-b(\gamma-\log z)
 \equiv\sum_{K<k<L}\eta_k T_k\pmod {y^L},\qquad |\eta_k|\le1/2.
\]
逐次以最近整数实现，令 \(C=z^J\sum c_j y^j\)。截断误差至多 \(O((1+b)e^{-cN})\)，且完整各块范数至多 \((2/M_k)^k\)。这些上界可用 \((2500k/N)^k\) 替代，在范围内以固定小于一的比率递减。因此
\[
 m(N,H)\ll (2500(K+1)/N)^{K+1}+e^{H-cN}.
\]
因 \(H\log(N/H)=o(N)\)，令 \(\epsilon\downarrow0\) 即得结论。

## 无理情形的下极限

令 \(q_j\) 为无理数 \(\gamma\) 的收敛分母，取 \(N=\lfloor\log^2(q_j/2)\rfloor\)。所有 \(b\le e^{\sqrt N}<q_j\) 满足 \(|a-b\gamma|\ge\|q_{j-1}\gamma\|>1/(2q_j)\)。故 \(\log(1/m(N,\sqrt N))\le\sqrt N+O(1)\)。另一方面固定 \(a=b=1\) 给出常数上界。两者合起来得到所称下极限。

## 无条件上界和精确二分

事实上对 \(H=\sqrt N\)，
\[
 \liminf_{N\to\infty}\frac{\log(1/m(N,H))}{H}
 =
 \begin{cases}1&\gamma\notin\mathbb Q,\\
 +\infty&\gamma\in\mathbb Q.\end{cases}
\]
证明无条件估计 \(m\le e^{-(1-o(1))H}\)。取 \(K=\lfloor2H/\log(N/H)\rfloor,\ L_K=\operatorname{lcm}(1,\ldots,K)\)，于是 \(\log L_K=o(H)\)。由 Dirichlet 取
\(1\le b_0\le e^H/L_K,\ |a_0-b_0\gamma|\le 2L_K e^{-H}\)。
置 \(b=L_K b_0,\ a=L_K a_0\)，在前述构造中用 \(a-b\log z\) 代替 \(b(\gamma-\log z)\)。前 \(K+1\) 项仍为整数。范数额外至多增加 \(|a-b\gamma|\le 2 L_K^2 e^{-H}\)，取整余项为 \(e^{-(2+o(1))H}\)，即得。

## 上极限读出无理性指数

若 \(\gamma\) 无理且 \(H=\sqrt N\)，则
\[
 \limsup_N\frac{\log(1/m(N,H))}{H}=\mu(\gamma)-1
\]
允许等于无穷。因范数至少为 \(|a-b\gamma|\)，上界由定义即得。对任意固定 \(0<L<\mu(\gamma)-1\)，取任意大的 \(b_0\) 使 \(|a_0-b_0\gamma|\le b_0^{-L}\)。记 \(T=\log b_0\)，令
\[
 N=\left\lceil (T+T/\sqrt{\log T})^2\right\rceil,\quad
 K=\lfloor(L+1)T/\log T\rfloor .
\]
则 \(b_0\operatorname{lcm}(1,\ldots,K)\le e^{\sqrt N}\)，前文同一构造给出
\(m\le e^{-(L+o(1))T}\)。因 \(\sqrt N\sim T\) 即得。
