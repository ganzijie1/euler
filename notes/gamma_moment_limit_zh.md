# 消去多少个逆幂矩还能保留小向量

沿用 [Jacobi–Mellin 构造](gamma_jacobi_mellin_zh.md)。固定 \(h=\lfloor p/20\rfloor\)，设 \(n=p+1,\ D=d+1\)。考虑所有非零整数系数解
\[
 P(x)=\sum_{m=h}^{p-h}w_mP_m(x)=\sum_{s=h+1}^{n} c_{s-1}x^{s-1},
 \qquad \sum_s c_{s-1}s^{-j}=0\quad(1\le j\le D).
\]
第一条矩等式由 Jacobi 正交性自动成立。下面的下界甚至不需要对数条件或 \(A\) 的整性。

## 局部插值

任取素数 \(\ell\mid s\)，令 \(V\) 为节点区间中所有 \(\ell\) 的倍数。若 \(|V|\le D\)，则
\[
 v_\ell(c_{s-1})\ \ge\ D v_\ell(s)-\sum_{t\in V,\ t\ne s}v_\ell(t-s)
 \ \ge\ Dv_\ell(s)-2n/(\ell-1).
\]
证明取多项式 \(Q(z)=z^{D-|V|+1}\prod_{t\in V,\ t\ne s}(tz-1)\)。
其次数为 \(D\)，常数项为零，故 \(\sum_u c_{u-1}Q(1/u)=0\)。在 \(V\) 外各项均为 \(\ell\) 进整数，在 \(V\) 内只剩第 \(s\) 项。将其分母 \(s^D\) 提出得第一式。左右两侧与 \(s\) 相差 \(\ell^j\) 的倍数的节点总共至多 \(2n/\ell^j\) 个，求和得第二式。

## 整个解的高度下界

当 \(n/\log^2 n\le D\le n\) 时，
\[
 \log\max_s|c_{s-1}|\ \ge\ D(\log n-O(\log\log n)).
\]
首先，分部积分给出 \(\int_0^1 x^jP(x)\,dx=0\) 对 \(0\le j<h\) 成立。非零系数至少有 \(h+1\) 个，否则矩阵 \(1/(s+j)\) 的方形 Cauchy 子式可逆，产生矛盾。

取 \(Y=(\log n)^4\)。小素数的总贡献满足
\[
\sum_{s\le n}\sum_{\ell\le Y}v_\ell(s)\log\ell
\le n\sum_{\ell\le Y}\frac{\log\ell}{\ell-1}=O(n\log Y),
\]
其中 \(\ell\) 只遍历素数，末步由切比雪夫估计及分部求和得到。因此存在一个非零坐标，其下标 \(s\ge h+1\) 的小素数贡献为 \(O(\log\log n)\)。其余素因子均满足 \(|V|\le n/Y<D\)。对它们累加局部下界，扣除项至多为 \(2n\log n/(Y-1)=O(D)\)，即得结论。

写 \(R(1-z)=\sum r_jz^j\)。由二项反演
\[
c_i=\binom pi\sum_{j=0}^i(-1)^{i-j}\binom ij r_j .
\]
在 \(T_k(2z-1)\) 基下，每个展开系数的绝对值至多 \(2J(R)\)。这些基多项式的系数绝对值和至多 \(6^k\)，由根均在 \([0,1]\) 及 \(|T_k(-3)|\le6^k\) 得到。于是
\[
\max|c_i|\le 2(p+1)18^pJ(R),\qquad
\log J(R)\ge D(\log n-O(\log\log n))-p\log18-O(\log p).
\]
特别地，如果 \(D\ge(\log18+\epsilon)p/\log p\)，固定 \(\epsilon>0\)，就不可能有 \(\log J(R)=o(p)\) 的非零解。此结论只排除依赖该范数上界的证明，积分仍可能有额外抵消。

## 在同一量级给出充分条件

由 [Heath-Brown 的无条件原根定理](https://mathworld.wolfram.com/ArtinsSecondConjecture.html)，对无穷多个素数 \(p\)，至少有一个 \(b\in\{2,3,5\}\) 为模 \(p\) 原根。取任意固定 \(\lambda>0\)，令 \(d=\lfloor\lambda p/\log p\rfloor\)。在这些素数上，[多倍率的秩证明](gamma_jacobi_mellin_zh.md) 可直接使用。因为 \(2(\pi(p)-\pi(p-h)+d)=o(p)\)，比较 \(u,bu\) 有足够多的节点，且由原根性保证 \(1\le j\le d+1\) 时 \(b^j\ne1\bmod p\)。因此 \((S/p,A)\bmod p\) 仍然满射。

对实积分取固定且充分小的 \(\delta\)，使 \(2(2\delta)^{1/40}6<1\)。端点估计仍适用，因 \(d=o(h)\)。令 \(\beta=-\log(1-v)\)，在 \(\beta<\tfrac12\log\log p\) 上用 \(v^p\le\exp(-p/\sqrt{\log p})\)。在其补集，核在 \(|x|\le\log(1/\delta)\) 上的 Taylor 余项为 \(O((C/\log\log p)^d)\)。因 \(d\log\log\log p=o(p/\sqrt{\log p})\)，得
\[
 |S\gamma-A|\ll\frac{J(R)}p
 \left(\frac C{\log\log p}\right)^d.
\]
因此只要在无穷多个这样的素数上有 \(p\nmid A\) 且
\(\log J(R)\le(1-\epsilon)d\log\log\log p\)，便足以推出无理性。

当 \(\lambda\) 足够小时也能保证指数小范数的解确实存在。具体取 \(H=-\tfrac1{20}\log\tfrac1{20}-\tfrac{19}{20}\log\tfrac{19}{20}\)，\(0<\theta<H,\ \lambda<0.9\theta\)。在 \(0\le w_m\le e^{\theta p}\) 内有 \(\exp((0.9\theta+o(1))p^2)\) 种选择。按每个 \(c_{s-1}\bmod s^{d+1}\) 分组的代价至多为 \(\exp((\lambda+o(1))p^2)\)。每个逆幂矩的整数部分都只有 \(e^{O(p)}\) 种可能，全部共 \(e^{o(p^2)}\) 种。对数的素数行以及 \(S,A\) 的精确值也只有 \(e^{o(p^2)}\) 种，因为 \(A\) 的分母整除 \(\operatorname{lcm}(1,\ldots,p)\)。故某一组内两点之差给出非零整数解，且
\[
 J(R)\le(p+1)e^{\theta p}\max_{h\le m\le p-h}
 (m/p)^m(1-m/p)^{p-m}=\exp((\theta-H+o(1))p).
\]
这一步同时强制了 \(S=A=0\)。即使放松这些条件，也还没有证明能取得 \(p\nmid A\)。这正是上述原根结果和实估计之间缺少的一步。
