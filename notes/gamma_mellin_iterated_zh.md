# 两次积分后的常数项与整导数

取[三阶核](gamma_mellin_entire_zh.md)。记 \(\mathcal I f(t)=\int_0^t f(x)\,dx/x\)，定义 \(V=\mathcal I F,\ W=\mathcal I^2 F\)。其 Mellin 变换给出
\[
 \widehat F(s)=(1-s)\left[6b\frac{\Gamma(1+s/2)-\Gamma(1+s/3)}s+a\Gamma(1+s/2)\right].
\]
由 \(W(t)=\int_0^t F(x)\log(t/x)\,dx/x\)，得
\[
 W(t)=(a-b\gamma)\log t-\widehat F'(0)+O_{a,b}(e^{-t^2/2}),
\]
\[
 \widehat F'(0)=\frac{5b}{12}(\gamma^2+\zeta(2))-\frac{a\gamma}{2}-(a-b\gamma).
\]
若 \(a=b\gamma\)，则
\[
 W(+\infty)=\frac{a^2}{12b}-\frac{5b}{72}\pi^2
\]
必为超越数。这里 \(W\) 的增长性质本身等价于待判定关系。

## 从整数到分母再回到整数

\(V\) 的零点导数全为整数，因为在 \(n=dk,\ d=2,3\) 处 \(n!/k!\) 含有因子 \(n\)，且 \(t^2 e^{-t^2}\) 项还有额外的整数因子。令 \(D_N\) 为 \(W\) 的前 \(N\) 阶导数的正最小公分母。则
\[
 \log D_N\sim N/2 .
\]
的确，对 \(p>\sqrt N\) 且 \(p\ge5\)，只有指标 \(n\) 为 \(p\) 的倍数才需考虑。设 \(n=lp\)。若 \(d\mid n\)，就有 \(d\mid l\)。阶乘比的赋值为 \(l-l/d\)，只有 \(l=d=2\) 时小于 2。该阶中三次项不出现，括号内的系数为 \((-1)^p(6b-2ap)/p!\)，对 \(p\nmid6b\) 恰给出一层分母。小素数的总对数贡献至多 \(O(\sqrt N\log N)\)。由素数定理即得。

若改取 \(\widetilde W(t)=W(t^2)\)，所有零点导数又都是整数。事实上第 \(2n\) 阶中出现 \((2n)!/(n^2 k!)\)，其中 \(n=dk\)，约去 \(k!\) 后仍含有 \(n,2n\) 两个不同因子。正实轴无穷远极限保持不变。

更一般地，对固定整数 \(r\ge1\)，\((\mathcal I^rF)(t^r)\) 的导数全为整数，因为 \((rn)!/k!\) 含有 \(n,2n,\ldots,rn\)。这说明仅靠有限次积分后零点导数的整性，无法直接排斥上面的超越极限。
## 高阶常数能约束什么

置 \(C_j=[s^{j-1}]\widehat F(s)\)。则
\[
 \mathcal I^r F(t)=\sum_{j=1}^r
 (-1)^{j-1}C_j\frac{(\log t)^{r-j}}{(r-j)!}
 +O_{a,b,r}(e^{-t^2/2})
\]
由积分核 \((\log(t/x))^{r-1}/(r-1)!\) 展开立即得到。每个 \(j\ge2\) 都有
\[
 C_j=6b(2^{-j}-3^{-j})\frac{(-1)^j}j\zeta(j)
      +P_j(\gamma,\zeta(2),\ldots,\zeta(j-1))
\]
其中 \(P_j\) 为有理多项式。这来自 \(\log\Gamma(1+s)\) 的 Taylor 展开，最高次数的 ζ 值仅线性出现。因此对每个 \(r\ge2\) 有域的等式
\[
 \mathbb Q(C_1,\ldots,C_r)
 =\mathbb Q(\gamma,\pi^2,\zeta(3),\zeta(5),\ldots,\zeta(j):3\le j\le r,\ j\ {\rm odd}),
\]
右端的奇数项只取不超过 \(r\) 者。

采用[OpenAI 奇数 ζ 值预印本的主定理](https://raw.githubusercontent.com/openai/math/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex)，即 \(\pi,\zeta(3),\zeta(5),\ldots\) 在代数数域上代数独立，可得以下条件性推论。

- 如果 \(\gamma\) 是代数数，\(C_2,C_3,C_5,C_7,\ldots\) 全部代数独立。
- 无论 \(\gamma\) 如何，去掉至多一个元素后，\(C_2,C_3,C_5,C_7,\ldots\) 代数独立。任意有限前缀有 \(m\) 项时，加上 \(C_1\) 后超越次数至少 \(m\)，所以前缀本身至少 \(m-1\)。按顺序贪心保留超越于已有项的元素，最多只会舍弃一次。
- 要用这个方向证明 \(\gamma\) 超越，若能在上述序列中找到任何非平凡代数关系即足够。这个条件很强。若 \(\gamma\) 与全部列出的基本周期代数独立，则上述序列也无任何非平凡关系。

这里没有对 OpenAI 的预印本做独立验证。域的等式和常数展开不依赖该预印本。

