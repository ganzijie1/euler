# 三阶伴随解的首根与临界点共用同一个渐近常数

在[正交性](gamma_period_cmf_zeros_zh.md)的记号下，假设 \(d\to\infty,\ d/n\to0\)。记 \(x_1\) 为 \(F_{n,d}\) 首个正零点，\(\xi_1\) 为归一化后的首个临界点。以下推导待复核。
\[
 x_1\sim\xi_1\sim\frac{4d^3}{27n^2}.
\]

## 首个临界点

令 \(T=d^3/n^2,\ c=4/27\)。[初等界](gamma_period_cmf_barrier_zh.md)已给出 \(\liminf\xi_1/T\ge c\)。若某子列 \(\xi_1\ge(c+\epsilon)T\)，对 \(z\le(c+\epsilon/2)T\) 写
\[
 h=z^d e^{-z}W_{n,d},\quad p=D\log h=d-z-\sum_j z/(\xi_j-z).
\]
在 \(z=cT/2\) 处，势函数迭代给 \(d-p\le d/3\)，因为迭代的终点至少为 \((c+o(1))T\)。比较各分母知在上述整个区间上 \(p,Dp,D^2p=O_\epsilon(d)\)。代入[三阶方程](gamma_period_cmf_wronskian_zh.md)后除以 \(d^3 h\)，得一致关系
\[
 (p/d)^2(1-p/d)=z/T+o(1).
\]
从 \(cT/2\) 到右端点，\(p\) 不能经过零，故右端点处 \(p/d\ge0\)，而非负数上的左边最大值为 \(c\)，矛盾。

## 竖线反演

令
\[
 f(w)=\sum_{i=0}^n\binom ni^2 w^i(\log w+2H_{n-i}-2H_i).
\]
由[拉普拉斯变换](gamma_period_cmf_barrier_zh.md)，\(z^d F_{n,d}(z)\) 是 \(s^{-d-1} f(1/s)\) 的逆变换。令 \(a=s^{-1/2}\)。在实 \(s>1\) 的积分式内作 \(t=a e^u\)，再置 \(v=4a\sinh^2(u/2)/(1-a)^2\)，得
\[
 f(1/s)=-2(1-a)^{2n}J(a),\qquad
 J(a)=\int_0^1\frac{(1-v)^n}{\sqrt v\sqrt{v+4a/(1-a)^2}}\,dv .
\]
当 \(\Re s\) 充分大时按主支解析延拓成立。

## 首根的下界

固定 \(0<X<c\)，取 \(z=XT\)。写 \(\sigma>1\) 为正实鞍点，满足
\[
 \sigma z+\frac{n}{\sqrt\sigma-1}=d,\quad
 \frac{n}{d(\sqrt\sigma-1)}\longrightarrow u,\qquad
 u^2(1-u)=X,\quad 0<u<2/3.
\]
代入 \(\sigma=(1+n/(d u_n))^2\) 并用简单根连续性可知该支存在。令 \(a_0=\sigma^{-1/2},\ s=\sigma(1+it)\)，把竖线反演的主指数相对 \(t=0\) 写为
\[
 \Phi(t)=i\sigma zt-d\log(1+it)
 +2n\log\frac{1-a_0(1+it)^{-1/2}}{1-a_0}.
\]
有 \(\Phi'(0)=0,\ \Phi''(0)/d\to-(1-3u/2)<0\)。全轴上对 \(\lambda>0\) 有
\[
 1-\Re(1+it)^{-\lambda}
 \le(\lambda+\lambda^2)\log(1+t^2)/2,
\]
由 \(1-\cos x\le x^2/2,\ (\arctan t)^2\le\log(1+t^2)\) 得到。故
\[
 \Re\Phi(t)\le
 \left[-d/2+2n\sum_{k\ge1}\frac{a_0^k}{k}\frac{k(k+2)}8\right]\log(1+t^2)
 \le -\epsilon_X d\log(1+t^2).
\]
最后括号除以 \(d\) 趋于 \(-1/2+3u/4\)。

令 \(a=a_0(1+it)^{-1/2}\)。因 \(4a/(1-a)^2\) 的实部与 \(|a|\) 一致可比，\(|J(a)|/J(a_0)\ll(1+t^2)^{1/8}\)，在 \(t\to0\) 时比值 \(J(a)/J(a_0)\to1\)，可逐个被积因子比较。取 \(t=v/\sqrt d\)，在有界 \(v\) 上由三阶导数 \(O(d)\) 得高斯极限，尾部由上界控制。于是
\[
 z^d F_{n,d}(z)
 \sim-\frac{2 e^{\sigma z}\sigma^{-d}(1-a_0)^{2n}J(a_0)}
 {\sqrt{2\pi d(1-3u/2)}}<0 .
\]
结合 \(\xi_1/T\to c\) 及归一化函数在首临界点前严格递增，得到 \(x_1>XT\)。令 \(X\uparrow c\)，由 \(x_1<\xi_1\) 完成证明。

特别地，若 \(d/n^{2/3}\to\lambda>(27/4)^{1/3}\) 为有限值，则 \(z=1\) 最终在首根左侧，对应有理近似 \(-V(1)/U(1)>\gamma\)。
