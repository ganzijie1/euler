# 单组逼近的严格正误差

取[最优阶逼近](gamma_bt_cubevaluation_zh.md)的 \(r=1,\ k=m-1,\ n=2^d\)，把对应的 \(R\) 记作 \(R_{d,k}\)。定义
\[
 C_{n,k}=[z^{2k}]\frac{(1+z)^{2n-1}}{(1-z)^{2n+1}},\qquad
 E_{n,k}=\frac{2k+1}{4n C_{n,k}}\int_0^1 t^{2k}
 \left(\frac{1-t}{1+t}\right)^{2n}dt .
\]
则对每个正奇数 \(d\) 和 \(k\ge0\)，
\[
 0<(d+1)E_{n,k}\le\gamma-R_{d,k}\le(d+2)E_{n,k}.
\]
这也覆盖二进分母发生抵消的下标。

## 正测度与极小值

设 \(w(t)=1/(e^{2\pi\sqrt t}-1)\)，\(v(t)=w(t)-w(4t)=1/(2\sinh(2\pi\sqrt t))\)。则
\[
 -F_1(X)=\int_0^\infty \frac{\rho(t)}{X^2+t}\,dt,\qquad
 \rho=(d+1)w(t)-dw(4t)=(d+1+e^{-2\pi\sqrt t})v(t).
\]
对正密度 \(\eta\)，定义
\[
 D_k(\eta)=\min_{\deg Q\le k,\ Q(-n^2)=1}
 \int_0^\infty Q(t)^2\frac{\eta(t)}{n^2+t}\,dt.
\]
在实多项式中极小化。可变方向为 \((n^2+t)P(t)\)，其中 \(\deg P<k\)，因此极小元是对 \(\eta\) 的 \(k\) 次正交多项式在 \(-n^2\) 处归一化所得。对 \(\rho\)，前篇的 \(A_1(-t)\) 满足这一正交条件，因为负次项的前 \(k\) 项消失。多项式除法得到 \(\gamma-R_{d,k}=\int Q(t)\rho(t)/(n^2+t)\,dt=D_k(\rho)\)，最后一步用 \(Q-1\) 是可变方向。故只需计算 \(D_k(v)\)。

## 对照测度的精确值

换元 \(x=2\sqrt t\) 后偶延拓，令 \(d\mu=x\,dx/(8\sinh\pi x)\) 于实轴。取
\[
 \sum_{j\ge0}P_j(x)z^j=\frac{\exp(2x\arctan z)}{1+z^2}.
\]
直接对正半轴展开 \(1/\sinh(\pi x)\) 并合并两侧，利用余割平方的部分分式，得到
\(\int e^{2ax}d\mu=1/(16\cos^2 a)\)，其中 \(|\Re a|<\pi/2\)。故两个生成函数的乘积对 \(\mu\) 积分为 \(1/(16(1-zw)^2)\)，证明正交性。偶多项式 \(P_{2k}(x)\) 的次数为 \(2k\)，且 \(P_{2k}(2in)=(-1)^k C_{n,k}\)。再把一个生成函数换成 \(e^{isx}\)，取系数得到
\[
 \int e^{isx}P_{2k}(x)d\mu(x)
 =\frac{(-1)^k(2k+1)\tanh^{2k}(s/2)}{16\cosh^2(s/2)}.
\]
用 \(1/(n^2+x^2/4)=(2/n)\int_0^\infty e^{-2ns}\cos(sx)\,ds\)，令 \(t=\tanh(s/2)\)，代入极小元的一次积分表达式即得 \(D_k(v)=E_{n,k}\)。

固定 \(n\)，随 \(k\to\infty\)，由最高阶极点和端点积分分别得
\[
 C_{n,k}\sim2^{2n-1}(2k)^{2n}/(2n)!,\quad
 E_{n,k}\sim \frac{((2n)!)^2}{2n(4k)^{4n}}.
\]
因此要用这一列判定无理性，需要在某一参数范围控制最简分母与 \(E_{n,k}\) 的乘积。
