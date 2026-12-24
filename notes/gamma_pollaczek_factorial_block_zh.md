# 显式连续指数段上的二次幂分母障碍

设 \(B\) 为趋于无穷的正整数，\(0<\lambda<1\) 固定，取
\[
 0\le d\le\lambda\log_2 B,\quad e=B!+d,\quad m=2^e,\quad n=m+1.
\]
则在这整段连续整数 \(d\) 上一致成立
\[
 \log\operatorname{den}R_{n,m}\ge (1-\lambda-o(1))\,n\log B .
\]
对固定 \(d\)，系数可取 \(1-o(1)\)。这里的 \(B!\) 很大，此结论用于定位理论上的例外范围。

## 赋值控制

用 [Evertse 讲义第 3 页定理 4 中的 Yu 估计](https://pub.math.leidenuniv.nl/~evertsejh/linearforms.pdf#page=3)。取 \(1000<p\le B/100,\ p\equiv3\bmod4,\ p>10(2^d+1)\)，令 \(H=(p-1)/2,\ r=2^d+1\)。有
\[
 k=2^d(2^{B!}-1)/p=HT,\qquad n=kp+r .
\]
这是因为 \(H\) 奇，且 \(p-1,\varphi(H)\) 均整除 \(B!\)。用提升指数公式可知 \(v_p(T)\ge\lfloor B/p\rfloor\)。

对 \(U=2k,T,pT\)，证明 \(1\le i\le5e\) 时 \(v_p(U\pm i)\le i/100\)。在 \(i<p^{\lfloor B/p\rfloor}\) 时赋值为 \(v_p(i)\)，结论直接成立。否则 \(i\ge B^{40}\) 对充分大的 \(B\) 一致成立，因 \(\lfloor B/p\rfloor\ge B/(2p)\)，且 \((\log p)/p\) 在此范围递减。

写 \(U=q(2^{B!}-1)\)，其中 \(q\) 是正有理数，高度对数 \(O(\log B)\)，\(v_p(q)\in\{-1,0\}\)。将 \(U\pm i\) 写成 \(q(2^{B!}-\alpha)\)，其中 \(\alpha=1\mp i/q\) 为有理数。若 \(\alpha\) 不为单位则差的赋值直接为零。对单位情形，\(\alpha\) 高度对数 \(O(\log e)\)。因 \(U>5e\)，差非零。对 \(2^{B!}\alpha^{-1}-1\) 用所引定理，取数域为有理数域，两个底数为 \(2,\alpha\)，指数为 \(B!,-1\)，得
\[
 v_p(U\pm i)\ll p(\log B)^2(\log e)^2\ll B^4
\]
对充分大 \(B\) 成立，足够得到所需不等式。

## 素数求和

应用[二次幂轨道的 Beta 估计](gamma_pollaczek_dyadic_large_zh.md)。此时 \(r\) 由 2 改成了 \(2^d+1<H\)，故 \(i+H(2k-h)\le n\) 仍给出 \(t\le T+h+1\)。主项中 \(B_r(Y)\) 无常数项，所有非零单项式都对应 \(t=T\)。相应首项成为
\[
 pD(n!)^2A_{n,m}\equiv
 -4^{2k-1}(r!)^2c^{k-1}r_r(2^{d+1})^2\pmod p .
\]
因此只需排除整除正整数 \(r_r(2^{d+1})\) 的素数。这个整数对数为 \(O(2^d)\)，由生成函数在 \(1/2\) 处估计即得。被排除的素数均大于 \(10(2^d+1)\)，所以所损失权重 \(\sum(\log p)/p=O(1)\)。

由固定模 4 的等差数列素数定理，合格的素数权重之和至少为 \(\tfrac12(1-\lambda-o(1))\log B\)。各自贡献至少 \(2v_p(n!)\log p\)，用 \(v_p(n!)\ge\lfloor n/p\rfloor\) 即得结论。固定 \(d\) 时下端为常数，直接得到系数 \(1-o(1)\)。
