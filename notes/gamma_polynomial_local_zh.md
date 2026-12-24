# 多项式大小的有理 Gamma 乘积可以指定局部值

局部规则如下。对 \(x\in\mathbb Q_p\) 定义 \(F_p(1+x)\)。当 \(x\notin\mathbb Z_p\) 时用 [Diamond 展开](gamma_fredholm_local_zh.md)，当 \(x\in\mathbb Z_p\) 时用 Morita 对数，即把 \(\sum_{1\le j\le n,\ p\nmid j}\log_p j\) 连续延拓到 \(n=x\)。实端用 \(F_\infty=\log\Gamma\)。这里把两种局部公式按定义域拼接，尚未证明这种规则来自某个给定的几何比较。

对每个 \(p\ge5\) 指定 \(\xi_p\in\mathbb Z_p\)。沿[多项式乘积](gamma_polynomial_product_zh.md)中的无界序列 \(m\)，可取正有理数 \(r_i\le1/m\) 与整数 \(a_i\)，每个 \(a_i r_i\in\mathbb Z\)，各节点分母及 \(\sum|a_i|\) 均为 \(m^{O(1)}\)。令 \(X_v=\sum a_i F_v(1+r_i)\)，可同时满足
\[
 e^{-C m\log m}\le X_\infty-\gamma\le e^{-c m\log m},
 \qquad X_p\equiv \xi_p\bmod p^{\lfloor\log_p m\rfloor}\quad(5\le p\le m).
\]
全部修正项可保留次数至 \(4m\) 的矩。各指数与节点的乘积为整数，因此 \(e^{X_\infty}\) 可写成有理正数乘以多项式个 Beta 积分的商。

## 两个局部性质

若 \(a,ax\) 都是整数，则 \(a F_p(1+x)\) 在 \(p\) 处整。对 \(v_p(x)<0\) 有
\[
 aF_p(1+x)\equiv-ax\bmod p,
\]
这是因为 \(p\mid a\)，\(\log_p x\in p\mathbb Z_p\)，而展开的其余负次幂项在 \(p\) 处整。对 \(v_p(x)\ge0\)，有 \(F_p(1+x)\in p\mathbb Z_p\)。

在 \(\mathbb Z_p\) 上，\(F_p(1+x)\) 可以用次数至多 \(d\) 的多项式一致逼近到模 \(p^{\lfloor d/p\rfloor}\)。事实上其前向差分为 \(x+1\) 在单位时的对数，在其余点取零。由[有限差分估计](gamma_fredholm_local_zh.md)，原函数第 \(n\) 阶差分在零点至少有 \(\lfloor(n-1)/p\rfloor\) 阶。用 Newton 级数直接得到连续延拓和截断误差。

## 对一个指定素数构造修正

取 \(d=4m\)，沿用[整数网格](gamma_polynomial_grids_zh.md)的 \(U,H,R\)。每个 \(H\) 的根都是阶至多 \(R\) 的单位根，重数至多 \(R\)，且 1 的重数至少为 \(d+1\)。固定 \(5\le p\le m\)，取 \(S\) 为不小于 \(R\) 的最小 \(p\) 幂，令 \(P=S^2\)，定义
\[
 V(X)=\prod_{1\le n\le R,\ p\nmid n}\Phi_n(X),\qquad
 A(X)=V(X^S)^S.
\]
\(V'(1)\) 是 \(p\) 进单位，因为 \(\Phi_1=X-1\)，其他因子在 1 处都是 \(p\) 进单位。把 \(H\) 的根取 \(S\) 次幂，阶数的 \(p\) 部分消失，故 \(H\mid A\)。求导后 \(P\mid j[X^j]A\)，且模 \(p\) 有 \(A(X)\equiv V(X^P)\)。

对 \(A/P\) 使用[被 \(H\) 整除时的取整](gamma_polynomial_grids_zh.md)，得到整数多项式 \(W\)，\(H\mid W\)，
\[
 C_p(X)=A(X)-P W(X)=\sum_j c_jX^j
\]
的次数、系数绝对值和都为 \(m^{O(1)}\)。因为 \(R\le S\le pR\)，所有次数和取整损失可以统一按 \(m\) 的固定次幂估计。此时 \(P\mid jc_j\)，且
\[
 \sum_{P\mid j}(j/P)c_j\equiv V'(1)\not\equiv0\bmod p.
\]
这条关键同余不受取整影响。

取 \(T>m\) 为素数，大小在 \(m^B\) 与 \(2m^B\) 之间，\(B\) 为充分大的固定常数。定义
\[
 Y_{p,v}=T\sum_j c_j F_v(1+j/(PT)).
\]
零下标的函数值为零，可以在最终乘积中省去。对齐次矩的叙述保留零节点。因 \(H\mid C_p\)，所有次数至 \(d\) 的矩为零。每个系数与对应节点的乘积为整数。由两种局部公式和一次矩消失，
\[
 Y_{p,p}\equiv-\sum_{P\nmid j}(j/P)c_j
 =\sum_{P\mid j}(j/P)c_j\not\equiv0\bmod p.
\]
若 \(5\le l\le m,\ l\ne p\) 为素数，全部节点在 \(\mathbb Z_l\) 内，故由多项式逼近，
\[
 Y_{p,l}\equiv0\bmod l^{\lfloor d/l\rfloor}.
\]

## 同时调整

取[多项式乘积](gamma_polynomial_product_zh.md)中已满足 \(a_i r_i\) 为整数的原组合 \(X_v^0\)。对每个 \(p\) 独立选 \(0\le b_p<p^{\lfloor\log_p m\rfloor}\) 使
\(X_p^0+b_pY_{p,p}\equiv\xi_p\bmod p^{\lfloor\log_p m\rfloor}\)。
因 \(\lfloor d/l\rfloor\ge\lfloor\log_l m\rfloor\)，
\(X_v=X_v^0+\sum_p b_pY_{p,v}\) 满足全部要求的同余。

设 \(\deg C_p,\|C_p\|_1\le m^A\)。当 \(B>A+2\) 时，实端 Taylor 余项给
\[
 |Y_{p,\infty}|\ll Tm^A(m^A/T)^{4m+1}.
\]
再增大固定 \(B\)，可使全部修正之和小于原来正误差下界的任意固定小比例。因 \(b_p\le m\)，各个多项式规模的界同时保留。这里控制每个分母，未控制分母的最小公倍数。
