# 分块变化的中心正例也有完整分母主项

[固定分子的分母定理](gamma_cm_gregoryfullrate_zh.md)可允许 C 随长度变化。设在 \(X\le n\le 2X\) 有 \(X^{o(1)}\) 个相邻子区间，每段各取一个非零整数多项式 \(C=\sum c_a x^{a-1}\)。下标 \(a\le X^{O(1)}\)，非零项个数 \(m=o(\log X)\)，且 \(\log\max(2,|c_a|)\le X^{o(1)}\)，各界一致成立。则密度一的 n 上有
\[
 \log\operatorname{den}(S_{n+1}(C))=(1+o(1))n\log n .
\]

取任意固定 \(0<\epsilon<1/4\)，先只计 \(X^\epsilon\le p\le X^{1/2-\epsilon}\) 和 \(X^{1/2+\epsilon}\le p\le X^{1-\epsilon}\)。删去长度低于 \(X^{1-\epsilon/2}\) 的子区间，总长度为 \(o(X)\)。在余下每段中，第一组素数的完整周期数和第二组素数的连续 b 个数均至少为正的 X 幂。因此前篇的边界损失一致趋零。对高次幂例外，长度为 H 的段内占比至多 \(O(1/p+p/H)\)，由 \(\sum_{2\le j\le1/\epsilon}(H/p^j+1)(j+1)p\) 得到，常数依赖于 \(\epsilon\)。

取 \(J=\lceil\sqrt{m\log X}\rceil\)。前篇幂矩引理的全部广义 Vandermonde 行列式的乘积非零，对数绝对值至多
\(2^J O(mJ\log X+m\log m)=X^{o(1)}\)。把各下标和非零系数也乘入，再合并全部区间，对数绝对值仍为 \(X^{o(1)}\)。所以删去的素数在 \(\log p/(p-1)\) 权重下总损失为 \(o(1)\)。其余素数的幂矩零点比例至多 \(m/J+o(1)=o(1)\)。代回前篇给出下界系数 \(1-4\epsilon-o(1)\)，令 \(\epsilon\) 趋零即证。

## 显式应用

在每个二进区间 \(X\le n<2X\)，令 \(g=\lfloor\sqrt{\log X}\rfloor\)，取不超过 \(X/(2g^2)\) 的最大三次幂 \(v=3^h\)。记 u 为最接近 \(\sqrt{n/(2v)}\) 的正偶数。则 \(u\asymp g\)，区间内只改变 \(O(g)\) 次。下面构造
\[
 C(1)=1,\qquad \sum c_a\log a=0,\qquad C(-s)>0\quad(s>0),\qquad
 0<\gamma+S_{n+1}(C)=2^{-n+o(n)} .
\]

写 \(e_a=x^{a-1},\ T=u^2\)。从 \(e_{vT}\) 开始，要减去的对数为 \(2\log u+h\log3\)。令 \(b=2^{\lfloor\log_2u\rfloor}\)，将 \(\log u\) 按[中央项](gamma_cm_gregoryreal_zh.md)展开为从 b 至 \(2b\) 及从 b 至 u 的相邻对数差。把 \(\log3\) 展开为从 u 至 \(3u\) 的相邻对数差。对每项 \(\log((j+1)/j)\) 用
\[
 e_{v(j+1)h_j}-e_{vjh_j},\qquad h_j=\lfloor T/j\rfloor
\]
表示。减完得 B，支集在 \(v(T\pm3u)\) 内，因为 \(j\ge b>u/2\)。令 \(H=\|B\|_1\ll g\log X\)。

取 \(w=u-9\)，令
\[
 D=-e_{vuw}+e_{v(u+13)w}+e_{vu(w+13)}-e_{v(u+13)(w+13)},\qquad C=B+2HD .
\]
该矩形系数和及对数和均为零，且 v 为奇数。除去 \(s^{vuw-1}\) 后，\(D(-s)\) 的剩余因子为
\[
 1+s^{13vw}-s^{13vu}+s^{13v(u+w+13)} .
\]
对 \(s\le1\) 它至少为 1。对 \(s\ge1\)，因 \(u+w+13\ge2u\)，它至少为 \(s^{13vu}\)。两端分别覆盖 \(v(T-9u)\) 和 \(v(T+4u)\)，故 \(C(-s)\ge HD(-s)>0\)。

所有下标都在 \(n/2+O(n/g)\)，系数总量为多项式量级。由[积分公式](gamma_cm_gregorysmall_zh.md)取中心附近宽 \(1/n\) 的区间作下界，对各项用 Beta 积分作上界，即得误差。上述移动分子定理同时给出密度一的分母渐近。因此这族具有定号和指数精度的有理逼近，在这些长度上乘分母后误差反而发散。
