# 奇素数处的 Gregory 主极点与矩消失的整除代价

取 \(X\) 足够大，\(h=\lceil\log_2 X\rceil\)。对奇素数 \(p\le X^{1/10}\)，设 \(e=p-1\)。以下给出一个研究推导。对 \(X/2<n\le X\)，除至多 \(O(p^5h^2)\) 个 n 外，有
\[
 v_p(T_n)\le -\lfloor n/e\rfloor+O(p^2h^2),\quad
 T_n=\sum_{k=1}^n \frac{[z^k]B(z)}k,\quad
 B(z)=\frac{z}{(1-z)(-\log(1-z))}.
\]
常数均绝对。若整数多项式满足 \(YC(Y)=L+(1-Y)^d H(Y)\)，其中 H 整系数且 \(d\le n\)，则在同一非例外集合上，[Gregory 截断](gamma_cm_gregorysmall_zh.md)在 \(N=n+1\) 时满足
\[
 S\in\mathbb Z\quad\Longrightarrow\quad
 v_p(L)\ge d/e-O(p^2h^2).
\]
事实上 \(v_p([z^k]B)\ge-k/e\)，由 \(v_p(j+1)\le j/e\) 对级数求逆即可。于是 \(v_p(S-LT_n)\ge-(n-d)/e-h\)，得到第二式。

## 首层极点

取全部原始 p 次单位根 \(\zeta\)，写 \(\lambda=1-\zeta,\ u=-p/\lambda^e\)。有 \(v_p(\lambda)=1/e,\ u\equiv1\bmod\lambda\)，由 \(\prod(1-\zeta)=p\) 及 Wilson 同余即得。在赋值 \(v_p(z)\ge1/(2e)\) 的闭盘内，B 的极点恰为这些 \(\lambda\)，主部为 \(-1/(1-z/\lambda)\)。

事实上 \(A=-\log(1-z)/z\) 在边界处第 j 项赋值为 \(j/(2e)-v_p(j+1)\)，唯一最小为 \(j=e\)，值为 \(-1/2\)。这是因为 \(p^a-1\ge (p-1)2a\) 对 \(a\ge2,\ p\ge3\) 成立。已知 e 个互异的根，依次除去线性因子后，余下的幂级数在闭盘内可逆，因为边界 Gauss 范数的最大项最后出现次数在每次除法中减少 1，最终为零。由求导得主部。故
\[
 v_p([z^k]B+\sum_\zeta \lambda^{-k})\ge -k/(2e)
\]
来自减去主部后解析函数在边界上的 Gauss 范数至多为 1。

取 \(P=p^s\) 为不小于 \(1000ph\) 的最小 p 次幂，\(H_0=1000Ph,\ J=eH_0\)。固定 \(n\equiv r\bmod e\)，\(0\le r<e\)。则
\[
 (-p)^{(n-r)/e}T_n\equiv
 -F(n),\quad
 F(x)=\sum_{0\le j<J}\frac{\sum_\zeta\lambda^{j-r}u^{(x-r)/e}}{x-j}
 \pmod {p^{H_0-h-2}} .
\]
其中误差来自解析部分和 \(j=n-k\ge J\) 的极点项，分别有下界 \(n/(2e)-1-h\) 和 \(H_0-1-h\)。对充分大的 X，所取参数一致有 \(J=o(X)\)。

## 分盘计数

每个模 P 的剩余类选代表 \(a\in[0,eP)\) 满足 \(a\equiv r\bmod e\)，写 \(x=a+Pw\)。按
\(u^{(x-r)/e}=u^{(a-r)/e}\exp(Pw\log u/e)\)
解释该盘上的幂。在 \(|w|_p\le p\) 上幂级数收敛且 Gauss 范数为 1。事实上 \(v_p(u-1)\ge1/e,\ v_p(\log u)\ge1/e\)，由二项展开 \(v_p(u^p-1)>1/e\)，故公式在整数取值与所需的幂一致。这里 \(s\ge2\)。

考虑
\[
 D(w)=\prod_{0\le j<J}\frac{x-j}{p^{\min(s,v_p(a-j))}},\qquad R(w)=D(w)F(x).
\]
在单位盘中 D 的 Gauss 范数为 1。在半径 p 盘中，每个非同类因子范数至多为 1，同类因子范数至多为 p。故 R 在半径 p 盘中的系数赋值下界（第 i 次系数赋值减 i）为
\[
 -B_0,\qquad B_0=1+s+\lceil J/P\rceil.
\]
在 \(w=0\) 只保留 \(j=a\) 的项，分子为 \(e(-p)^{(a-r)/e}\)，故
\[
 v_p(R(0))=\frac{a-r}e-s+
 \sum_{0\le j<J,\ j\ne a}(v_p(a-j)-s)_+
 \le P+J/(P(p-1))=:B_1.
\]
最后按 \(p^{s+i}\) 的倍数逐层计数，含 a 的一类移去 a 后至多 \(J/p^{s+i}\) 个。

若第 i 次系数为 \(c_i\)，有 \(v_p(c_i)\ge i-B_0\)，且 \(v_p(c_0)\le B_1\)。故单位盘内零点数至多 \(B_0+B_1\)，不用无限级数的零点定理也可完成计数。截到 \(2H_0\) 次，遗漏项赋值超过 \(H_0\)。截断多项式约去系数最小赋值后，其约化次数至多 \(B_0+B_1\)。按一次因子分解，该次数正是闭单位盘中的零点数。

若 \(v_p(F(n))\ge H_0-h-2\)，则对应 w 处的截断多项式赋值至少同样大。如果盘内每个根与 w 的差的赋值均低于 \(h+1\)，则截断多项式赋值至多
\(B_1+(h+1)(B_0+B_1)<H_0-h-2\)，矛盾。这里使用 \(P\ge1000ph\) 和 \(J/P=1000eh\)。不同 n 不可能共用一个距离赋值至少 \(h+1\) 的根。合计至多
\[
 eP(B_0+B_1)=O(pP^2)=O(p^5h^2)
\]
个例外，得到所需估计。
