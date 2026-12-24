# 精确满足对数加法公式时第一行的分子下界

对有限支撑整数权重取 \(A_j=\sum_n w_n(H_{jn}-1/(2jn))\)，假设 \(a=A_1\ne0\) 且
\[
 A_{uv}=A_u+A_v-a\qquad (uv\le M).
\]
则既约分子的绝对值满足
\[
 \log|\operatorname{num}(a)|\ge \tfrac12 M\log M-O(M).
\]
仅需要 \(u=2\) 或 \(u\) 为不超过 \(\sqrt M\) 的素数时的部分关系。

## 解析函数的许多零点

固定素数 \(p\le\sqrt M\)。由[偶次展开](gamma_bt_binetpower_zh.md)，存在级数
\[
 G(X)=\sum_{i\ge1}c_i X^i,\qquad
 v_p(c_i)\ge 2i-\lfloor\log_p(2i)\rfloor,\quad
 G(n^2)=pA_{pn}-A_n .
\]
令 \(r=\lfloor M/(2p)\rfloor\)。由精确加法关系，
\[
 H(X)=G(4X)-G(X)-(p-1)(A_2-a)
\]
在 \(1^2,\ldots,r^2\) 处为零。令 \(h=2r-\lfloor\log_p(2r)\rfloor\)，则 \(H\) 所有系数均在 \(p^h\mathbb Z_p\)。事实上次数至少 \(r\) 的尾项已有此性质。对每个单项式模首一多项式 \(\prod_{n=1}^r(X-n^2)\) 取余，仍满足此界。余式逐项求和收敛，因为各系数赋值趋于无穷。总余式次数小于 \(r\) 且在上述 \(r\) 个不同点为零，故为零。

由此 \(v_p((4^i-1)c_i)\ge h\)。记
\[
 E_p=\max_{1\le i\le r}v_p(4^i-1).
\]
故 \(G(1),G(p^2)\) 均被 \(p^{h-E_p}\) 整除。设 \(b=A_p-a\)，由 \(A_{p^2}=a+2b\) 得
\[
 G(1)=(p-1)a+pb,\qquad G(p^2)-G(1)=(p-1)b.
\]
因此 \(v_p(a),v_p(b)\ge h-E_p\)。

## 合并所有小素数

有 \(E_2=0\)。对奇素数 \(p\)，令 \(t\) 是 4 模 \(p\) 的阶。由二项展开，\(v_p(4^{ti}-1)=v_p(4^t-1)+v_p(i)\)。于是
\[
 E_p\log p\le (p-1)\log4+\log M .
\]
对 \(p\le\sqrt M\) 求和，损失为 \(O(M)\)。又 \(h\log p=(M/p)\log p+O(\log M)\)。由 \(\sum_{p\le x}(\log p)/p=\log x+O(1)\) 得结论。该末式也可由 \(\log(\lfloor x\rfloor!)=\sum_{p^j\le x}\lfloor x/p^j\rfloor\log p\) 及 Chebyshev 界直接得到。

若 \(w\) 质量一、零对数和且 \(QA_j\) 在 \(j\le M\) 时全为整数，则 \(4Q\|K_w\|_*<1\) 会迫使精确加法公式成立。特别地，若 \(0<|A_1|\le1\)，此时 \(\log Q\ge\tfrac12 M\log M-O(M)\)。这个结论有乘积小于常数的前提。
