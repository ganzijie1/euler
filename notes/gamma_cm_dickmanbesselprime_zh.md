# 素数分母的贝塞尔有限部

采用 [OpenAI 关于 Schanuel 猜想的预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 的结论作为前提。记 \(B\) 为由代数数、\(\pi\) 以及全部代数单位的对数生成的域。这里允许所有对数分支，代数单位指自身和倒数都为代数整数的数。再令 \(B_2=B(\log2)\)。

对每个奇素数 p 任选 \(1\le a_p<p\)。由[有限部公式](gamma_cm_dickmanbesselorders_zh.md)定义
\[
 Z_p=C_{a_p/p-1/2}=-2\log2-\psi(a_p/p).
\]
则 \(Z_p-\gamma\) 全族在 \(B_2\) 上代数独立。在 \(B_2(\gamma)\) 上，去掉至多一个素数后所有 \(Z_p\) 代数独立。可使所去掉的素数与各个 \(a_p\) 的选择无关。

## 证明

素数的实对数在 B 上代数独立。事实上任何有限多个这样的对数与有限多个单位对数和 \(i\pi\) 的有理基合并后仍线性独立。清分母取指数，正有理数若为代数单位只能等于 1，故素数部分必须平凡。合并后的指数均为代数数，由 Schanuel 结论得到代数独立性。每个待检验关系只需有限多个单位即可。

取 \(\zeta=e^{2\pi i/p}\)。用[有理参数的对数公式](gamma_relative_digamma_zh.md)，
\[
 \psi(a/p)+\gamma=-\log p+
 \sum_{j=1}^{p-1}\zeta^{-aj}\log(1-\zeta^j).
\]
所有 \(1-\zeta^j\) 的比值均为代数单位，因为 \((1-\zeta^j)/(1-\zeta)\) 是代数整数且范数为 1。它们的积为 p。于是每一项的对数模 B 都等于 \(\log p/(p-1)\)，故
\[
 Z_p-\gamma=\frac p{p-1}\log p+b_{p,a_p},\qquad b_{p,a_p}\in B_2 .
\]
这证明第一项结论。加入 \(\gamma\) 后，若出现相关性，选最小有限支撑的素数集合，使 \(\gamma\) 代数于相应的对数域。从支撑中删去一个素数。由代数闭包的交换性，剩余对数在 \(B_2(\gamma)\) 上独立。此选择只涉及 \(\gamma\) 与素数对数。再逐坐标平移即得断言。

若 \(\gamma\) 有理，根本不需要去掉任何素数。该结果不能排除这种情况。
