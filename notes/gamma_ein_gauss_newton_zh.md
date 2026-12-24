# 用整数节点的差分提高局部下界

沿用[分素数估计](gamma_ein_gauss_prime_zh.md)的记号。对固定素数 \(p\)，设 \(D=o(k)\)，则
\[
 \liminf_{k\to\infty} v_p(C_*)/k\ \ge\
 \frac{1-p^{-2}}{p(p-1)} .
\]
这里 \(D\ge100\sqrt k\) 保证插值有解。关键是可让测试多项式在整数节点上同时消去许多低阶差分。

## 选择测试多项式

记 \(a=\lfloor(k-1)/p\rfloor,\ J=(t^p-t)^a\)。取奇数 \(m=2R-1=a-O_p(\log k)\)，使 \(a-m\) 至少为 \(100p\log k\)，若 \(p\) 为奇数再要求 \(p\mid m\)。设 \(R_0=R,\ R_1=R-1\)。对任意多项式 \(f\)，在每个整数 \(0\le i<p\) 处写
\[
 f(i+u)=\sum_n f_{i,n}u^n,\quad
 G_{i,\epsilon}(s)=
 \sum_{n\ge0} w_{n,\epsilon} f_{i,2n+\epsilon}s^n,\quad
 w_{n,\epsilon}=(2n+\epsilon)!/n!,\quad\epsilon=0,1 .
\]
这是 \(e^{s\partial_t^2}\partial_t^\epsilon f\) 在 \(i\) 的值。把 \(G\) 写成降阶乘 \((s)_{\underline l}\) 的线性组合。对 \(l<R_\epsilon\)，要求对应系数为零，等价于
\[
 f_{i,2l+\epsilon}+
 \sum_{n>l} {n\brace l}\,(w_{n,\epsilon}/w_{l,\epsilon}) f_{i,2n+\epsilon}=0 .
\]
花括号为第二类 Stirling 数。权重相邻比为 \(2(2n-1)\) 或 \(2(2n+1)\)，均为整数，且从 \(R_\epsilon-1\) 到 \(R_\epsilon\) 的比值为 \(2m\)，被 \(p\) 整除。

将这些方程限制到次数小于 \(pm\) 的多项式。模 \(p\) 后高阶系数全部消失，剩余为各节点前 \(m\) 项 Taylor 系数上的单位上三角变换。由中国剩余定理，矩阵在 \(\mathbb Z_{(p)}\) 上可逆。

代入 \(J\) 时，\(v_p(J_{i,n})\ge\max(0,a-n)\)，这是因为 \(i^p-i\) 被 \(p\) 整除。每个方程的残差估值至少为 \(5\log_p k\)（充分大时）。具体地，当 \(2n+\epsilon\le(a+m)/2\) 时用该系数界，否则 \(n-l\ge(a-m)/4-1\)，由权重比中每 \(p\) 个因子至少一个被 \(p\) 整除得到。故存在次数小于 \(pm\)、系数估值至少 \(5\log_p k\) 的修正项 \(E\)，使 \(f=J+E\) 满足全部方程。由于原目标 \(H\) 的前 \(k\) 阶导数的分母估值至多 \(\log_p k\)，该修正不改变[原测试的最低估值](gamma_ein_gauss_prime_zh.md)。

## 从代表元移至任意整数

现在 \(G_{i,\epsilon}(s)=\sum_{l\ge R_\epsilon} b_l(s)_{\underline l}\)，其中
\(v_p(b_l)\ge v_p(w_{l,\epsilon})\ge l/(p-1)-O_p(\log k)\)。
对整数 \(s\)，第 \(j\) 阶导数满足
\[
 v_p(\partial_s^j(s)_{\underline l})
 \ge v_p(j!)+\sum_{h\ge1}\max(0,\lfloor l/p^h\rfloor-j).
\]
这是因为每个乘积删去 \(j\) 个因子，剩下的倍数仍可按各次幂计数。

欲估计 \(e^{s\partial_t^2}\partial_t^d f\) 在 \(i+pu\) 处的值，其中 \(s,u\) 为整数，\(0\le d\le D\)。Taylor 展开的第 \(b\) 项为
\[
 \frac{(pu)^b}{b!}\partial_s^j G_{i,\epsilon}(s),\qquad
 2j+\epsilon=b+d .
\]
对其中第 \(l\) 个降阶乘，估值至少为
\[
 \frac l{p-1}+\left(2-\frac1{p-1}\right)j
 +\max(0,l/p-j)+\max(0,l/p^2-j)
 -O_p(D+\log k).
\]
这里使用 \(b=2j+O(D+1)\) 和阶乘估值。右边在 \(j=l/p^2\) 处取最小值（\(p=2\) 时允许平坦区间），为
\[
 \frac{2l}{p-1}(1-p^{-2})-O_p(D+\log k).
\]
由于 \(2l\ge m-1=k/p-O_p(\log k)\)，每个允许的辅助单项式在该测试下均有开头所需的估值。对 \(H\) 的估值至多为 \(v_p(2)\)，故得结论。

对全部素数取有限集后令其扩大，得到
\[
 \liminf\frac{\log C_*}k\ \ge\
 1+\sum_p(1-p^{-2})\frac{\log p}{p(p-1)} .
\]
