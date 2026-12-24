# 由整数多项式给出的奇分母下界

在[中心差分](gamma_bt_binetcentral_zh.md)的假设下，令 \(Q_o\) 为 \(Q\) 的奇部。则
\[
 \log Q_o\ge 0.841 M-O(\log(M+1)).
\]
下面给出更一般的整数多项式版本。设 \(P\in\mathbb Z[X]\) 非零，次数 \(r\le M/2\)，\(P(0)=0\)，且在 \([0,1/4]\) 上非负。则
\[
 Q_o\|P\|_{[0,1/4]}\ge (r+1)^{-O(1)} .
\]

## 不同阶中心差分共用一个二进界

令 \(Z=2-z-z^{-1}\)，展开
\[
 16^rP(Z/16)=\sum_{n=-r}^r c_n z^n,\qquad
 S=-2\sum_{n=1}^r c_n(2A_{2n}-A_n).
\]
因 \(Z^j\) 对应 \(2j\) 阶中心差分，[中心差分赋值](gamma_bt_binetcentral_zh.md)给出
\[
 v_2(S)\ge\min_{1\le j\le r}
 \left(4(r-j)+2j-\lfloor\log_2(2j)\rfloor+v_2((2j)!)\right)
 \ge4r-O(\log(r+1)).
\]
同时 \(Q_o S\) 为整数。

## 正性

圆周上 \(0\le Z\le4\)，故 \(c_0>0,\ |c_n|\le c_0\le16^r\|P\|\)，且 \(2\sum_{n>0}c_n=-c_0\)。以 \(16^rP(Z/16)/(2\pi c_0)\) 为概率密度。对照中心差分证明，将
\[
 W(t)=-2\sum_{n=1}^r (c_n/c_0)e^{-nt}
\]
代入 Poisson 核，仍有 \(W(t)\le 2/(e^t+1)\)，所以对数项贡献至少 \(-1/2\)。对余项使用
\[
 \frac1{e^{nt}-1}-\frac2{e^{2nt}-1}=\frac1{e^{nt}+1},
 \qquad \sum_{n\ge1}\frac1{e^{nt}+1}\le \frac1{e^t-1}.
\]
故 \(S/c_0\ge\gamma+2\log2-1/2-2E>0\)，且逐项估计得 \(S/c_0=O(r\log(2r))\)。结合二进界即得结论。

## 取具体多项式

取 \(P=(X^{180}(1-4X)^{37}(1-5X)^{33})^{2k}\)，\(k=\lfloor M/1000\rfloor\)。由[有理数证书](verify_gamma_cheb_filter.py)知 \(\|P\|\le e^{-841k}\)，次数 \(500k\)。代回即得。

对 \(w=e_1\)，由[奇数调和差分](gamma_odd_harmonic_lattice_zh.md)在 \(-j\) 处的公式，\(P=X^j\) 时 \(S/16^j=1/(2j\binom{2j}j)\)。[精确检验](verify_gamma_bt_binetcentralpoly.py)核对了前 40 个单项式与 \(k=1\) 的 500 次多项式。

更一般地，设 \(t_{\mathbb Z}([0,1])\) 是区间 \([0,1]\) 的整数 Chebyshev 常数。任取非常数 \(R\in\mathbb Z[X]\) 且 \(\|R\|_{[0,1]}<1\)，则 \(R(0)=R(1)=0\)，而 \(R(x)R(1-x)=B(x(1-x))\) 对某个 \(B\in\mathbb Z[X]\) 成立，\(\deg B=\deg R\)。对 \(B\) 取最大允许偶次幂得
\[
 \liminf_{M\to\infty} M^{-1}\log Q_o\ge-\log t_{\mathbb Z}([0,1]).
\]
