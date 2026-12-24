# 从欧拉常数的误差到奇数点 zeta 值

设 \(d\ge4\) 为偶数，实权重 \(w_n\) 有限支撑，前 \(d/2\) 个倒数偶次矩为零，且
\[
 \sum|w_n|\le d^{Cd},\quad \|K_w\|_*\le1,\quad \sum w_n\log n=0.
\]
记 \(b=\sum w_n,\ A_r=\sum w_n(\sum_{i=1}^n i^{-r}-1/(2n^r)),\ E=b\gamma-A_1\)。则
\[
 A_3-b\zeta(3)=2\pi^2 E+O_C(e^{-c_C d/\log d})
\]
其中 \(c_C>0\)。这条估计不要求额外的反射条件。

## 精确恒等式

置
\[
 J_k=\int_0^\infty K_w(t)e^{-2\pi kt}\frac{dt}t,\qquad
 T(x)=\sum_n w_n(\psi(n+x)+\psi(n+1-x)-2\log n),
\]
其中 \(\psi=\Gamma'/\Gamma\)。在 \([0,1]\) 上 \(T\) 平均为零，关于中点对称。对每个 \(k\ge1\)，其与 \(\cos(2\pi kx)\) 乘积的积分为
\[
 -2\sum_n w_n\int_0^\infty\frac{u e^{-nu}}{u^2+(2\pi k)^2}du=-2J_k.
\]
第一步对 \(\psi\) 用级数 \(-\gamma+\sum_{j\ge0}(1/(j+1)-1/(j+n+x))\)，将分母写成指数积分；第二步换元即可。于是
\[
 T(x)=-4\sum_{k\ge1}J_k\cos(2\pi kx).
\]
由 \(K_w(t)=O_w(t^{d+2})\) 得 \(J_k=O_w(k^{-d-2})\)，可逐项求导到 \(d\) 阶。取零点值和各偶次导数，
\[
 E=2\sum_{k\ge1}J_k,\qquad
 A_{2r+1}-b\zeta(2r+1)=
 \frac{2(-1)^{r+1}(2\pi)^{2r}}{(2r)!}\sum_{k\ge1} k^{2r} J_k,
 \quad 1\le r\le d/2 .
\]

## 控制第二个频率起的尾和

由[整函数截断](gamma_inverse_hermite_height_zh.md)第一节，存在只依赖 \(C\) 的小常数 \(\delta>0\)，取 \(u=\delta d/\log d\)，对 \(0\le t\le u\) 有
\[
 |K_w(t)|\le 2^{-d}(t/u)^{d+2}.
\]
在该段用 \(\sum_{k\ge2}k^2 e^{-2\pi kt}\ll t^{-3}\)，其余段用
\(\sum_{k\ge2}k^2e^{-2\pi kt}\ll e^{-2\pi u}/(e^{2\pi t}-1)\)。
因此 \(\sum_{k\ge2} k^2 |J_k|\ll_C e^{-2\pi u}\)。两条恒等式相减即得所述结论。对任意固定 \(r\ge1\)，同一证明给出
\[
 A_{2r+1}-b\zeta(2r+1)
 =\frac{(-1)^{r+1}(2\pi)^{2r}}{(2r)!} E
 +O_{C,r}(e^{-c_C d/\log d}).
\]

## 同时消去前半数频率

记 \(m=d/2,\ P_m(X)=\prod_{j=1}^m(1-X/j^2)=\sum_{r=0}^m(-1)^r c_{m,r}X^r\)。那么
\[
 E-\sum_{r=1}^m c_{m,r}\frac{(2r)!}{(2\pi)^{2r}}(A_{2r+1}-b\zeta(2r+1))
 =2\sum_{k>m}P_m(k^2)J_k=O_C((C'\log d/d)^d).
\]
右端取绝对值后用 \(|P_m(k^2)|\le k^d/(m!)^2\)。在 \(0<t\le u\) 用上文的点态核界，并将每项积分上界延至无穷，所得和至多
\[
 \frac{2^{1-d}(d+1)!}{(m!)^2(2\pi u)^{d+2}}\sum_{k>m}k^{-2}.
\]
在 \(t\ge u\) 上，利用 \(k^d/(m!)^2\le(ek/m)^d\le e^{2k}\)，频率权重求和至多为 \(O(e^{-\pi m u})/(e^{2\pi t}-1)\)，故也足够小。

若 \(b=0\) 且 \(A_{2r+1}=0\) 对 \(1\le r\le m-1\) 成立，可改用 \(P_{m-1}\)，上界只变动一个常数的 \(d\) 次幂。于是 \(|A_1|\le(C''\log d/d)^d\)。当 \(A_1\ne0\) 为有理数，立即得到 \(\log\operatorname{den} A_1\ge d\log d-d\log\log d-O_C(d)\)。这一版本对权重的具体分解没有限制。

[数值核对](check_gamma_inverse_fourier.py)在平移网格 \(d=4,6,8\) 上将三个调和线性式分别与积分计算比较，九个相对误差均小于 \(10^{-23}\)。三阶线性式与 \(2\pi^2E\) 之比偏离 1 的绝对值依次约为 \(0.0640,0.0132,0.00308\)。这些数值检验没有涉及无穷性。



