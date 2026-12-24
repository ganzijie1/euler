# 带精确调和投影的整数系数指数积分逼近

考虑
\[
 Q(x)=\sum_{j=0}^N a_j x^j/j!,\quad a_j\in\mathbb Z,\qquad
 B(Q)=\sum a_j,\qquad A(Q)=\sum a_j H_j .
\]
在 \(d\mu=e^{-x}dx\) 上有 \(\int Q\,d\mu=B(Q)\) 和 \(\int Q\log x\,d\mu=A(Q)-\gamma B(Q)\)。下面用范数
\(\|Q\|_*=\int |Q|(1+|\log x|)\,d\mu\)。

**闭包命题。** 对任意整数 \(B\) 和有理数 \(A\)，满足 \(B(Q)=B,\ A(Q)=A\) 的上述多项式在此范数下的闭包恰为满足同样两个积分条件的实可积函数。此命题不假设 \(\gamma\) 无理。

## 整数基本块

对于 \(0\le k\le m\)，令 \(j=m-k\)，
\[
 U_{m,k}(x)=\sum_{i=0}^k(-1)^i\binom ki\frac{x^{j+i}}{(j+i)!}
 =\frac{x^j L_k^{(j)}(x)}{j!\binom mk}.
\]
由广义 Laguerre 正交范数和柯西不等式，
\[
 \|U_{m,k}\|_*\le C(1+\log(j+1))\binom mk^{-1/2}.
\]
确实在概率测度 \(x^j d\mu/j!\) 下，相应 Laguerre 多项式平方均值为 \(\binom mk\)，对数二阶矩为 \((H_j-\gamma)^2+\zeta(2)-\sum_{i=1}^j i^{-2}\)。若 \(k\ge1\)，则 \(B(U)=0\) 且
\[
 A(U)=-\int_0^1 t^j(1-t)^{k-1}\,dt=-\frac1{k\binom mk}.
\]

## 整数化

实多项式在该范数下稠密。否则存在非零有界函数与所有多项式正交，所对应的带权有限测度有指数矩，拉普拉斯变换在零点所有导数为零，继而傅里叶变换恒零，矛盾。可先取常数项为零的逼近多项式，因对额外乘 \(x\) 的测度同一论证成立，逼近目标除以 \(x\) 再乘回即可。用 \(x\) 作微小修正可保证质量为 \(B\)。

对任意实多项式 \(Q\) 如此选取，将其系数多项式 \(\sum a_j z^j\) 在基底 \(z^{N-k}(1-z)^k\) 中展开，\(N\ge\deg Q\)。两端系数为 \(B,0\)，其余取最近整数，换回阶乘基。所得多项式质量仍为 \(B\)，范数误差
\[
 \le C(1+\log N)\sum_{k=1}^{N-1}\binom Nk^{-1/2}\ll(1+\log N)/\sqrt N.
\]
最后一步分出两端各两项，中间用 \(\binom N3\) 下界即可。

## 小有理数的精确修正

给定充分小的非零有理数 \(\eta\)，可构造整数阶乘基多项式 \(V\)，使
\[
 B(V)=0,\quad A(V)=\eta,\qquad
 \|V\|_*\ll |\eta|^{1/6}\log(2/|\eta|).
\]
取 \(M=\lfloor|\eta|^{-1/6}\rfloor\)，\(d_m=6\binom m6=m\binom{m-1}5\)。选择 \(N\ge2M\) 足够大，使 \(\operatorname{den}\eta\) 整除 \(\operatorname{lcm}(1,\ldots,N)\)。由于每个 \(1\le j\le N\) 在 \([M,N]\) 有倍数，故 \(D_N=\operatorname{lcm}(d_M,\ldots,d_N)\) 为 \(\operatorname{den}\eta\) 的倍数。

令 \(D_m=\operatorname{lcm}(d_M,\ldots,d_m)\)。由 \(d_m/d_{m-1}=m/(m-6)\)，增长因子 \(q_m=D_m/D_{m-1}\) 整除 \(m\)。从 \(m=N\) 逆序降到 \(M+1\)，从当前余量 \(r\) 中减去 \(c_m/d_m\)，使新余量落在 \(D_{m-1}^{-1}\mathbb Z\)。这总能取 \(|c_m|\le q_m/2\)，因为 \(1/d_m\) 生成对应循环商。最后余量为 \(c_M/d_M\)，
\[
 |c_M|\ll M^6\left(|\eta|+\sum_{m>M}m^{-5}\right)\ll M^2 .
\]
故 \(V=-\sum_{m=M}^N c_m U_{m,6}\) 满足两个等式，且范数至多
\(O(M^{-1}\log M+\sum_{m>M}m^{-2}\log m)=O(M^{-1}\log M)\)。

整数化所得多项式与目标有相同质量，故其调和投影与目标 \(A\) 之差为趋零的有理数。用上述修正即得闭包命题。反向包含由两积分泛函的连续性给出。

## 最优值与非零性

在上述 \(A,B\) 约束下
\[
 \inf_Q\int |Q\log x|\,d\mu=|A-B\gamma|,\qquad
 \inf_Q\|Q\|_*=|B|+|A-B\gamma|.
\]
三角不等式给下界。若 \(B\ne0\)，在 \(y=\log x\) 坐标中取总质量 \(B\)、以 \((A-B\gamma)/B\) 为中心的均匀有符号测度，令支撑区间缩为一点。它对 \(d\mu\) 有密度，且满足两项约束。若 \(B=0\)，在 \(y=\pm R\) 取半宽为 1 的两个均匀测度，质量分别为 \(\pm A/(2R)\)，令 \(R\to\infty\)。闭包命题给出上界。

若 \(\gamma=A/B\)，第一式下确界为零，每个可行多项式仍有正的绝对值积分，而带符号的积分恒零。故小绝对值积分无法排除该候选。若另能做到 \(Q(x)\log x\) 固定符号，则非零 \(Q\) 的带符号积分必非零，闭包论证没有保持这个性质。

[整数检验](../check_gamma_laguerre_lattice.py)对 \(30\le N\le230\) 的 201 个目标，用阶乘基逐项累加调和数，精确核对了质量与调和投影。
