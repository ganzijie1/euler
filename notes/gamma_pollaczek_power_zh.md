# 奇素数幂截断时的精确分母指数

设 \(p\) 为奇素数，\(n=p^a,\ a\ge1,\ p\nmid m\)。对[正余项逼近分数](gamma_pollaczek_prime_zh.md)有
\[
 p^a(n!)^2 A_{n,m}\equiv -2\pmod p,\qquad
 v_p(\operatorname{den}R_{n,m})=
 \frac{2(n-1)}{p-1}+a+2v_p(r_n(2m)).
\]
尤其是 \(n=3^a\) 时，分母至少含 \(3^{n-1+a}\)。

## 证明

置 \(k=p^{a-1},H=(p-1)/2,L=kH\)。利用
\[
 n!r_n(2X)=\sum_{j=1}^n 2^j\binom{n-1}{j-1}\frac{n!}{j!}(2X)^{\underline j}
\]
中的下降阶乘。因 \(p\mid n\)，只有 \(j=n\) 能留下，故
\(n!r_n(2X)\equiv 4^n(X^p-X)^k\)。
把定义 \(A_{n,m}\) 的被积多项式乘 \((n!)^2\) 记作 \(f\)。多项式除式首一，所以其系数在 \(p\) 处整。取 \(Y=X^2,c=m^2\)，有
\[
 Y f(-Y)\equiv 4Y^k\frac{(Y^L-1)^2}{Y-c}\pmod p.
\]
这里用了 \(4^{2n}/4\equiv4\) 和 Frobenius 同余。

记 \(b_s=[Y^s]Y f(-Y)\)。由矩公式，
\[
 p^a(n!)^2 A_{n,m}=\sum_{s=1}^{n-1} b_s p^a B_{2s}/(2s).
\]
因 \(s<p^a\)，仅当 \(k\mid s\) 且 \(H\mid s\) 时可能非零模 \(p\)，用到 von Staudt–Clausen 定理。因 \(2L\le n-1<3L\)，仅剩 \(s=L,2L\)。这两项的矩因子分别为 \(1,1/2\bmod p\)。用 \(c^L=1\) 展开 \((Y^L-1)/(Y-c)\)，由 \(1\le k\le L\) 得
\(b_L=-4c^{k-1}, b_{2L}=4c^{k-1}\bmod p\)。又 \(c^{k-1}=1\bmod p\)，故总和为 \(-2\bmod p\)。最后用 \(v_p(n!)=(n-1)/(p-1)\) 及 \(q_n(-m^2)=r_n(2m)/(2m)\) 即得。

[精确有理数核验](verify_gamma_pollaczek_power.py)覆盖 \(p<44,\ p^a\le400\) 的 150 组输入。单个素数给出的线性分母对数下界，尚不足以排除全部可用近似。
