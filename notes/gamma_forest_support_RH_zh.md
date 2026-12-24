# 黎曼猜想下的非零权重数下界

沿用[调和数整数条件与短区间](gamma_forest_support_lower_zh.md)的假设和记号。这里额外采用 RH，参考 [OpenAI 关于 Dedekind ζ 函数的预印本](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) 的有理数域情形。需要的是 [Selberg 均方估计](https://openmaths.org/courses/NT-ZETA/NT-ZETA-19.html) 的形式
\[
 \int_X^{2X}|\psi(x+h)-\psi(x)-h|^2\,dx\ll Xh\log^2 X,\quad 1\le h\le X/2.
\]
在此条件下
\[
 s\gg_{C,d}\frac{M}{\log^3 M(1+\log\log M)^2}.
\]

在 \(L\le X\le M\) 上，记 \(E_X=\{x\in[X,2X]:G(x)\ne0\}\)。本区间可能跳点至多 \(sM/X\) 个，因为对每个支撑点仅需考虑 \(j\le M/X\)。每个非零常值开区间内至多有 \(O_{C,d}(1)\) 个素数。对 \(h\ge\log^2 M\) 而言，去掉各区间右端长 \(h\) 的部分，再去掉 \((x,x+h]\) 含指数至少二的素数幂的起点，其余起点满足
\(\psi(x+h)-\psi(x)\ll\log M\le h/2\)，最后一步把隐常数吸收进充分大的起始尺度。因此
\[
 |E_X|\ll sMh/X+h\sqrt M\log M+X\log^2 M/h .
\]
这里计入所有不超过 \(3M\) 的高次素数幂，粗略计数即可。

令 \(s_0=s+\sqrt M\log M\)。若 \(s_0>M/(K^2\log^2 M)\)，所需结论已得。否则选
\[
 h=X\log M/\sqrt{s_0 M}.
\]
因 \(X\ge M/K\)，有 \(h\ge\log^2 M\)，且 \(h\le X/2\)。故 \(|E_X|\ll\sqrt{s_0M}\log M\)。在 \([L,2L]\) 上用 Möbius 反演，逐项取 \(X=jL\)，得到
\[
 L/2\le |\{x\in[L,2L]: f(x)\ne0\}|
 \le\sum_{j\le K}|E_{jL}|/j
 \ll (1+\log K)\sqrt{s_0 M}\log M.
\]
代入 \(K\asymp\sqrt{\log M}\) 并扣除 \(\sqrt M\log M\) 即得结论。

这一估计只使用短区间均方信息。它限制一份整数证书的支撑大小，尚未给出无穷多份证书的存在性。
