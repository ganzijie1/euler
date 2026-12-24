# 素数幂单位根处 Lambert 级数的二次项

固定 \(p\ge5,\ q=p^h,\ G=(\mathbb Z/q)^\times,\ \xi=e^{2\pi i/q}\)。考察去掉 \(p\) 倍数的 Lambert 级数
\[
 \sum_{p\nmid n}d(n)\xi^{un}e^{-nt},\qquad u\in G,
\]
其中 \(d(n)\) 为正因子数。其 Mellin 变换除去 Gamma 因子后，在 \(s=1-z\) 处乘 \(z^2\) 得
\[
 F_u(z)=\sum_{a,b\in G}\xi^{uab}B_a(z)B_b(z),\qquad
 B_a(z)=-zq^{z-1}\zeta(1-z,a/q).
\]
这里取 \(1\le a,b<q\) 的代表元。下文的次数均指 \(z=0\) 处的 Taylor 次数。由 Laurent 展开
\[
 B_a(0)=1/q,\quad B'_a(0)=(\log q+\psi(a/q))/q.
\]

## 特征分解

记 \(\tau(\chi)=\sum_{u\in G}\chi(u)\xi^u\)。变量替换 \(v=uab\) 给出
\[
 \sum_{u\in G}\chi(u)F_u(z)
 =\tau(\chi)\left(\sum_{a\in G}\bar\chi(a) B_a(z)\right)^2
 =\tau(\chi)z^2 L(1-z,\bar\chi)^2 .
\]
对 \(h\ge2\)，非本原特征的 Gauss 和为零，本原特征均非主。因此 \(F_u(0)=F'_u(0)=0\)，二次项的全部非零特征坐标为
\(\tau(\chi)L(1,\bar\chi)^2\)。对 \(h=1\)，另有主特征坐标
\[
 -\left[(1-p^{z-1})(-z\zeta(1-z))\right]^2.
\]
其一次项除以常数项为 \(-2(\gamma+\log p/(p-1))\)，与[局部单位](gamma_zeta_units_zh.md)的两倍一致。

## 二次项生成域

对 \(h\ge2\)，若采用 [OpenAI 的 Schanuel 预印本](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 的不等式，全部 \([z^2]F_u\) 在代数数域上的超越次数恰为
\[
 1+\frac{(p-1)^2p^{h-2}}{2}.
\]
奇特征的 \(L(1,\bar\chi)\) 是非零代数数乘 \(\pi\)，由余切反射及 Dirichlet 非消失得出。偶本原特征对应的值为非零代数因子乘
\[
 \sum_{a\in G}\chi(a)\log|1-\xi^a| .
\]
此式由 \(-\log(1-r\xi^a)\) 的级数、Gauss 和与 \(r\uparrow1\) 给出。在正代数数乘法群张量 \(\overline{\mathbb Q}\) 后，各和式对应不同特征空间中的非零向量。非零性由取实对数后所得的 \(L\) 值非零保证。再取这些正代数数生成的群的乘法基，基的对数与 \(i\pi\) 在有理数域上线性无关，故由 Schanuel 代数独立。因上述线性形式满秩，平方不会改变超越次数。跨不同 \(h\) 的偶本原特征仍互异，奇特征共用同一个 \(\pi^2\)。

## 局部插值

在非负的 \(p-1\) 倍数上，\(B_a(n)=q^{n-1}B_n(a/q)\)，其中右边为 Bernoulli 多项式。由幂和公式，此值等于
\[
 \lim_{k\to\infty}p^{-k}\sum_{\substack{1\le j<p^k\\j\equiv a\bmod q}}j^n
\]
的 \(p\) 进极限。把 \(j^n\) 换成 \(\exp_p(z\log_p j)\) 给出解析插值，收敛论证同[单位平均](gamma_zeta_units_zh.md)。由偶数阶的 Bernoulli 反射恒等式及插值点稠密性，局部 \(B_{q-a}=B_a\)，所以奇特征坐标恒为零。偶非主特征的一次项由[局部对数公式](gamma_dwork_diamond_zh.md)得到与复端同一表达式中的局部对数，公共的 \(\gamma_p\) 项因特征和为零消失。

因此高层二次项的独立性由分圆对数与 \(\pi\) 提供。含 \(\gamma\) 的一次项只存在于最低层，仍与 \(\log p\) 绑定。
