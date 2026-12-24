# 二阶项与跨素数比较

记 \(B(z)=-z\zeta(1-z)\)，\(A=(\log B)''(0)\)，\(Z_{\infty,p}(z)=(1-p^{z-1})B(z)/(1-1/p)\)。定义
\[
 X_p=-Z_{\infty,p}'(0),\qquad Y_p=(\log Z_{\infty,p})''(0).
\]
于是
\[
 X_p=\gamma+\frac{\log p}{p-1},\qquad
 Y_p=A-\frac{p\log^2p}{(p-1)^2}.
\]
这两个量可由可去奇点表达式取值，例如第二个是 \((Z_{\infty,p}(2z)/Z_{\infty,p}(z)^2-1)/z^2\) 在零的值。对任意有理数 \(b\)，
\[
 I_p(b)=Y_p+p(X_p-b)^2
 =A+p(\gamma-b)^2+2(\gamma-b)\frac{p\log p}{p-1}.
\]
因此 \(b=\gamma\) 时 \(I_p(b)\) 对所有素数相同。反过来若 \(I_p(b)\) 在无穷多个素数上有界，则 \(b=\gamma\)，因为右侧除以 \(p\) 的极限为 \((\gamma-b)^2\)。

## 单点局部值

取[单位平均](gamma_zeta_units_zh.md) \(Z_p\)，得 \(X_p^{\rm loc}=\gamma_p\in p\mathbb Z_p\)。还有 \(Y_p^{\rm loc}\in p^2\mathbb Z_p\)。后者来自对单位类 \(r+pa\) 展开 \(\log_p^2(r+pa)\) 再取平均。常数项为 \(\log_p^2 r\)。一次项有因子 \(2p\log_p r\)。次数 \(m\ge2\) 的项经平均后赋值至少
\[
 m-2\lfloor\log_p m\rfloor-\lfloor\log_p(m+1)\rfloor.
\]
当 \(m\ge5\) 该式至少为 2，\(2\le m\le4\) 直接代入亦成立。减去一次矩平方仍有同样整性，故
\[
 I_p^{\rm loc}(b)\equiv p b^2\pmod{p^2}\quad(p\nmid\operatorname{den}(b)).
\]

不同素数的 \(I_p^{\rm loc}\) 位于不同的局部域。实端 \(I_p(b)\) 都等于固定的 \(A\) 时，仍没有理由把其局部值视作一个固定代数数的各嵌入。特别是未知 \(A\) 的算术性质，这个缺口与一次项的传递缺口有所不同。

## 所有高阶的统一计算

对 \(r\ge2\) 定义有理函数
\[
 S_r(P)=(P\,d/dP)^{r-1}\frac P{1-P}.
\]
在局部端 \(S_r(p)=\sum_{m\ge1}m^{r-1}p^m\equiv p\bmod p^2\)。把两端的 \(Z\) 分别代入如下操作，令 \(X=-Z'(0)\) 及 \(a=(p-1)(X-b)\)，
\[
 H(z)=Z(z)\frac{1-1/p}{1-e^{az}/p},\qquad
 (\log H)^{(r)}(0)=(\log Z)^{(r)}(0)+(-a)^r S_r(p).
\]
等式由 \(1-e^{az}/p=-e^{az}(1-pe^{-az})/p\) 得到。一次项恒为 \(-b\)。在复端若 \(b=\gamma\)，则 \(a=\log p\)，故 \(H=B\) 是同一个整函数。

局部端每个 \(r\ge2\) 都有 \((\log Z_p)^{(r)}(0)\in p^2\mathbb Z_p\)。二阶见上。对 \(r\ge3\)，\(\log_p^r(r_0+px)\) 在每个单位类上是 \(p^r\) 乘以整系数收敛级数。每个幂 \(x^j\) 在 \(0,\ldots,p^k-1\) 上的平均赋值至少为 \(-1\)，因为按模 \(p^{k-1}\) 分组，幂和模 \(p^{k-1}\) 等于前一级幂和乘 \(p\)，归纳即可。故第 \(r\) 个矩在 \(p^{r-1}\mathbb Z_p\)。对数导数是矩的整数系数多项式，去掉第 \(r\) 个矩后只含至少两个矩的积，得证。于是若 \(p\) 不整除非零有理数 \(b\) 的分子分母，则
\[
 (\log H_p)^{(r)}(0)\equiv p(-b)^r\pmod{p^2}\qquad(r\ge2).
\]
这只是局部约束。把复函数 \(B\) 的各阶对数导数直接视作代数数仍无依据。
