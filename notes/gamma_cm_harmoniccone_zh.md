# 二次幂下标上的有理上界与符号判据

固定 \(m\ge0,\ J=\{1\}\cup\{2,4,\ldots,2m\}\)。写 \(W(X)=\sum_i w_i X^i\)，对应下标 \(a_i=2^i\)，令
\[
 B=W(1),\quad T=\sum_i w_iH_{2^i},\quad
 E(W)=T-B\gamma-W'(1)\log 2.
\]
给定 \(B\in\mathbb Q_{>0}\)，下面一族有理权重满足 \(W'(1)=0\)，消去 J 的矩，且 T 的取值恰为所有严格大于 \(B\gamma\) 的有理数。构造同时给出了有限支撑下的精度限制。

## 核的单调性

令
\[
 A(X)=\prod_{j\in J}\frac{X-2^{-j}}{1-2^{-j}}
 =\sum_{i=0}^{m+1} a_i X^i,\qquad \lambda=A'(1).
\]
对 W 定义
\[
 R_W(y)=\sum_i\frac{w_i}{4^i+y},\qquad
 U_W(t)=\int_0^t R_W(s^2)\,ds.
\]
若 \(W(1/2)=0\)，则 \(U_W(\infty)=0\)。由 Binet 公式和分部积分，
\[
 E(W)=-2\int_0^\infty f(t)R_W(t^2)\,dt
 =2\int_0^\infty f'(t)U_W(t)\,dt,\qquad
 f(t)=\frac{t}{e^{2\pi t}-1}.
\]
这里 \(f'<0\)。偶次矩消失给出
\[
 R_A(y)=\frac{y^m(y-c)}{\prod_{i=0}^{m+1}(y+4^i)}
\]
且 \(c>0\)，因为积分为零。于是 \(U_A(t)<0\) 对一切 \(t>0\) 成立。

更强地，\(V(t)=-tU_A(t)\) 严格递增。在 \(t\le\sqrt c\) 直接求导即可。在其右侧，
\[
 V(t)=\int_1^\infty \frac{(tu)^2 R_A((tu)^2)}{u^2}\,du.
\]
当 \(y>c\) 时 \(yR_A(y)=(1-c/y)\prod_i(1+4^i/y)^{-1}\) 严格递增。所以
\[
 -tU_{X^iA}(t)=V(t/2^i)>V(t/2^{i+1}).
\]
特别地 \(e_i=E(X^iA)\) 严格递减到零，且 \(d_i=e_i-e_{i+1}>0\)。在积分中将 \(R_A\) 在零处展开，得到
\[
 e_i\sim C_m 4^{-(m+1)i},\qquad
 C_m=\frac{2c}{\prod_{l=0}^{m+1}4^l}
 \int_0^\infty f(t)t^{2m}\,dt>0 .
\]
支配收敛可用 \(R_A(y)/y^m\) 在正半轴有界证明。

## 有限区间的全部值

对 \(k\ge1\) 令
\[
 W=A\left(BX^k+\sum_{i=0}^{k-1}s_i(X^i-X^{i+1})\right),\quad
 s_i\in\mathbb Q_{\ge0},\quad \sum_i s_i=B(k+\lambda).
\]
对数条件正是最后的总和条件。由上面的严格单调性，\(U_W<0\)，且
\[
 T-B\gamma=B e_k+\sum_i s_i d_i.
\]
因此 T 恰好取遍闭区间
\[
 B\gamma+B e_k+B(k+\lambda)[\min_{i<k}d_i,\max_{i<k}d_i]
\]
内的有理数。两端点均由有理权重实现，内部作有理凸组合即可。左端与 \(B\gamma\) 的差为 \(\Theta_m(Bk4^{-(m+1)k})\)，右端趋于无穷，证明文首结论。由渐近式，充分大时最小值在 \(i=k-1\) 取得。

## 对无理性问题的含义

只要 B、T 是整数，权重本身可以是有理数。上述结果表明，找到该族中 \(0<T-B\gamma\to0\) 的整数对，与证明 \(\gamma\) 无理等价。反向用无理旋转稠密性即可。因此单独证明每个 k 都有满足符号条件的有理权重，尚不足以推出无理性。还需要控制 T 和 B 的共同分母，或直接构造逼近左端的整数对。

