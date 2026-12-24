# 用三次项收紧匹配截断的间距

沿用[间距条件](gamma_cotangent_spacing_zh.md)。若 \(D\le D'\le1.17D\) 都满足该条件，则充分大时
\[
 \frac{b_1}{A}=\frac{b'_1}{A'},\qquad
 \frac{b_3}{A}=\frac{b'_3}{A'},\qquad
 D'/D\le1+\frac{5(\log3-1)}{9-(\log3-1)}+o(1)<1.0554.
\]

## 两组额外素数的代价

记 \(C=2A,\ C'=2A'\)，皆为非零整数，\(\lambda=\log3-1\)。先假定归一化奇系数一直相等到 \(k-1\) 次，其中 \(k=2\) 或 4。前文已经证明 \(k=2\) 的假设成立。

在 \(D<p\le D'\) 中，若 \(p\nmid C'\)，则 \(v_p(C)\ge k+1\)。确实，用 \(P_{<k}\) 表示截短到次数小于 \(k\)。有
\[
 P_{<k}(p)\equiv C\pmod {p^{k+1}},\qquad
 P'_{<k}(p)\equiv 2C'\pmod p .
\]
这里撇号表示第二个多项式。前者来自 \(P(p)=C\)，后者来自[一次项同余](gamma_cotangent_cutoff_zh.md)及 \(v_p(b'_3)\ge-1\)。由 \(P_{<k}(p)=C P'_{<k}(p)/C'\) 得结论。

在 \(2D<p\le2D'\) 中，若 \(p\nmid C\)，同理 \(v_p(C')\ge k+1\)，因 \(P_{<k}(p)\equiv0\bmod p\) 且 \(P'_{<k}(p)\equiv C'\bmod p^{k+1}\)。

令两类例外素数的对数和分别为 \(xD,yD\)，置 \(s=D'/D-1\)。扣除各自必有的区间素数乘积后，
\[
 kx+2s-y\le\lambda+o(1),\qquad
 s-x+ky\le(1+s)\lambda+o(1).
\]
第一式乘 \(k\) 并加第二式，舍去 \((k^2-1)x\)，得
\(s\le(k+1)\lambda/(2k+1-\lambda)+o(1)\)。
取 \(k=2\) 得 \(s<0.061\)。

## 三次项行列式

写 \(R=C'P-CP'\)，其一次项为零，三次项系数记 \(u\)。若 \(u\ne0\)，乘以[通用分母](gamma_cotangent_split_zh.md) \(M_3(D')\) 后所得非零整数满足
\[
 \log|M_3(D')u|\le (11/6+\log3)D'+o(D).
\]
对 \(D'<p\le2D\)，\(R(p)=0\)，全部系数均被 \(p\) 整除，故 \(v_p(u)\ge3\)。

对 \(D'/5<p\le D/2\)，置 \(t'=\lfloor D'/p\rfloor\in\{2,3,4\}\)。由[筛选同余](gamma_cotangent_filter_zh.md)，\(\mathcal E(R(pX))\equiv0\bmod p^2\)。五次及以上项的赋值至少为 \(5-t'\)，而 \(\eta(-3)=-1/8\)，故 \(v_p(u)\ge\min(-1,2-t')\)。加上 \(M_3(D')\) 在该处的赋值 \(\min(3,t')\)，三段分别至少贡献 1、2、1 次。合计得到
\[
 \log|M_3(D')u|\ge3(2D-D')+D/2+D'/3-D'/4-D'/5+o(D).
\]
当 \(D'/D\le1.061\) 时该下界超过上界，故 \(u=0\)。回到前节取 \(k=4\) 即得结论。
