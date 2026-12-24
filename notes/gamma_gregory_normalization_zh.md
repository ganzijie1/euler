# 中段截断的常数项由哪条恒等式决定

写 \(A_N(x)=A_{x,N}\)，将[整数次代换](gamma_gregory_nearhalf_zh.md)导数中的 m 延拓为实参数 x。由
\[
 \frac{\partial W'_x(z)}{\partial x}=(1-z)^{x-1},\qquad
 \int_0^1 W'_x(z)\,dx=\frac1z-\frac z{(1-z)(-\log(1-z))^2}
\]
可得
\[
 A_N'(x)=\sum_{k=1}^N\frac{(-1)^{k-1}}k\binom{x-1}{k-1}
 =\frac{1-\prod_{k=1}^N(1-x/k)}x,\quad
 \int_0^1 A_N(x)\,dx=\mu_N=-\sum_{k=1}^N\frac{k-1}k g_k.
\]
在零点按连续延拓理解。均值由 \(z/(-\log(1-z))=1-\sum g_kz^k\) 求导得到。初稿曾将原均值误写为零，\(N=2\) 已给出反例 \(\mu_2=-1/24\)。下文零均值只针对修正项。第二个条件确定第一个条件留下的加法常数。另有
\[
 A_N(x)=\int_{x-1}^x\sum_{k=1}^N\frac{(-1)^{k-1}}{k}\binom uk\,du .
\]
证明是把 \((1-z)^{x-1}z/(-\log(1-z))\) 写成 \(\int_{x-1}^x(1-z)^u\,du\)，逐项积分。

## 保留导数和大素数信息会发生什么

任取实数 r，取 \(D_N=2^{\lfloor 3N/4\rfloor}3^{\lfloor N/3\rfloor}\)，\(c_N\) 是 \(r-\gamma\) 最近的 \(1/D_N\) 的整数倍。令 \(\widetilde A_N=A_N+c_N\)。则

- 导数完全相同，所有质量为零的组合完全相同。特别是[两族乘法关系](gamma_gregory_frequency_zh.md)的检验值逐项相同。
- 对所有 \(p\ge5\)，各整数点取值的 p 进负幂部分相同，因为差是 p 进整数。对 2 和 3，平移项的分母指数分别小于 \(\lfloor N/(p-1)\rfloor\)，故不影响超过该平移项分母指数的各层。单个截断值可能发生抵消，这里不假设其最简分母达到任何预定高度。
- 对中段全部 m，有
\[
 r+\log m-\widetilde A_N(m)=e_m+O(e^{-0.88N}).
\]
因为 \((3/4)\log 2+(\log3)/3>0.88>\log 2\)，这保留全部中段符号及首项渐近。因而对有理 r，最优分母可以最终固定，同时上述实端估计、导数及大素数同余均成立。

这组平移改变了 \(\int_0^1 A_N(x)\,dx\)。要从这些性质进一步推出无理性，需要用到能辨认加法常数的信息，如完整的均值等式。

## 同时保留所有固定素数上的极限

还可以让平移量在每个固定素数处都趋于零。设 \(0<\alpha<\beta<1/2\)，取
\[
 U_N=\prod_{p\le N^\alpha}p^{\lfloor N/(p\log N)\rfloor},\qquad
 D_N=\prod_{N^\alpha<p\le N^\beta}p^{\lfloor N/(p\sqrt{\log N})\rfloor}.
\]
由 \(\sum_{p\le X}(\log p)/p=\log X+O(1)\) 得
\[
 \log U_N=\alpha N+o(N),\qquad
 \log D_N=(\beta-\alpha+o(1))N\sqrt{\log N}.
\]
取 \(c_N\) 为距离 \(r-\gamma\) 最近的 \(U_N/D_N\) 的整数倍，实端误差对任意固定 \(C>0\) 最终小于 \(e^{-CN}\)，且
\[
 v_p(c_N)\ge\lfloor N/(p\log N)\rfloor\quad(p\le N^\alpha).
\]
对 \(p>N^\beta\)，变化为 p 进整数。中间带里，平移的分母指数只占 \(\lfloor N/(p-1)\rfloor\) 的 \(O(1/\sqrt{\log N})\)。所有固定素数上的极限以及乘以固定次幂 N 的倒数后的极限均不受影响。取整倍数的构造只用于证明这些信息不足。

## 加上零均值与中段导数

取 \(N=4n+2,\ I=\{n+1,\ldots,3n+1\}\)，恰有 \(2|I|=N\)。置
\[
 P(x)=\prod_{m\in I}\frac{m-x}{m-1},\qquad
 R(x)=1-\frac{d}{dx}\big(xP(x)^2\big).
\]
则 \(\deg R=N,\ \int_0^1R=0\)，且 \(R(m)=1\) 对全部中段整数成立。故 \(A_N+c_NR\) 满足原有的均值条件 \(\int_0^1(A_N+c_NR)=\mu_N\)，同时在中段所有整数点与平移后的值完全相同。这一步通常改变导数。

若还要求中段导数精确相同，可略微缩小中段，例如取
\(I'=[\lceil N/3\rceil,\lfloor 2N/3\rfloor]\cap\mathbb Z\)，\(N=3n+2\)，此时 \(|I'|=n+1\)，需再删一个端点才能满足 \(3|I'|\le N\)。在新的区间上将平方换成立方，就有 \(R(m)=1,\ R'(m)=0\)。一般地，只要 \((k+2)|I'|\le N\)，取 \(k+2\) 次幂能保留一至 k 阶导数。这些结论对中段取值的同余适用，没有断言区间外或多项式系数的同余也保留。

## 中段全部一阶导数与次数阈值

若只限制中段的有理取值和导数，系数分母自由，上面的次数条件可进一步改进。令 \(P\) 对指定整数集合 \(I\subset[2,N]\) 取乘积，定义
\[
 R_k(x)=1-\frac{P(x)^{k+1}}{\int_0^1P(u)^{k+1}du}.
\]
分母为正有理数。此时零均值成立，所有指定点的取值为一，一至 k 阶导数为零。条件 \((k+1)|I|\le N\) 已经充分，也是必要的，因为 \(R_k-1\) 至少有这么多个重数计入的根，且不能恒为零。特别是 \(N=4n+2\) 的中段全部一阶导数和原均值可以同时保留。此时修正多项式唯一，分母可能包含新的大素数。

## 分母限制给出的刚性

精确的导数分母会排除最后这个扰动。事实上
\[
 N!A_N'(x)\in\mathbb Z[x],\qquad
 N!\operatorname{lcm}(1,\ldots,N+1)(A_N(x)-\mu_N)\in\mathbb Z[x].
\]
第一式由乘积直接得到。第二式用零均值逐项积分，若导数项为 \(x^{i-1}\)，原函数中的零均值项为 \(x^i/i-1/(i(i+1))\)，其中相邻整数互素。原多项式还要计入均值的分母。可将 \(D=N!\operatorname{lcm}(1,\ldots,N+1)\) 换成 \(D'=\operatorname{lcm}(D,J_N)\)，其中 \(J_N\) 为 [Gregory 系数公共分母](gamma_gregory_tailden_zh.md)。由该文的逐素数公式，\(p>\sqrt N\) 时只有 \(p(p-1)\le N<p^2\) 这一例外可能需补一个 p。小素数各至多多出 \(O(\log_p N)\) 层。因此 \(\log(D'/D)=O(\sqrt N\log N)\)。

设 \(N=4n+2\)，令 \(G=\prod_{m\in I}(x-m)^2,\ J=\int_0^1G(u)du\)。次数至多 N、在 I 上取共同值 c、一阶导数在 I 上为零、均值为零的修正只能是
\(B=b(J-G)\)，其中 \(c=bJ\)。设 \(N!B'\in\mathbb Z[x]\)，则 \(N!Nb\) 为整数。若 b 非零，
\[
 |c|\ge J/(N!N)=\exp((\kappa+o(1))N),\qquad
 \kappa=\tfrac32\log(3/4)-\tfrac12\log(1/4)=0.261624\ldots>0 .
\]
因为 \(G(u)/G(0)\) 在 \([0,1]\) 一致上下有界，且 \(\log G(0)=N\log N+N(\kappa-1)+O(\log N)\)。故任何有界平移最终都被排除。这里精确使用了第一式中的导数分母。这个刚性结论还不能决定未平移的常数是否有理。

## 少给一些节点后，导数分母条件也容许平移

上述次数刚好用尽时的刚性依赖于节点数。令 \(I_0\) 为 \(N=4n+2\) 的完整中段。从两端共删 h 个节点，记剩余集合为 S。定义
\[
 G_S(x)=\prod_{m\in S}(x-m)^2,\quad J_S=\int_0^1G_S(u)\,du,\quad
 B(x)=\frac t{N!}(J_S-G_S(x)),\quad t\in\mathbb Z .
\]
这组修正自动满足零均值、\(N!B'\in\mathbb Z[x]\)、\(B'(m)=0\ (m\in S)\)。在 S 上共同平移量的步长为
\[
 J_S/N!=\exp(\kappa N-2h\log N+O(h+\log N)).
\]
这是因为每个删去的因子在积分区间上都介于两个正的常数倍 \(N^2\) 之间。取 \(h=\lceil N/(2\log N)\rceil\)，步长的对数为 \((-0.738375\ldots+o(1))N\)，小于 \(-N\log2\)。选最近倍数即可保留全体剩余整数点原有的误差首项，同时将目标改为指定实数。

进一步取 \(h=\lceil 2N/\sqrt{\log N}\rceil,\ Y=e^{\sqrt{\log N}},\ Z=N/Y\)。令 \(D=N!\operatorname{lcm}(1,\ldots,N+1)\)，要求 t 为以下整数的倍数
\[
 U=\prod_{p\le Y}p^{v_p(D)+\lfloor N/(p\log N)\rfloor}
 \prod_{Z<p\le N+1}p^{v_p(D)} .
\]
由素数加权和公式，\(\log U\le 2N\sqrt{\log N}+O(N)\)。因此 \(U J_S/N!\) 仍比每个固定指数 \(e^{-CN}\) 小。由于 \(J_S\) 的分母整除上述最小公倍数，B 的全部系数在 \(p>Z\) 处为 p 进整数，且对任何固定 p，其赋值最终至少为 \(\lfloor N/(p\log N)\rfloor\)。于是即使保留这些局部性质，也可在占原中段比例趋于一的节点上实现同样的平移。这不保留原多项式在所有整数点的导数或跨不同 N 的递推。

[独立多项式检查](verify_gamma_gregory_normalization.py)将二项式逐项积分至 100 阶，逐阶验证原均值 \(\mu_N\)、两种分母界、\(A_N(1)\) 和递推 \(NA'_N-(N-x)A'_{N-1}=1\)。
