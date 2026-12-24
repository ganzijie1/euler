# 倒数矩消去后总权重的公因子

沿用[稠密下标](gamma_elliptic_dense_zh.md)的整数条件，暂不加对数条件。令 \(D\) 为所有总权重 \(B=\sum c_n\) 的正最大公因子。对奇素数 \(p\) 置 \(L=\lfloor N/p\rfloor,\ r=m-L\)。当 \(r\ge0,\ (r+1)(p-1)\ge L\) 时，
\[
 v_p(D)=\sum_{a\ge1}\left\lfloor\frac{r}{h_a}\right\rfloor,
 \qquad h_a=p^{a-1}(p-1)/2.
\]
特别地，对 \(m\ge\delta N\)，有 \(\log D=2m\log N+O_\delta(N)\)。

## 证明

把 \(1,\ldots,N\) 中不被 \(p\) 整除的数依次写成 \(u_1,u_2,\ldots\)。模 \(p^a\) 按正负合并剩余类。每个完整周期先将所有 \(h_a\) 个类各走一次，再逆序各走一次。因此每个长度为初始 \(r\) 项的前缀中，各类计数都在 \(\lfloor r/h_a\rfloor\) 和 \(\lceil r/h_a\rceil\) 之间。

取次数为 \(m\) 的多项式
\[
 F(x)=\prod_{j=1}^{L}(1-p^2j^2x)\prod_{i=1}^{r}(1-u_i^2x).
\]
由矩条件 \(B=\sum c_n F(1/n^2)\)。倍数处为零，其余下标处的每一级同类碰撞均贡献一个 \(p\) 因子，得下界。

取节点集 \(S\) 为全部 \(p\) 的倍数及前 \(r+1\) 个单位。相应的总和为 1 的插值权重为
\[
 w_n=\frac{n^{2m}}{\prod_{j\in S\setminus\{n\}}(n^2-j^2)}.
\]
在单位处，每级最多有 \(\lceil(r+1)/h_a\rceil-1=\lfloor r/h_a\rfloor\) 个其他同类节点。在 \(n=pi\) 处，扣去倍数之间的公共平方因子，得
\[
 v_p(w_n)\ge 2(r+1)-v_p((L-i)!(L+i)!)\ge 2(r+1)-2L/(p-1)\ge0.
\]
清掉全部权重分母即得上界。

渐近式的上界来自前文 \(K=m+1\) 的差分构造。下界只取 \(p>3/\delta\) 至 \(m\) 的第一层。用 \(\sum_{p\le m}\log p/p=\log m+O(1)\)，取整损失为 \(O(m)\)，减去 \(L\) 造成的损失为 \(O(N\sum_p\log p/p^2)\)。

这说明 \(\gamma\) 前面的整数系数本身含有足够大的因子。能否同时消掉这些因子还取决于调和数部分，以及消去对数所加的约束。
