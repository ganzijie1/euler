# 按素因子选择 Euler–Maclaurin 截断位置

令 \(M=2^s u\)，其中 \(u\) 为奇数。沿用[单个调和数检验](gamma_harmonic_quarter_zh.md)的 \(a,\ell,z_M,L_M\)。只改变 Bernoulli 和的截止下标，定义
\[
 g_h=H_M-\frac1{2M}+\sum_{\substack{2\le j\le h\\2\mid j}}\frac{B_j}{j M^j}
 -\ell a-L_M(z_M).
\]
下面给出一个偶数 \(h=6M-o(M)\) 的选择，使所有整数 \(M\to\infty\) 都满足
\[
 \log\operatorname{den}g_h=6M(\log M+\log u)+o(M\log M).
\]

## 选择规则

置 \(T=\log M,\ Y=T/\sqrt{\log T}\)，以下均取充分大 \(M\)。对 \(p^e\parallel M\) 分两组。第一组 \(p>Y\)，第二组 \(p\le Y,\ p^e>T^5\)。未选素数的总贡献满足
\[
 \sum_{\rm 未选} e\log p\le 5\pi(Y)\log T=o(T).
\]
若第二组为空，取 \(h=6M\prod_{\rm 第一组}(1-1/p)\)。这是偶整数，且第一组的倒数和至多 \(T/(Y\log Y)=o(1)\)。若第二组非空，取
\[
 B=\prod_{\rm 第一组}(p-1)\prod_{\rm 第二组}p^{\lceil e/2\rceil}(p-1),
 \qquad h=B\lfloor6M/B\rfloor .
\]
这里 \(B\) 是偶数，且对任一第二组素数有 \(B/M\le p^{3/2-e/2}<1/T\)。故两种情形都满足 \(h=6M-o(M)\)。

## 末项赋值

对两组中的素数，\(p-1\mid h\)，故末项赋值为 \(-eh-1-v_p(h)\)。对于 \(p-1\nmid j\) 的偶数 \(j\)，有 \(v_p(B_j/j)\ge0\)。可由幂和直接证明。选整数 \(c\) 使 \(c^j-1\) 为单位，乘 \(c\) 置换模 \(p^r\) 的剩余类。将各次幂按二项式展开，得到
\[
 (c^j-1)\sum_{i=0}^{p^r-1} i^j\equiv0\pmod{p^{r+v_p(j)}} .
\]
这里 \(r>v_p(j)\)，且 \(c\) 与 \(p\) 互素。除以 \(p^r\) 取极限，Faulhaber 公式给出结论。

因此只需比较 \(p-1\mid j<h\) 的项。对第一组，\(h-j\ge p-1>\log_p(6M)\)，所以 \(v_p(j)<e(h-j)\)。对第二组，记 \(b=\lceil e/2\rceil\)。若 \(h-j<p^b\)，则 \(v_p(j)=v_p(h-j)<e(h-j)\)。否则 \(h-j\ge p^b>T^{5/2}\)，同样成立。末项唯一具有最低赋值。

## 合并分母

所选素数在 Bernoulli 和的分母中贡献至少 \(h(\log M-o(\log M))\)。其余项在这些素数处至多损失对数 \(O(M)\)，因为 \(L_M(z_M)\) 的幂次分母来自与 \(M\) 互素的 \(d=u+2^{\ell-s}\)（\(u=1\) 时该项为零），调和数和各级下标可用最小公倍数清除，\(a\) 只另需 \(3^{6M}\)。在 \(d\) 的素因子处，[反向多幂次估计](gamma_harmonic_reverse_power_zh.md)给出 \(6M\log u-o(M\log M)\) 的贡献。两组互素，直接清分母的上界相同。

Euler–Maclaurin 首个遗漏项和余项积分给出
\[
 \log|g_h-\gamma|=-(6+6\log(\pi/3)+o(1))M.
\]
下界可在积分中取 \(t\in[(h+2)/(2\pi),(h+2)/(2\pi)+1]\)，此时分母中的 \(1+(t/M)^2\) 有界。对数截断的衰减指数 \(6\log3\) 更大。因此[调和数判据](gamma_harmonic_quarter_zh.md)仍成立，直接清分母的误差则趋于无穷。

取 \(M=2^s3^t\)，调节 \(t\log3/\log M\) 到任意给定比例，即得归一化对数分母的全部聚点为 \([6,12]\)。对于这些 \(M\)，原来的 \(h=6M-2\) 也有相同聚点结论。事实上 \(p=2,3\) 时每个偶数下标均满足 \(v_p(B_j)=-1\)，且 \(h=6M-2\)。设 \(e=v_p(M)\)，若 \(p^e\le(\log M)^2\) 可忽略这部分。否则对 \(j=h-i<h\)，当 \(i+2<p^e\) 时 \(v_p(j)=v_p(i+2)\le i\)，当 \(i+2\ge p^e\) 时 \(v_p(j)\le\log_p(6M)<i\)。故仍由末项决定。

[精确核验](verify_gamma_harmonic_adaptive.py)在满足所用大小条件的样本上检查了 170 个素数赋值，另查原式的 15 个下标及 4 个大素数幂组合的下标间距。小指数素因子确有例外。\(M=54,h=322\) 时二进分母由 \(j=320\) 决定，指数 \(320+1+6=327\)，高于末项的 \(322+1+1=324\)。原式的聚点论证只需控制高次幂。
