# 去掉伸缩后，用相邻两层消去调和数的极点

固定奇素数 p，令
\[
 f_l(x)=\frac{x(x-1)\cdots(x-pl+1)}{l!},\qquad f_0=1,
\quad Q(n)=\sum_{l\ge0} f_l(n)^2 .
\]
对正整数 n，定义
\[
 A(n)=\frac p{p-1}
 \frac{\sum_{l\le n/p} f_l(n)^2(H_{n-pl}-H_l/p)}{Q(n)},
 \qquad B(n)=\frac{pA(pn)-A(n)}{p-1}.
\]
有
\[
 \lim_{n\to\infty}B(n)=\gamma,\qquad
 \frac{B(n)}{pn}\equiv1+n/p\pmod p\quad(p\mid n).
\]
所以沿 \(n=p^k,\ k\ge1\)，这列有理数在实数处趋于 \(\gamma\)，在 p 进处以精确赋值 \(k+1\) 趋于 0。

## 实数处

与[两端系数](gamma_quantum_twosides_zh.md)相比，权重乘了 \(p^{2l}\)。写 \(m=n-pl\)，权重相邻比为
\[
 W(m+p)/W(m)=\frac{((n-m)/p)^2}{((m+1)\cdots(m+p))^2}.
\]
同样的集中估计给出 \(m/(n/p)^{1/p}\to1\) 依概率成立，任意固定比例的尾部至多 \(O(n e^{-c n^{1/p}})\)。因 \(l\sim n/p\)，对数主项 \(\log m-(\log l)/p\) 趋于零，故 \(A(n)\to\gamma\)。

## 有限处

令
\[
 G(n)=-\frac{\sum_{l\ge1}(f_l(n)f_l'(n)+H_l f_l(n)^2/p)}{Q(n)} .
\]
对 \(pl\le n\)，对数导数为 \(H_n-H_{n-pl}\)。当 \(pl>n\) 时有因子 \(f_l(n)=0\)。故 \(A(n)=p(H_n+G(n))/(p-1)\)。

对整数 n，连续 pl 个因子的乘积在扣除 \(l!\) 后至少有 l 个 p 因子。删除其中任意一个因子时，按各层 \(p^a\) 的倍数个数计数，下界最多损失 \(\lfloor\log_p(pl)\rfloor\)。因此
\[
 v_p(f_l(n)/n),\ v_p(f'_l(n))\ \ge l-1-\lfloor\log_p l\rfloor .
\]
当 \(l\ge2\) 右端至少为一。又 \(v_p(H_l)\ge-\lfloor\log_p l\rfloor\)，故 \(p\mid n\) 时 l 至少为二的各项除以 n 均为零模 p。对 \(l=1\)，\(f_1(n)/n\equiv f'_1(n)\equiv -1\bmod p\)。这里还需计入 \(H_1 f_1(n)^2/(pn)\)，其模 p 等于 \(n/p\)。因此
\[
 G(n)/n\equiv-1-n/p\pmod p .
\]
当 \(p^2\mid n\) 时，后一项消失。由[差分公式](gamma_cm_harmonicfirst_zh.md)，\(L_p(x^n)=H_{pn}-H_n/p\) 的赋值至少为 \(v_p(n)\)，因为 \(\binom nk=(n/k)\binom{n-1}{k-1}\)，且 \(k-1\ge v_p(k)\)。代入
\[
 B(n)=\frac{p}{(p-1)^2}(p L_p(x^n)+pG(pn)-G(n))
\]
即可读出同余。
