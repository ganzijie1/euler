# 一列在实数处趋于欧拉常数、在所有有限处趋于零的贝塞尔系数比

记 \(H_0=0,\ H_k=\sum_{i=1}^k 1/i\)，令
\[
 f_j(X)=X^{\underline{2j}}/j!,\quad
 Q(n)=\sum_{2j\le n}f_j(n)^2,\qquad
 A(n)=\frac{\sum_{2j\le n}f_j(n)^2(2H_{n-2j}-H_j)}{Q(n)}.
\]
设 \(P=\operatorname{rad}(N)\)，取
\[
 B(N)=\frac1{\varphi(N)}\sum_{d\mid P}\mu(d)\frac Nd A(N/d).
\]
当 \(N=(k!)^k\) 时有 \(B(N)\to\gamma\)，而每个固定素数 \(p\) 都有 \(B(N)\to0\) 于 \(\mathbb Q_p\)。

## 对全体素数有效的整性

每个 \(j\ge1\) 有
\[
 \frac{f_j(n)}n=\binom{n-1}{2j-1}\frac{(2j-1)!}{j!}\in\mathbb Z .
\]
还有 \(f_j'(n)\in\mathbb Z\)。确实，在 \(2j\) 个连续整数中去掉任一项，对每个 \(p^a\le j\) 还剩至少 \(\lfloor2j/p^a\rfloor-1\ge\lfloor j/p^a\rfloor\) 个倍数，因而乘积可被 \(j!\) 整除。又 \(j!\mid f_j(n)\)，故 \(H_j f_j(n)\) 为整数。由求导公式，
\[
 Q(n)\equiv1\bmod n^2,\qquad
 A(n)=2H_n+\frac{nZ_n}{Q(n)},\qquad
 Z_n=-\sum_{1\le j\le n/2}\frac{f_j(n)}n(2f_j'(n)+H_j f_j(n))\in\mathbb Z.
\]

## 对因子成对求和

固定 \(p^h\Vert N,\ h\ge2\)。按 \(d\mid P/p\) 将两项配对，记 \(u=N/(pd)\)。则
\[
 puA(pu)-uA(u)
 =2pu\sum_{\substack{1\le j\le pu\\p\nmid j}}\frac1j
 +(pu)^2\frac{Z_{pu}}{Q(pu)}-u^2\frac{Z_u}{Q(u)}.
\]
前项求和中的 \(pu\) 是 \(p^h\) 的倍数，单位逆元在模 \(p^h\) 下置换所有单位。单位之和按相反数配对为零，对 \(p=2,\ h\ge2\) 也成立。因此
\[
 v_p(B(N))\ge2(h-1)-v_p(\varphi(N))
 =h-1-\sum_{q\mid P,\ q\ne p,\ q\ {\rm prime}} v_p(q-1).
\]
取 \(N=(k!)^k\) 时，\(h=k v_p(k!)\)，而和至多 \(v_p(k!)\)。这给出每个固定 \(p\) 处趋于无穷的赋值下界。

## 实数端

令 \(x>0\) 满足 \(x+2x^2=n\)。独立取均值为 \(x,x,x^2,x^2\) 的四个 Poisson 变量，条件为前两者相等于 \(i\)、后两者相等于 \(j\)，且 \(i+2j=n\)。条件权重正比于 \(f_j(n)^2\)。在 \(j\) 最接近 \(x^2\) 的一项，Stirling 公式给出条件事件概率至少为 \(c x^{-3}\)。由 Poisson 尾界，条件下除 \(O(x^3 e^{-c'x^{1/3}})\) 概率外，\(i=x+O(x^{2/3}),\ j=x^2+O(x^{4/3})\)。从而 \(A(n)=\gamma+O(n^{-1/6})\)。因此
\[
 |B(N)-\gamma|\ll (N/P)^{-1/6}\prod_{p\mid P}\frac{p+1}{p-1}.
\]
因 \(P\le k!\)，乘积至多 \(3^k\)，故得实极限。

同一列具有不同地方的极限并不蕴含无理性。还需把极限间的关系与有理数的分母或系数递推联系起来。
