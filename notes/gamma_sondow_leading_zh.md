# 首项为一的有限证书与无穷推广的限制

在[固定阶数平移](gamma_cm_mixedplateau_zh.md)中，设整数权重满足 \(b_0=1,\ b_1=\cdots=b_{n-1}=0\)，对数全部消去，且 \(R\) 为整数。这里权重和 \(B=\sum b_s\) 可变。令
\[
 E_n=\sum_{s\ge n}\frac{|b_s|}{n^2\binom{s+n}n^2},
 \qquad L_n=\frac1{2(n+1)^2H_{n+1}}.
\]
若 \(E_n<L_n/2\)，则
\[
 \frac{L_n}2<B\binom{2n}n\gamma-R<\frac2{n^2}.
\]
事实上 \((1-xy)(-\log(xy))\ge(1-x)(1-y)\)，分开作两次 Beta 积分即得上界及尾和估计。对首项，在概率密度 \((n+1)^2(1-x)^n(1-y)^n\) 下，\(-\log(xy)\) 期望为 \(2H_{n+1}\)。由 Jensen 不等式得 \(I_{n,0}\ge L_n\)。

[验证程序](verify_gamma_sondow_leading.py)对 \(6\le n\le20\) 取 \(s+n\le7n\)，用[整数格约化](verify_gamma_sondow_shortshift.py)寻找权重，并独立作精确有理运算核对分母和尾和。15 组都通过，最大 \(E_n/L_n<0.071\)。例如 \(n=6\) 得
\[
 0<2541000\gamma-1466705<1/18 .
\]
计算中没有用到 \(\gamma\) 的数值。

## 固定倍数的末下标必然失效

若这样的证书存在无穷多组，则 \(\gamma\) 无理。但是 \(M=\max_{b_s\ne0}(s+n)=O(n)\) 时，[角点整除](gamma_sondow_massbarrier_zh.md)要求非零质量的对数至少 \(n\log n-O(n)\)，而 \(E_n<L_n/2\) 给出 \(\sum|b_s|\le\exp(O(n))\)，矛盾。

更一般地，当 \(2n\le M\le n^2\) 时，同一估计给出
\[
 n\log(n^2/M)-O(n)\le\log|B\binom{2n}n|
 \le 2n\log(M/n)+O(n).
\]
故无穷推广至少要求 \(M\gg n^{4/3}\)。该必要下界允许二次范围，尚无一般存在性证明。
