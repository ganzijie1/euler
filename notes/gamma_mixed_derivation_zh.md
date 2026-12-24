# 固定导子与素数截断及其平均

设 \(D\) 为从包含全部素数对数及 \(\gamma\) 的域到 \(\mathbb C\) 的 \(\mathbb Q\) 导子。令
\(r_n=H_n-\log n\)，\(a_p=D(\log p)\)。
下列限制只需要对数的可加性。

若 \(D(r_p)\) 沿素数收敛到 \(b\ne0\)，则
\[
 D\left(\frac1N\sum_{n=1}^Nr_n\right)
 =-\sum_{p\le N}\frac{v_p(N!)}N a_p
 \sim b\log\log N .
\]
事实上 \(a_p\to-b\)，且权重非负，总和为
\(\sum_{p\le N}1/p+O(1)\)。一次项的取整误差至多 1，高次项的总贡献至多 \(\sum_{j\ge2}1/(j(j-1))\)。用素数倒数和的 Mertens 估计即可。只需证明发散时，Euler 的素数倒数和发散定理已经足够。

这两列实数都趋于 \(\gamma\)。所以任何同时与素数截断极限以及完整 Cesàro 平均极限交换的固定导子都满足 \(D\gamma=0\)。特别地，若要证明 \(D\gamma\ne0\)，必须解释选择一种极限时所保留的额外结构。

允许导子随 \(N\) 变化也有一个简单约束。假设 \(D_N\) 仅在 \(p>\sqrt N\) 的素数对数上可能非零，且在那里一致有 \(D_N(r_p)=b+o(1)\)。则
\[
 D_N\left(\frac1N\sum_{n\le N}r_n\right)\longrightarrow b\log2 .
\]
这里权重只有一次项，取整误差由 \(\pi(N)/N=o(1)\) 控制。若同时要求平均极限为 \(b\)，则仍有 \(b=0\)。此论证未限制对较小素数的可调作用。

## 同尺度下的可行构造

在[素数对数代数独立的前提](gamma_mixed_shift_zh.md)下，取 \(L_N=\lceil\log N\rceil\) 和每个有理数 \(t\)，令
\[
 \sigma_{N,t}(\log p)=(1-t/L_N)\log p
\]
作用于所有素数对数。对 \(L_N>|t|\)，这是对数生成域的自同构。固定有界 \(t\) 时
\[
 \sigma_{N,t}(r_n)=r_n+t\log n/L_N.
\]
在 \(\eta N\le n\le N\) 上一致趋于 \(\gamma+t\)，其中 \(0<\eta<1\) 固定。在全部整数平均意义下，每个固定正整数 \(d\) 满足
\[
 \frac1N\sum_{n=1}^N \sigma_{N,t}(r_n^d)\longrightarrow(\gamma+t)^d.
\]
这由一致有界及让 \(\eta\downarrow0\) 得到。两边都是次数至多 \(d\) 的 \(t\) 多项式，故各阶导数也收敛。此例中一阶导子在固定素数上的取值都趋零，却能同时平移末端值和全部固定次平均矩。

但跨尺度时，就算只传递一个已知有理零极限也会失效。
\[
 r_{N^2}-r_N\longrightarrow 0,\qquad
 \sigma_{N,t}(r_{N^2}-r_N)\longrightarrow t .
\]
对任意一列导子，若 \(D_N r_N\to b\)，则 \(D_N(r_{N^2}-r_N)\to b\)，因为调和数是有理数且 \(\log(N^2)=2\log N\)。这条跨尺度限制与选取的同尺度构造无关。

## 固定比例区间内的最小一致误差

令 \(\lambda>1\) 固定，\(L=\log N,\ h=\log\lambda\)。在所有完全可加复值算术函数 \(f\) 上有
\[
 \inf_f\max_{N\le n\le\lambda N}|f(n)-1|
 \sim\frac{h}{2L}.
\]
上界由 \(f(n)=2\log n/(2L+h)\) 给出。若素数对数代数独立，赋给各素数对数任意导数即可实现所有这样的 \(f(n)=D(r_n)\)。

下界只须使用 \(n=2^a3^b\)。取 \(0<\delta<h/2\)。对所有充分大的 \(s\)，带
\(s\le a\log2+b\log3\le s+\delta\)
内存在非负整数点分别满足 \(a>b\) 和 \(a<b\)。确实，由 \(\log3/\log2\) 无理，其非负整数倍取小数部分的某个固定有限前缀已构成任意给定精度的网，故可用有界 \(b\) 和足够大 \(a\) 命中该带。交换 2 和 3 即得另一侧点。

对 \(s=L,L+h-\delta\) 各取一次。每对的线段与对角线交于 \((t_i,t_i)\)，且
\(t_1\log6\in[L,L+\delta],\ t_2\log6\in[L+h-\delta,L+h]\)。
若四个点处的误差都至多 \(\varepsilon\)，由凸性有
\(|t_i(f(2)+f(3))-1|\le\varepsilon\)。消去共同斜率得到
\[
 \varepsilon\ge\frac{t_2-t_1}{t_2+t_1}
 \ge\frac{h-2\delta}{2L+2h}.
\]
令 \(\delta\downarrow0\) 即得。若 \(N=2^k,\lambda=2\)，用两个端点就能得到精确值 \(1/(2k+1)\)。

这意味着即使只要求在固定比例区间内给出相同的非零一阶平移，误差也不能一致达到 \(o(1/\log N)\)。

## 长度超过平方根的短区间

设 \(H=o(N),\ H/\sqrt N\to\infty\)，令 \(h=\log(1+H/N)\)。则同样有
\[
 \inf_f\max_{N\le n\le N+H}|f(n)-1|\sim h/(2\log N).
\]
上界仍由对数函数给出。记最大误差为 \(\varepsilon\)。对任意
\(\sqrt N/3\le a\le b\le3\sqrt N\) 的整数，若
\(\log(b/a)\le h-4/\sqrt N\)，取 \(q=\lceil N/a\rceil\)。则 \(N\le qa\le qb\le N+H\)，因 \(\log(qa/N)\le a/N\)。相减可得 \(|f(a)-f(b)|\le2\varepsilon\)。

以当前整数 \(a\) 为出发点，每次取
\(\min(b,\lfloor a\exp(h-4/\sqrt N)\rfloor)\)。除最后一步外，每步对数增幅至少 \(h-11/\sqrt N\)。于是
\[
 |f(b)-f(a)|\le2\varepsilon\left(1+\frac{\log(b/a)}{h-11/\sqrt N}\right).
\]
取 \(j=\lfloor\log_2\sqrt N\rfloor,\ k=2^j,\ u=\lceil\sqrt N\rceil\)。从 \(k\) 到 \(2k\) 得 \(|f(2)|\le(2+o(1))\varepsilon\log2/h\)，从 \(k\) 到 \(u\) 得 \(f(u)=jf(2)+O(\varepsilon/h)\)。又 \(u^2\) 在目标区间内，故
\[
 1-\varepsilon\le2|f(u)|\le(2+o(1))\varepsilon\log N/h.
\]
这给出所需下界。在此范围内，导子平移的最小误差远大于该段内 \(r_n\) 的变动 \(O(H/N^2)\)。
