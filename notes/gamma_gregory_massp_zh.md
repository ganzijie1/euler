# 固定总权重为 p 并清除上半区全部素数

令 p 为充分大的模八余三的素数，\(N=p-1\)。存在整数权重 v 满足
\[
 \sum v_m=p,\qquad \sum v_m\log m=0,\qquad \sum m v_m=0
\]
及
\[
 S=\sum_m v_m A_N(m)\equiv-1\bmod p,\qquad
 |p\gamma-S|\le e^{-cp},\qquad \operatorname{den} S\ \text{的素因子均小于 }p/2,
\]
其中 \(c>0\) 为绝对常数。此版简化了[反射初值的构造](gamma_gregory_halfband_zh.md)。

## 初始值

令 \(j=\lfloor\log_2(p/3)\rfloor,\ b=2^j\)，取 \(T=e_{2a+2}-e_{a+1}-e_{2a}+e_a,\ a=\lfloor p/3\rfloor\)，
\[
 v^{(0)}=p\big((j+1)e_b-j e_{2b}-(1-j)bT\big).
\]
T 的质量和对数均为零，一次矩为一。初值已有上述三个线性条件，且高度至多为 p 的固定次幂，下标位于固定中段。对 \(p/2<r<p\) 的素数 r，由零一次矩得 \(v_r(S)\ge-1\)。这里 \(p\equiv3\bmod8\) 排除了 \(r=(p+1)/2\)。对 p 自身，由[素数长度公式](gamma_cm_gregoryprime_zh.md)有 \(S\equiv-1\bmod p\)，此结论仅需局部整性。

## 补上过渡区

取 \(\eta=10^{-5}\)。对 \(|r/p-2/3|<\eta\) 的素数 r，取 k 为距离 \(r/25\) 最近且 \(k\equiv-r\bmod4\) 的整数。令
\[
 a_1=5k,\quad a_2=(r+5k)/4,\quad a_3=k .
\]
有 \(a_1 a_2=a_3(r+a_1+a_2)\)，故
\[
 (1+r/a_1)(1+r/a_2)=1+r/a_3.
\]
设 \(D_m=e_{m+r}-e_m\)，则 \(W_r=D_{a_1}+D_{a_2}-D_{a_3}-rT\) 具有零质量、零对数和零一次矩。由[间隔 r 的差](gamma_gregory_halfband_zh.md)，\(r S(W_r)\equiv1\bmod r\)。全部下标落在 \([0.02p,0.98p]\) 内。依次修正此段的素数，每步乘数取已处理素数乘积的小于 r 的倍数。代价对数至多为 \((2\eta+o(1))p\)，小于余项熵界。

## 其余区间

用上一文按 \(\delta_r\) 排序的修正原样处理其余 r。过渡区已经整，保护乘积和上一文相同。每一步保持三个线性条件及模 p 剩余。因支撑熵严格大于该步乘数的指数，全部误差仍为指数小。

如果某次 S 已为整数，且 \(0<|p\gamma-S|<1/d\)，即可排除分母至多 d 的有理数。对无穷多 p 的无理性结论甚至无需预证非零，因为 \(\gamma=c/d\) 时一旦误差小于 \(1/d\) 将得到 \(pc=dS\)，迫使 \(p\mid d\)。目前还缺少对小于 \(p/2\) 的素数的处理。

## 固定质量的局限

若在同样的指数精度下对无穷多个 p 实现 \(S\in\mathbb Z\)，则不仅得到无理性，还得到无理性指数无穷大。事实上 \(\gcd(p,S)=1\)，而 \(|\gamma-S/p|\le e^{-cp}/p\)。这会强迫 \(\gamma\) 是 Liouville 数，远强于当前目标。

可把初始向量乘以 \(1\le k\le e^{\delta p}\)，其中 \(p\nmid k\)，\(\delta\) 低于初始支撑的熵下界。后续各步只须重选模 r 的修正系数，实误差仍指数小，且 \(S\equiv-k\bmod p\)。若最终实现全局整性，则必要条件为 \(\|k(\gamma+1/p)\|\le e^{-cp}/p\)。此时质量为 \(pk\)，无需固定素数分母的逼近。

## 再清除一段二倍数区间

对任意固定
\[
 \lambda>1/2-(\log 2-1/2)/3=0.4356176\ldots,\qquad\lambda<1/2,
\]
可将下界 \(p/2\) 改为 \(\lambda p\)，保留总质量 p。令
\[
 D=\prod_{p/2<r<p}r,\qquad M=\prod_{\lambda p<r<p/2}r^3,
\]
乘积仅取素数。选充分大的固定正整数 b，令 \(a=\lfloor p/(2b+1)\rfloor\)，取向量
\[
 V=\Delta_x^2(e_{(b+1)x}-e_{bx})\big|_{x=a}
\]
其中 \(\Delta_x f(x)=f(x+1)-f(x)\)。此向量质量、对数和一次矩均为零，二次矩为 \(2(2b+1)\)。故 \(DS(V)\) 在已处理的大素数处整。在每个 \(\lambda p<r<p/2\) 处，由[二次矩公式](gamma_cm_gregorybands_zh.md)，
\[
 r^3 S(V)\equiv -2(2b+1)/4\bmod r .
\]
在所取范围 \(2r\le N<3(r-1)\)，故当前 S 至多有三层 r 分母。可以唯一选取 \(0\le t<M\)，使 \(S+tDS(V)\) 在 M 的每个素因子处整。p 处的剩余不变。新系数的对数代价至多
\[
 (1/2+3(1/2-\lambda)+o(1))p .
\]
固定 b 充分大时此系数严格小于 \(H(b/(2b+1))\)，故实端误差仍指数小。
