# 非整数有理极限的最佳精度与分母的素数幂

取 \(t=a/d\) 既约，\(d>1\)。在[配对有理修正](gamma_fredholm_centered_oddlog_zh.md)中，置 \(B=D_n=\operatorname{lcm}(1,\ldots,2n)\)，并记
\[
 \rho_n(t)=\min_{\sum|c_j|\le B n}
 \left|\sum_{j=1}^n c_j\log\frac{B+j}{B-j}-t\right|,
 \qquad c_j\in\mathbb Z.
\]
令 \(m=\max\{k\le n:dD_k\mid B\}\)，仅考虑充分大的 \(n\)。则
\[
 -\log\rho_n(t)=4mn+o(n^2),\qquad
 \liminf_{n\to\infty}\frac{-\log\rho_n(t)}{4n^2}
 =\frac1{\max_{p\mid d}p^{v_p(d)}}.
\]

## 最大精确阶

取 \(c_j=tB w_{m,j}\) 对 \(j\le m\) 成立，其余补零。此向量整数，绝对值和为 \(|t|BH_m/2<Bn\)。对所有次数至多 \(2m\) 的多项式有
\[
 \sum c_j(f(j)-f(-j))=tBf'(0).
\]
反过来，代入 \(f(X)=\binom Xk\) 得 \(tB/k\) 为整数，所以若此式对次数至多 \(2r\) 成立，必有 \(dD_r\mid B\)。

## 首个误差

若一次项 \(2\sum j c_j/B\ne t\)，其差至少为 \(1/(dB)\)，余项只有 \(O(n^4/B^2)\)。否则必有一个首个非零奇次矩，次数 \(3\le k\le2m+1\)，否则多项式恒等式可以再延长两阶。

对 \(g(X)=\binom{X+(k-1)/2}{k}\)，有
\[
 \frac{\sum c_j j^k}{k!}
 =\sum c_j g(j)-tB g'(0)/2 .
\]
此处首个非零奇次矩只指三次及以上，故须保留 \(g'(0)\) 项。由 Vandermonde 展开 \(D_{m+1}g'(0)\) 为整数，而 \(D_{m+1}\mid D_n\)。因此右侧非零时绝对值至少为 \(1/(2d)\)。与[奇次矩估计](gamma_fredholm_centered_minimum_zh.md)相同，尾项和首项的比值绝对值至多为 \(O_d(n^3 e^n/B)=o(1)\)。得到
\[
 \rho_n(t)\ge (1-o(1))\frac{(2m)!}{d B^{2m+1}} .
\]
另一方面用上述 \(m\) 阶整数向量，误差为 \((|t|+o(1))(m!)^2/((2m+1)B^{2m})\)。两界的负对数相差 \(O_t(n)\)，给出首式。

## 分母决定下极限

记 \(P=\max_{p\mid d}p^{v_p(d)}\)。精确条件为
\[
 2m<\min_{p\mid d}p^{\lfloor\log_p(2n)\rfloor-v_p(d)+1}.
\]
故 \(m/n\ge 1/P-O(1/n)\)。对实现 \(P\) 的素数取 \(2n\) 为严格小于 \(p^r\) 的最大偶数，即达到该下极限。由于 \(\log B=2n+o(n)\)，结论成立。

这是针对有理对数逼近目标的结论。若目标为 \(b-\gamma\)，还不能在未处理 \(\gamma\) 算术性质的情况下给它指定分母。

## 首项中的具体剩余类

令 \(C_m=\binom{2m}m\)，则还可求得
\[
 \rho_n(t)=(1+o(1))\frac{2(2m)!}{B^{2m+1}}
 \left\|\frac{tB}{2(2m+1) C_m}\right\|_{\mathbb R/\mathbb Z}.
\]
事实上对上面用过的 \(g\) 取 \(k=2m+1\)，有 \(g'(0)=(-1)^m/((2m+1)C_m)\)。前 \(m\) 个奇次矩已匹配时，下一矩除以 \(k!\) 只能在整数平移下移动。起始向量取 \(tB w_m\)，因 \(g(j)=0\) 对 \(1\le j\le m\) 成立，初始值恰为 \(-tB g'(0)/2\)。

用[最后一维的向量](gamma_fredholm_centered_minimum_zh.md) \(v\)（其中把阶数换成 \(m+1\)）作修正，它对该商的增量恰为 1。取最近整数倍时，代价增加至多
\[
 \left(\frac{|t|B}{2(2m+1)C_m}+1\right)\frac{\binom{2m+2}{m+1}}2
 =O_t(B/m+4^m)=o(B).
\]
故向量仍在允许范围内。更早的矩若没有匹配，前节的下界远大于这一误差。

这个剩余类的阶恰为
\[
 \frac{D_{m+1}}{\gcd(D_{m+1},tB)} .
\]
因为乘任意正整数 \(l\) 后能把该矩也消去，等价于存在整数向量精确匹配 \(ltB f'(0)\) 至 \(2m+2\) 次。前向用上述 \(v\) 校正，反向由 \(g\) 的整值性。最大精确阶的证明给出必要充分条件 \(D_{m+1}\mid ltB\)。这还覆盖了相邻两项分别引入两个不同素数幂的情况。
