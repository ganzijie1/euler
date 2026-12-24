# 正中心阶乘逼近的分母障碍

令 \(n=2^b,\ b\ge2,\ D=(2n)!/2\)，取
\[
 P(t)=\prod_{j=0}^{n-1}(t+j^2),\qquad T(t)=\frac{P(t)-D}{t+n^2}.
\]
因 \(P(-n^2)=D\)，有 \(T\in\mathbb Z[t]\)。取[双尺度正密度](gamma_bernoulli_bracket_zh.md) \(\rho=bw(t/4)-(b-1)w(t)\)，定义有理数
\[
 a_n=(1-b)f_n+b f_{n/2}-D^{-1}\int_0^\infty T(t)\rho(t)\,dt,\quad
 f_n=H_n-1/(2n).
\]
于是
\[
 0<\gamma-a_n=D^{-1}\int_0^\infty\frac{P(t)\rho(t)}{t+n^2}\,dt
 =4^{-n} e^{O(\log n)} .
\]
下界可把积分限制在 \(1\le t\le2\)。上界令 \(x=\sqrt t\)，由 Euler 乘积知
\[
 P(x^2)=x^2((n-1)!)^2\frac{\sinh\pi x}{\pi x}
 \prod_{j\ge n}(1+x^2/j^2)^{-1}.
\]
因 \(\rho(x^2)\le b/(e^{\pi x}-1)\)，双曲正弦乘密度有界于 \(b\)。保留尾积前两项即可使其余积分至多多项式增长，配合 Stirling 公式即得。

## 大素数各贡献两次

设 \(n+1<q<2n\) 为素数，\(m=(q-1)/2\)。由
\[
 \int t^{i-1}\rho(t)\,dt=(-1)^{i-1}\frac{B_{2i}}{2i}\big(1+b(4^i-1)\big)
\]
及 von Staudt–Clausen 定理，\(1\le i\le n\) 中只有 \(i=m\) 贡献一次 \(q\) 分母，因 \(4^m\equiv1\bmod q\)。模 \(q\) 有
\[
 T(t)=t(t^m-(-1)^m)\frac{U(t)}{t+n^2},\qquad U(t)=\prod_{j=m+1}^{n-1}(t+j^2).
\]
这是因为 \(1^2,\ldots,m^2\) 恰是非零平方。因 \(\deg U=n-m-1\le m-2\)，在原点展开有
\[
 [t^{m-2}]U(t)/(t+n^2)=(-1)^{m-2} n^{-2(m-1)} U(-n^2)\ne0.
\]
两个可能的根代表 \(n,q-n\) 均不在乘积区间内，故 \([t^{m-1}]T\ne0\)。又 \(v_q(D)=1\)，两个调和项在 \(q\) 处整，故 \(v_q(a_n)=-2\)。

## 二进部分

对 \(i=n\)，矩的二进赋值为 \(-b-2+v_2(b-1)\)，对应 \(T\) 的首项。若 \(2i>v_2(b-1)\)，乘数 \(1-b+b4^i\) 的二进赋值仍为 \(v_2(b-1)\)，故 \(i<n\) 时矩赋值严格更大。剩余 \(2i\le v_2(b-1)\) 的项赋值至少 \(-2-\log_2 b\)，充分大 \(b\) 时也严格更大。由 \(v_2(D)=2n-2\) 得
\[
 v_2(a_n)=-2n-b+v_2(b-1).
\]
结合两段得到 \(\operatorname{den}(a_n)(\gamma-a_n)\ge e^{(2+o(1))n}\)。仅用大素数一段也已足以排除直接清分母的办法。[精确检验](verify_gamma_bernoulli_central.py)覆盖 \(b=2,\ldots,9\)，同时用区间算术验证正号。
