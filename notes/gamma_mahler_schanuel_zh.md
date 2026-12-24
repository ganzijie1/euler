# Schanuel 命题对单位根求和的推论

以下采用 [OpenAI 预印本陈述的 Schanuel 命题](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)，记作 SC。按[奇数阶公式](gamma_mahler_odd_zh.md)，定义
\[
 T_p=\sum_{\xi^p=1}F(\xi)=\gamma-\log p,\qquad E=p\exp(T_p)=e^\gamma,
\]
其中 \(p\) 遍历奇素数。

对任意有限个不同奇素数 \(p_1,\ldots,p_d\)，有以下推论。

1. \(T_{p_j}-T_{p_1}\) 对 \(2\le j\le d\) 代数独立。这些差是乘法独立的正有理数 \(p_1/p_j\) 的实对数，直接用 SC。
2. 若 \(\gamma\) 是代数数，则 \(E,T_{p_1},\ldots,T_{p_d}\) 全部代数独立。事实上 \(\gamma\ne0\)，且 SC 保证 \(\log p_i\) 代数独立，所以 \(\gamma,\log p_1,\ldots,\log p_d\) 有理线性无关。再用 SC，其指数中只有 \(E\) 可能超越，原来的数中只有这 \(d\) 个对数可能超越。因此 \(E,\log p_1,\dots,\log p_d\) 必须代数独立。在代数闭包上平移即得结论。
3. 即使对 \(\gamma\) 不作假设，删去至多一个奇素数后，其余所有 \(T_p\) 也代数独立。若有最小有限相关组 \(J\)，任去一个成员 \(j\) 后，该成员在其余成员上代数。对任意包含 \(J\) 的有限组，第一条给出超越次数至少为组大小减一，故去掉同一个 \(j\) 后独立。任意有限集合都可并入 \(J\)，结论随即成立。

于是只需找到一条涉及 \(E\) 和有限多个 \(T_p\) 的非平凡代数关系，就足以在 SC 下证明 \(\gamma\) 超越。这里 \(p\exp(T_p)=E\) 属于指数等式；将不同的指数值全部替换成同一个 \(E/p\) 后，恒等为零的式子没有这种作用。
