# 有理幂之间的约分可以代替单个次数条件

设两个正有理数 \(R_i\) 和正整数 \(d_i\) 满足
\[
 |\log R_i+d_i\gamma|\le \exp(-(a-o(1))N\log N),\qquad i=1,2 .
\]
假设 \(1\le d_1-d_2\le N^{\eta+o(1)}\)，其中 \(0\le\eta<1\)。若 \(\gamma\) 有理，则
\[
 \liminf \frac{h(R_1/R_2)}{N\log N}\ge
 a\,\sup_{k\ge1}\frac1k\left(1-\frac1{(k+1)(1-\eta)}\right).
\]
此处 k 为正整数。例如差为常数可取 \(a/2\)，差不超过 \(\sqrt N\) 可取 \(a/6\)。两个原始指数本身没有大小上限。

设 \(\gamma=u/v\)，在[多指数辅助式](gamma_dwork_logistichermite_zh.md)中取 \(z=-(d_1-d_2)u/v,\ R=R_1/R_2\)，固定 k 使 \((k+1)(1-\eta)>1\)，并令
\(m=\lfloor\lambda N\rfloor,\ \lambda=a/((k+1)(1-\eta))\)。
整数化后的系数对数不超过 \((\lambda+o(1))N\log N\)，解析估计对数不超过
\[
 (\lambda-(k+1)\lambda(1-\eta)+o(1))N\log N
 =(\lambda-a+o(1))N\log N.
\]
代入 R 的误差具有相同上界。非零行的分母对数至多为 \(k h(R)\)，故
\(k h(R)\ge (a-\lambda-o(1))N\log N\)，即得结论。

## 原始权重的判别

若 \(R_i=\prod p^{u_{i,p}}\)，则
\[
 2h(R_1/R_2)=\sum_p |u_{1,p}-u_{2,p}|\log p+|\log R_1-\log R_2|.
\]
故在差为常数时，若能令加权差的上极限小于 \(aN\log N\) 所对应的系数，即可证明无理性。也可对多组 \(R_i\) 做整数线性组合，只要组合系数的绝对值和为 \(\exp(o(N\log N))\)，且合成指数非零。当前的[平移递推](gamma_dwork_logisticrecurrence_zh.md)未保证两次整数化后的赋值向量有如此小的差。
