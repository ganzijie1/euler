# 最高次项带来的分母

设
\[
 P=P_*+c x^a(1-x)^{N-a},\qquad
 1\le a\le N/2,\quad \deg P_*\le N/2,\quad c\in\mathbb Z\setminus\{0\}
\]
且 P 为整系数。对任一 \(b\ge2\)，令 \(M=b^2N\)。当 \(M/2<p\le M\) 为素数且 \(p\nmid c\) 时，\(v_p(Z_b(P))=-1\)。特别地
\[
 \log\operatorname{den}(Z_b(P))\ge
 \vartheta(M)-\vartheta(M/2)-\log |c|,
\]
其中 \(\vartheta\) 是素数对数的累积和。

只有 \(-T(F_{b^2}P)\) 可能出现分母 p，且 p 的倍数仅有 p 一项。令 \(j=\lceil p/b^2\rceil>N/2\)，则
\[
 p Z_b(P)\equiv-c(-1)^{j-a}\binom{N-a-1}{j-a-1}\pmod p.
\]
这是交错二项式的尾和，因 \(p>N\) 所以二项式系数为单位。更一般地，若 \(a>N/2\)，结论仍对 \(b^2 a<p\le M\) 成立。

由 Markov 界，\(\max_{[0,1]}|P|\ll N^2\|P\|\)。将 \(P((1+x)/2)\) 作 Chebyshev 展开并比较最高项，得 \(|c|\ll 4^N N^2\|P\|\)。因而在 \(b\to\infty,\ \log(1+\|P\|)=o(b^2 N)\) 时，第一种情形强制出现总对数至少 \((1/2-o(1))b^2 N\) 的分母。这个结论不需要对 c 的取整方式作任何约定。

## 对插值构造的应用

在[指数逼近构造](gamma_cm_harmoniccheb_zh.md)中，只将 \(t_0=L\) 这一列的次数从 D 增至 \(2D\)，相应按 \(2D\) 重算 \(k_0\)。集中估计仍成立。若取整后该列系数为零，把它改为一，误差仍由同一指数界吸收。此时 \(N=4D\)，最高部分为 \(-c x^{2k_0}(1-x^2)^{2D-k_0}\)，其余项次数至多 \(2D\)。虽然指数的步长变成二，尾和计算只需改用 \(j=\lceil p/(2b^2)\rceil\)，仍为单位乘以 c。因此这一变体的 \(\log\operatorname{den}(Z_b)\) 在 \(b\ge X\) 时为 \(\Theta(b^2N)\)，上界由最小公倍数给出。

这里假设最高部分只有一个二项式展开。具有多个同次项的原构造可能有模 p 抵消，不能直接套用。
