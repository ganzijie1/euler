# 用余切和与分圆单位的对数逼近欧拉常数

令 \(\zeta_N=e^{2\pi i/N}\)，记
\[
 Y_N=\frac{\pi}{N}c(1/N)+\log|1-\zeta_N|,\qquad
 c(1/N)=-\sum_{a=1}^{N-1}\frac aN\cot\frac{\pi a}N.
\]
这是代数数对数的代数线性组合，使用 \(\pi=-i\log(-1)\)。当 \(N\) 不是素数幂时，\(1-\zeta_N\) 为分圆单位。对每个固定整数 \(s\ge1\)，
\[
 Y_N=\gamma+\frac1N+
 \sum_{j=1}^s\frac{(B_{2j}-1)\zeta(2j)}{jN^{2j}}
 +O_s(N^{-2s-2}).
\]

## 证明

把下标换成 \(N-a\)，则
\[
 \frac{\pi}{N}c(1/N)=H_{N-1}+\frac1N\sum_{a=1}^{N-1}f(a/N),
 \quad f(x)=\pi(1-x)\cot(\pi x)-1/x .
\]
两端可去，\(f(0)=-1,\ f(1)=-2\)。分部积分并用正弦对数的积分给出 \(\int_0^1 f=-\log(2\pi)\)。由余切的展开，
\[
 \frac{f^{(2j-1)}(1)-f^{(2j-1)}(0)}{(2j-1)!}=1+2\zeta(2j).
\]
使用 Euler–Maclaurin 公式，结合调和数的展开，得到
\[
 \frac{\pi}{N}c(1/N)
 =\log N+\gamma-\log(2\pi)+\frac1N+
 \sum_{j=1}^s\frac{B_{2j}\zeta(2j)}{jN^{2j}}+O_s(N^{-2s-2}).
\]
最后加入 \(\log(2\sin(\pi/N))=\log(2\pi/N)-\sum_{j\ge1}\zeta(2j)/(jN^{2j})\)。特别地 \(Y_N-\gamma=1/N-5\pi^2/(36N^2)+O(N^{-4})\)。

## 局部值

若 \(p\) 为奇素数且 \(p\nmid N\)，把 \(\log(-1)\) 送到零，分圆对数送到 Iwasawa 对数，则
\[
 Y_{N,p}=\log_p(1-\zeta_N)\in p\mathcal O_{\mathbb Q_p(\zeta_N)}.
\]
因为该局部域非分歧，且 \(1-\zeta_N\) 是单位。这个模 \(p\) 消失对每个这样的 \(N\) 都成立。若 \(\gamma=r\) 为有理数，在实端 \(Y_N-r\to0\)，但对几乎所有固定 \(p\) 及 \(p\nmid N\)，有 \(|Y_{N,p}-r|_p=1\)。从实极限推出局部极限所需的连续性仍未得到。

## 固定素数处没有收敛子列

更精确地，若 \(p\nmid N,\ \operatorname{ord}_N(p)>p-3\)，则每个嵌入都满足 \(v_p(Y_{N,p})=1\)。令 \(u\) 为 \(\zeta_N\) 的约化，记 \(\sigma\) 为算术 Frobenius。设
\[
 H(X)=\sum_{j=1}^{p-1}X^j/j\in\mathbb F_p[X],\qquad R(X)=H(X)/(1-X^p).
\]
则
\[
 \overline{\sigma(Y_{N,p})/p}=R(u).
\]
事实上令 \(w=1-\zeta_N\)，有 \(w^p/\sigma(w)\equiv1-pH(\zeta_N)/(1-\zeta_N^p)\pmod {p^2}\)，这里 \(H\) 的系数任取整数提升。两端取对数并使用 \(pY_{N,p}\in p^2\mathcal O\) 即得公式。

因为 \(H(0)=H(1)=0\)，其余根的剩余域次数至多 \(p-3\)，而 \(u\) 的次数为 \(\operatorname{ord}_N(p)\)。故在所列条件下 \(H(u)\ne0\)。对每个固定的剩余值 \(v\)，方程 \(H(u)=v(1-u^p)\) 至多有 \(p\) 个解。不同 \(N\) 的约化根有不同的阶，故 \(N\to\infty,\ p\nmid N\) 时局部数列不可能有收敛子列。
