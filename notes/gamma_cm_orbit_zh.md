# 方格子同源的共轭分布

沿用[调和数与方格子](gamma_cm_lattice_zh.md)的记号。只取 \(n=2^j,\ j\ge1\)，写 \(r_n=a/b\) 既约，\(c=b/n,\ D=bc,\ O=\mathbb Z[i]\)。对 \(H_{n^2}\)，只有最后一项的 2 进赋值为 \(-2j\)，其他项以及 \(2H_n-1/n\) 赋值严格更大。故 \(v_2(b)=2j\)，每个整除 \(D\) 的素数都整除 \(c\)。有
\[
 c\Lambda_n=b\mathbb Z+(a+ic)\mathbb Z
 =M_\alpha=\mathbb Z\alpha+DO,\qquad\alpha=a+ic.
\]
这里 \(Di=b\alpha-ab\)，且 \(\alpha\) 模 \(D\) 可逆。于是可在原挠点公式中取 \(L=b\)，子群由 \(\alpha/D\) 生成。

## 轨道测度

设 \(G=\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q(i))\)，用归一化 Haar 测度。随机 \(\sigma A_n\) 与
\[
 g(c^{-1}M_\beta)/g(O),\qquad
 \beta\ \text{在}\ (O/DO)^\times\ \text{中均匀分布}
\]
同分布。确实，曲线 \(y^2=4x^3-x\) 的复乘由 \((x,y)\mapsto(-x,iy)\) 生成，故挠点作用是 \(O\) 线性的。Weber 函数取 \(x^2\)，其纤维恰是四个单位的轨道。由[复乘第二主定理，定理 4.2](https://ravif.web.illinois.edu/exposition/seminar_talks/Complex%20multiplication.pdf#page=5)及[特殊自同构情形](https://math.uchicago.edu/~may/REU2022/REUPapers/Sheng.pdf#page=10)，所有 Weber 值生成模 \(DO\) 的射线类域。因 \(O\) 是主理想环，射线类群由与 \(D\) 互素的主理想的生成元模 \(D\) 给出，再商去四个单位。对挠点生成元检查纤维可知，实际作用模四个单位的像有此群的全部阶数。最后 \(g(iM)=g(M)\)，故可用上述均匀分布。

## 几乎处处的估计

对固定的 \(z=x+iy\ne0\)，令 \(\delta=\gcd(x,y,D),\ m=D/\delta\)。若 \(z\equiv t\beta\bmod DO\)，因乘以单位可逆，必有 \(\gcd(t,D)=\delta\)。除以 \(\delta\) 后，\(\beta\bmod mO\) 只能是 \(z/\delta\) 乘一个标量单位。约化映射由中国剩余定理满射，故
\[
 \Pr(z\in M_\beta)\le\frac{\varphi(m)}{|(O/mO)^\times|}
 \le \frac{\delta}D\prod_{p\mid D}(1-1/p)^{-1}.
\]
最后用模 \(p\) 时可逆元个数至少为 \((p-1)^2\)，由二次多项式 \(X^2+1\) 的三种分解情形即得。又
\[
 \sum_{0<|z|\le R}\delta
 \ll R^2\sum_{d\mid D}\frac{\varphi(d)}{d^2}
 \le R^2\prod_{p\mid D}(1-1/p)^{-1},
\]
由 \(\delta=\sum_{d\mid\delta}\varphi(d)\) 和圆盘中非零格点计数得到。因 \(b\mid\operatorname{lcm}(1,\ldots,n^2)\)，乘积为 \(O(\log n)\)。具体地取 \(X=n^2,\ s=1+1/\log X\)，乘积与相应的 \(s\) 次 Euler 乘积的对数差至多
\(2(s-1)\sum_{p\le X}(\log p)/p=O(1)\)，这里用 \(\lfloor X/p\rfloor\ge X/(2p)\) 及 \(\log(X!)\)。后一个乘积至多 \(\zeta(s)\le1+\log X\)。

取 \(R=cT\)，得最短向量长度不超过 \(T\) 的概率为 \(O(T^2\log^2 n/n)\)。令 \(T=\sqrt n/\log^2 n\)，概率沿二次幂可求和。由短向量估计及第一 Borel–Cantelli 引理，几乎每个**固定**的 \(\sigma\in G\) 均满足
\[
 |\sigma A_n|\ll (\log n)^8/n^2
\]
对所有充分大的二次幂成立。各层不需要独立。

## 同一轨道内的有理极限

保持 \(b,c,D\) 完全相同，改用 \(s_n=1+1/b\)。其生成元模 \(D\) 仍为单位，所以每层的共轭分布完全相同。因 \(b\ge n^2\)，有 \(n(s_n-1)\to0\)，原嵌入的极限为 \(2\zeta(4)/g(O)\ne0\)。这说明单层的全部分布信息仍允许例外嵌入。这里没有断言存在一个固定的自同构在所有层实现替换。
## 四次格和已能恢复子群的单位轨道

在所有充分大的 \(D\) 上，有
\[
 g(M_\beta)=g(M_{\beta'})\ \Longrightarrow\
 M_{\beta'}=\epsilon M_\beta,\qquad \epsilon\in O^\times .
\]
事实上，把等式同乘 \(c^4/g(O)\) 后两边代数。用同一个自同构把第一条线送到 \(M_1\)，第二条线也随之移动。由短向量公式，对协面积为 \(D\) 的这些格子有一致误差 \(O(D^{-2})\)。第一格子的最短向量长度为 1，主项为 \(2\zeta(4)\)。任何不含高斯单位的子格的最短长度至少为 \(\sqrt2\)，其主项绝对值至多为 \(2\zeta(4)/4\)。故第二格子也含单位，因模 \(D\) 的循环子群阶为 \(D\)，该单位生成整个子群。逆作用与单位乘法交换，证明完毕。


