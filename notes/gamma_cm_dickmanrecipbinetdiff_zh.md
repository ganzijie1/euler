# 缩放求导和消去 ζ(2) 后的发散率

对[Binet 公式](gamma_cm_dickmanrecipbinet_zh.md)取 \(x=z^{-1/2}\)，用 \(h(x)=\psi(x+1)+\gamma-1/(2x)\)。由 \(h(x)-\log x+G(z)=\gamma\) 得
\[
 D(z)=2G'(z),\quad D(i^{-2})=i^3(\zeta(2)-H_i^{(2)})+i/2-i^2,\quad
 \gamma=\tfrac12+\tfrac12\int_0^1D(z)dz .
\]
设 \(F(z)=z^{-3/2}\)，\(x_i=i^{-2}\)。对函数 U 写 \(u_j=(-1)^{j-1}U[x_1,\ldots,x_j]\) 为带符号差商，分别用 d 和 f 表示 D 和 F 的系数。令 \(I_n\) 表示前 n 点插值。取
\[
 U_n=\tfrac12+\tfrac12\int_0^1 I_n(D-(d_n/f_n)F)(z)dz .
\]
因为 \(D(x_i)-\zeta(2)F(x_i)\) 有理，\(d_n/f_n-\zeta(2)\) 也有理。被积多项式次数至多 \(n-2\)，系数有理。
对[实误差指数](gamma_cm_dickmanrecipbinetrate_zh.md)中的 \(b=\pi+\arctan b\)，有
\[
 U_n-\gamma\sim
 \frac{(-1)^{n-1}}{4n^2}\frac{b^2}{1+b^2}d_{n-1},\qquad
 \lim_{n\to\infty}\frac1n\log\frac{|U_n-\gamma|}{(n!)^2}
 =-\log(1+b^2).
\]

## 差商的两种尺度

写 \(w(t)=1/(e^{2\pi\sqrt t}-1)\)。将 \(D=2\int w(t)(1+tz)^{-2}dt\) 分部积分得
\[
 d_j=\int_0^\infty\frac{t^{j-1}(-2tw'(t))}{\prod_{i\le j}(1+t/i^2)}dt>0 .
\]
于是 \(\log(d_j/(j!)^2)/j\to-\log(1+b^2)\)，且
\[
 d_{j+1}/((j+1)^2d_j)\to1/(1+b^2).
\]
事实上换元 \(t=j^2x^2\)，与上引实误差指数证明相比密度比为
\(2\pi jx\coth(\pi jx)\)，只增加多项式因子。归一化后的概率测度集中于 \(x=1/b\)，后一极限就是对 \(t/(t+(j+1)^2)\) 取平均。

设 e 为 \(z^{-1/2}\) 的同类差商。因 \(zF=z^{-1/2}\)，
\[
 f_j/(j!)^2=f_{j-1}/((j-1)!)^2+e_j/((j-1)!)^2,\quad f_0=0 .
\]
由 \(z^{-1/2}=\pi^{-1}\int_0^\infty s^{-1/2}/(z+s)\,ds\)，
\(e_j/(j!)^2=\pi^{-1}\int_0^\infty s^{-1/2}\prod_{i\le j}(1+i^2s)^{-1}ds\asymp j^{-3/2}\)。
上界用乘积至少 \(1+s\sum i^2\)，下界取 \(s\le j^{-3}\)。故 \(f_j/(j!)^2\asymp j^{3/2}\)，相邻比趋于 1。由积分表达式还得 \(d_j/f_j\) 严格递减。

## 积分集中于右端

置 \(C_j=\int_0^1\prod_{i<j}(z-x_i)dz\)。在 \([0,1/2]\) 上除首因子外各项绝对值至多 \(1/2\)。另一半写成
\((z-1)z^{j-2}\prod_{2\le i<j}(1-x_i/z)\)，末项在 \(z\to1,j\to\infty\) 时趋于 \(1/2\)，由望远镜乘积可见。因此 \(C_j\sim-1/(2j^2)\)。
Newton 展开中
\[
 2U_n-1=\sum_{j<n}(-1)^{j-1}C_jd_j(1-d_nf_j/(f_nd_j)).
\]
括号在 0 与 1 之间，在末项趋于 \(b^2/(1+b^2)\)。因相邻项尺度 \(|C_{j-1}|d_{j-1}/(|C_j|d_j)=O(j^{-2})\)，前面所有项绝对值之和都是末项的 \(O(n^{-2})\)。这给出所述等价式。

