# Laguerre 变换的连接常数与有理留数

用[正矩](gamma_positive_laguerre_zh.md)的 \(p_n,Q_n\)，定义
\[
 P(s)=\sum_{n\ge0}p_n s^n/n!,\quad
 B(s)=\sum_{n\ge0}\frac{s^n}{n!(n+2)^2}
 =\int_0^1 x(-\log x)e^{sx}\,dx,\qquad
 T(z)=\frac{P(z/(z-1))}{1-z}.
\]
初值 \(T(0)=1\)。由矩递推，
\[
 (1-s)^2P'-(2-s)P=B(s)-1,\qquad
 (e^z T)'=\frac{e^z}{1-z}(1-B(z/(z-1)))=:f(z).
\]
其中第一式常数项为 \(-3/4\)，单独由初值给出。T 的第 n 个 Taylor 系数为 \(\mathcal P(L_n)\)，这里 \(\mathcal P(x^k)=p_k\)。

## 实轴连接

由 \(\sum Q_n s^n/n!=e^{s/(1-s)}/(1-s)\)，\(e^z T\) 是 P 与此生成函数之比。由 \(p_n/Q_n\to\gamma\) 及 \(Q_n>0\)，在 \(s\uparrow1\)，即 \(z\to-\infty\) 时它趋于 \(\gamma\)。所以
\[
 \gamma=1-\int_0^\infty\frac{e^{-u}}{1+u}(1-B(u/(1+u)))\,du.
\]
这是实数正积分的差，因为 \(0<B(s)\le e/4<1\) 对 \(0\le s\le1\) 成立。

## 唯一有限奇点处的留数

有 \(\mathrm{Res}_{z=1} f=-1\)。令 \(w=z-1\)，取 \(e^w B(1+1/w)\) 的常数项，得到
\[
 \int_0^1 x(-\log x)F(x)\,dx,\qquad
 F(x)=e^x\sum_{j\ge0}x^j/(j!)^2.
\]
直接计算 \(\theta=x\,d/dx\) 满足 \(x^2 F=2\theta(xF)-\theta^2 F\)。乘 \((-\log x)/x\) 积分分部，原积分为 \(2\int_0^1 F(x)dx-F(1)+1\)。逐项积分给出
\[
 \int_0^1 F(x)dx=e\sum_{j\ge k\ge0}\frac{(-1)^{j-k}}{j! k!}-e^{-1}
 =\frac{F(1)-e^{-1}}2 .
\]
最后一步将三角区域与转置区域相加，补回对角线。因此常数项为 \(1-e^{-1}\)，留数为 \(-e(1-(1-e^{-1}))=-1\)。

于是 \(e^z T\) 沿正向一周增加 \(-2\pi i\)。任意有理数 r 对应的 \(e^z T-r\) 都有同一变化量，只有 \(r=\gamma\) 时它在实轴负无穷处趋零。单独的闭路积分不能判定这个衰减条件是否落在有理初值上。

## 负轴衰减与唯一 Borel 极点

令 \(w=1-z>0,\ U(w)=T(1-w)-\gamma e^{w-1}\)。则
\[
 U(w)=\int_0^\infty e^{-wt}\frac{1-J(t)}{1+t}dt,\qquad
 J(t)=\int_0^1 x(-\log x)e^x J_0(2\sqrt{xt})dx .
\]
事实上 \(U'-U=-(1-B(1-1/w))/w\)。将 \(J_0\) 的级数逐项 Laplace 积分可知右侧积分满足同一方程，绝对项积分有限。又 \(e^{-w}U(w)\to0\)，而 \(|J(t)|\le B(1)\) 对正实 t 成立，故两解相等。由此
\[
 (1-B(1))e^w E_1(w)\le U(w)\le(1+B(1))e^w E_1(w),\qquad
 wU(w)\to1-B(1).
\]
前面的留数计算说明 \(1-J(-1)=e^{-1}\)。因此 Borel 核只有一个简单极点，减去 \(e^{-1}/(1+t)\) 后为整函数。

用 \(C(s)=\sum C_n s^n/n!\) 表示[紧支撑正矩](gamma_positive_laguerre_zh.md)的指数生成函数，可进一步精确分离
\[
 U(w)=e^{w-1}E_1(w)+w^{-1} C(1-1/w).
\]
因为 \(R_n=n!\int_0^\infty e^{-t}t^n/(1+t)^{n+1}dt\)，将级数求和后除以 w 得到 \(\int_0^\infty e^{-t}/(w+t)dt=e^w E_1(w)\)，再沿正轴延拓即可。因此指数发散的形式级数部分由单个 Gompertz 核承担，剩余部分在 \(1/w\) 中处处收敛。

取 \(w=1\) 得 \(1-\gamma=E_1(1)+C(0)\)。由正矩级数
\[
 C(0)=\sum_{j\ge0}\frac{(-1)^j}{(j+2)(j+2)!}
 =1-\operatorname{Ein}(1),\quad
 \operatorname{Ein}(x)=\int_0^x(1-e^{-t})dt/t.
\]
于是又得到 \(\gamma=\operatorname{Ein}(1)-E_1(1)\)。对不规则部分的分离保留了完整的原常数问题。
