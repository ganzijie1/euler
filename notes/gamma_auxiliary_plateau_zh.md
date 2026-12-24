# 有理假设下最小高度保持不变的区间

取[一致权重](gamma_auxiliary_uniform_zh.md)中的 \(L=L_N\)，\(x_N=-\log P_N\)。记 \(F_N(\delta)\) 为满足
\[
 |L\log(u/v)-x_N|\le\delta
\]
的互素正整数对中 \(\max(u,v)\) 的最小值。

若 \(\gamma=a/b\) 为既约正有理数，充分大时 \(K=bL/a\) 是整数。令 \(n=\lfloor N/2\rfloor\)，用[对角逼近](gamma_auxiliary_error_zh.md)的记号写
\[
 p_n=D_n K^n A_n(1/K),\qquad q_n=D_n K^n B_n(1/K).
\]
则在整个区间
\[
 \frac{4}{n q_n^2}\le\delta\le\frac{L}{10q_n^2}
\]
上 \(F_N(\delta)=p_n\)，且达到最小值的分数唯一。

## 证明

\(p_n,q_n\) 的系数由 \((2n-j)!/((n-j)!j!)\) 乘以符号给出。除 \(j=n\) 的常数项外这些系数都是偶数，因为它们等于 \(\binom nj(2n-j)!/n!\)，当 \(j=n-1\) 时是 \(n(n+1)\)，更低时含两个连续正整数因子。两个多项式都是奇数值。由相邻 Padé 逼近的匹配阶数，\(A_n B_{n-1}-B_n A_{n-1}\) 是 \(X^{2n-1}\) 的倍数，比较最高次系数得
\[
 p_n q_{n-1}-q_n p_{n-1}=2(-1)^{n-1}.
\]
故 \(p_n,q_n\) 互素。

由积分误差公式及 \(L/K=\gamma<1\)，
\[
 |L\log(p_n/q_n)-\gamma|\le
 \frac{2\gamma}{(2n+1)(D_n K^n)^2}
 \le \frac{1}{nq_n^2}.
\]
由 \(\log q_n=(1/2+o(1))N^2\) 及 \(\log|x_N-\gamma|=-(2+o(1))N^2\)，所给分数在区间内始终合格。

若另有不同的分数 \(u/v\) 合格且 \(u,v\le p_n\)，则
\[
 |u/v-p_n/q_n|\ge\frac1{p_n q_n}>\frac{1}{2q_n^2}.
\]
另一方面两个比值都趋于 1，且两对数相差至多 \(2\delta/L\)，故由均值定理左边小于 \(4\delta/L\)，矛盾。

## 不含候选分母的检验

记 \(\mathcal I_N=[\exp(-1.1N\log L),\exp(-0.9N\log L)]\)。若 \(\gamma\) 有理，充分大的每个 \(N\) 上，\(F_N\) 在 \(\mathcal I_N\) 中都有一个端点比至少 \(L\) 的常值区间。要推出无理性，证明在无穷多个 \(N\) 上不存在这样的区间便已足够。

## 有理逼近的必要条件与检验

令 \(y_N=P_N^{-1/L}\)。由上述分数及指数函数均值定理，若 \(\gamma\) 有理，充分大的每个 \(N\) 都有互素正整数 \(u,v\) 满足
\[
 L^{\lfloor 2N/5\rfloor}\le v\le L^{\lceil3N/5\rceil},\qquad
 v|v y_N-u|\le \frac4{nL}.
\]
确实，取上文的 \(u=p_n,v=q_n\)，并用 \(\log q_n/(N\log L)\to1/2\)。[区间脚本](verify_gamma_auxiliary_fraction.py)从 Gamma 乘积本身计算 \(y_N\)，用 Legendre 连分数判据把待检验的分数缩小到收敛分数。对 \(N=24,32,40,48,64,80,100\) 逐层分别检查了 107、240、242、379、727、1078、1611 个收敛分数，均不满足该不等式。有限检验无法约束假设中的起始层。
