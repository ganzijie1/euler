# 调和数在连续整数点的对角有理插值

令 \(H_0=0,\ H_n=\sum_{j=1}^n1/j\)，固定任意复数 c 和正整数 d。设
\[
 Q_d(x)=\sum_{j=0}^d q_j\binom xj,\qquad
 q_j=\binom dj\binom{2d-j}d .
\]
存在唯一的次数不超过 d 的 \(P_{d,c}\) 使
\(E(n)=Q_d(n)(H_n-c)-P_{d,c}(n)\) 在 \(0,\ldots,2d\) 为零。此时
\[
 E(2d+1)=\frac1{(2d+1)\binom{2d}d},\qquad
 \lim_{x\to\infty}P_{d,c}(x)/Q_d(x)=3H_d-c .
\]

## 差分计算

记 \(\Delta f(x)=f(x+1)-f(x)\)。对 \(k>j\)，
\[
 \Delta^k\left[\binom xj H_x\right]_{x=0}
 =\binom kj(-1)^{k-j-1}\int_0^1 t^j(1-t)^{k-j-1}dt
 =\frac{(-1)^{k-j-1}}{k-j}.
\]
这是将 \(H_x=\int_0^1(1-t^x)/(1-t)\,dt\) 代入有限差分得到。对 \(k=j\) 则值为 \(H_j\)。

由留数直接验证
\[
 A(z)=\sum_{j=0}^d\frac{(-1)^j q_j}{z-j}
 =\frac{\prod_{j=d+1}^{2d}(z-j)}{\prod_{j=0}^d(z-j)}.
\]
故 \(k>d\) 时 \(Q_d(n)(H_n-c)\) 的 k 阶初始差分为 \((-1)^{k-1}A(k)\)。取前 d 阶及常数项的 Newton 插值多项式即得 P。接下来的 d 阶差分为零，再下一阶为 \(A(2d+1)=(d!)^2/(2d+1)!\)。这也说明所有满足节点条件的非零分母多项式在常数倍意义下唯一，因为部分分式的分子次数至多 d，且有 d 个指定零点。

在 \(z=d\)，A 的常数项为 \((-1)^d(-2H_d)\)，由去掉极点因子后取对数导数得到。故 P 的 d 阶差分为 \(H_d-c+2H_d\)，所求极限成立。

## 整数化

若 \(c=p/q\) 为有理数，P 在整数点的分母整除 \(q\operatorname{lcm}(1,\ldots,d)\)，因其 Newton 系数只用到前 d 个值。令 \(L=\operatorname{lcm}(1,\ldots,2d+1)\)，则
\[
 qL E(2d+1)=\frac{qL}{(2d+1)\binom{2d}d}
\]
为正整数。按素数定理及 Stirling 公式，它的对数为 \((2-\log4)d+o(d)\)（q 固定）。所有含 c 的项在余项中精确消失。故对 \(c=\gamma\) 采用有理假设并按整段分母清除，并不会得到介于 0 与 1 之间的整数。
