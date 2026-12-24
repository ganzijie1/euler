# 整函数伸缩解与三阶增长

对整数 \(a,b\) 且 \(b\ne0\)，记
\[
 F(t)=(1+\theta)\left[6b(e^{-t^2}-e^{-t^3})+2at^2e^{-t^2}\right],\qquad
 \theta=t\,d/dt .
\]
积分 \(\int_0^\infty F(t)\,dt/t=a-b\gamma\)，由 \(\Gamma(s/2)/2-\Gamma(s/3)/3\) 在 0 处的常数项 \(-\gamma/6\) 得出。

存在整函数 \(U_p\)，按素数编号，在零点的所有导数都是整数，满足
\[
 F(t)=\sum_p(U_p(t)-U_p(pt)),\qquad
 \sum_p\sup_{|t|\le r}(|U_p(t)|+|U_p(pt)|)\le C\exp(C(1+r)^3).
\]
沿正实轴，除 2 分量外一范数之和有限，且
\[
 U_2(t)=(b\gamma-a)/\log 2+O(e^{-ct}) \quad (t\to+\infty).
\]
所以所有分量的一范数之和有限等价于 \(a=b\gamma\)。此处一范数以 \(dt/t\) 为测度。三阶增长的幂次无法降低，因为沿 \(t=-r\) 原核已有 \(e^{r^3}\) 级增长。

## 初始解

取 \(s_j=2\pi i j/\log2\)。沿用[圆周分布插值](gamma_mellin_two_zh.md)，令
\[
 c_j=\frac{3\widehat F(s_j)}{(1-3^{-s_j})\Gamma(s_j/3)},\quad j\ne0,\qquad c_0=0 .
\]
由 Stirling 公式，\(\Gamma(s_j/2)/\Gamma(s_j/3)\) 指数衰减，分母的伸缩因子倒数由前引对数线性形式估计至多多项式增长。于是存在正实紧区间上的实分布 \(\mu\) 满足 \(\langle\mu,x^{-s_j/3}\rangle=c_j\)，这里在对数坐标用周长 \((\log2)/3\)。令 \(U_3(t)=\langle\mu,e^{-xt^3}\rangle\)。它在零点取零，非零频率上的 \(\Delta_3 U_3\) 与 \(F\) 相同。故
\[
 G=F-\Delta_3U_3,\qquad U_2(t)=-\sum_{l\ge1}G(t/2^l)
\]
给出整函数解。由零点消失和紧支分布的有限阶性得上述三阶增长界。由周期和公式 \(U_2(t)=\sum_{l\ge0}G(2^lt)+(b\gamma-a)/\log2\) 对正实数成立。这两个初始分量具有所需尾部估计。

## 可用的素数参数

当 \(n\) 充分大时有
\[
 \gcd_{q\le n^{2/3},\,q\ {\rm prime}}(q^n-1)
 =\prod_{\substack{p>n^{2/3},\,p\ {\rm prime}\\p-1\mid n}}p.
\]
在[半径证明](gamma_mellin_radius_zh.md)中把光滑数上界改为 \(n^{2/3}\)。对 \(X\le2n\)，不满足光滑性的整数至多
\[
 X\sum_{n^{2/3}<q\le2n,\ q\ {\rm prime}}\frac1q
 =X(\log(3/2)+o(1))<X/2.
\]
这里使用素数倒数和的 Mertens 公式。因 \(p^2>2n\)，同样的根数论证逐项适用。

以上每个 \(p\) 都整除 \(F^{(n)}(0)\)。若 \(n=p-1\)，由 \(1+\theta\) 给出。若 \(n\ge2(p-1)\)，每个非零项带有 \(n!/\lfloor n/d\rfloor!\) 作为因子，\(d=2,3\)。在 \((n/2,n]\) 中存在 \(p\) 的倍数，因为 \(n<2p\) 时可取 \(p\)，而 \(n\ge2p\) 时区间长至少 \(p\)。
## 逐阶整化及增长

令 \(M_n=\max(C_0,\lfloor n^{2/3}\rfloor)\)，其中 \(C_0\) 足够大使所有例外小阶都有 \(M_n\ge n+1\)。此时所有 \(p\le M_n\) 的 \(1-p^n\) 的最大公因数都整除 \(F^{(n)}(0)\)。对小阶使用[全部素数的根数论证](gamma_mellin_all_zh.md)。第 \(n\) 阶取整数目标导数，对每个奇素数在模 \(2^n-1\) 的允许剩余类中取最近值，2 分量吸收变化。按照[逐阶修正](gamma_mellin_disk_zh.md)取
\[
 H_{p,n}(t)=c_{p,n}\frac{t^n}{n!}e^{-2t},\qquad |c_{p,n}|\le1/2.
\]
给 \(U_p\) 加 \(\Delta_2H_{p,n}\)，给 \(U_2\) 减 \(\Delta_pH_{p,n}\)。由于 \(M_n\) 单调，尚未启用的参数无须处理。

每一项在圆盘上只需估计 \(|x|\le Cn^{2/3}r\) 的情形。由 \(y^n/n!\le 2^{-n}e^{2y}\) 和 Young 不等式，
\[
 |H_{p,n}(x)|\le 2^{-n}e^{4|x|}
 \le 2^{-n/2}\exp(C' r^3).
\]
每阶项数为 \(O(n^{2/3})\)，故全平面正规收敛并有要求的增长界。正轴上 \((3x/2)^n/n!\le e^{3x/2}\) 给出 \(|H_{p,n}(x)|\le (2/3)^n e^{-x/2}\)，且一范数至多 \(2^{-n}/n\)。这同时完成绝对可积性与极限的检查。

