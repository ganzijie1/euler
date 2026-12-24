# Binet 正余项逼近的典型既约分母为 (n!)² exp(o(n log n))

令 \(n\) 遍历 \([N,2N]\) 中的奇数，取 \(m=n-1\) 或任意预先固定的正整数 \(m\asymp N\)。对[正余项分数](gamma_pollaczek_prime_zh.md)有
\[
 \frac{\log\operatorname{den}R_{n,m}}{n\log n}\longrightarrow 2
 \quad\text{依自然密度}.
\]
即对任意固定正容差，超出容差的下标只有 \(o(N)\) 个。固定参数情形中的估计对所选 \(m\) 一致。

## 一致上界

置 \(D_j=\operatorname{lcm}(1,\ldots,j)\)。由下降阶乘展开 \(n! q_n\) 系数在 \(\tfrac12\mathbb Z\) 中，除差只除首一多项式。由 von Staudt–Clausen 定理，\(D_{2n}^2\) 可清除相关矩 \(B_{2s}/(2s)\) 的分母。故
\[
 \operatorname{den}R_{n,m}\mid
 4(n!)^2 D_{2n}^2 r_n(2m)^2.
\]
用生成函数在 \(z=1/2\) 处估计 \(0<r_n(2m)\le2^n3^{2m}\)，结合素数定理即得上界 \(2n\log n+O(N)\)。

## 补上小于平方根的素数

固定 \(0<\epsilon<1/8\)，考察
\(N^\epsilon<p<N^{1/2-\epsilon}\)。固定整数 \(a>2/\epsilon\)，则充分大时 \(p^2<n<p^a\)。沿用[Beta 公式](gamma_pollaczek_beta_zh.md)的
\[
 n=kp+r,\quad k=TH+v,\quad H=(p-1)/2,\quad c=m^2 .
\]
先排除固定参数情形中整除 \(m\) 的素数，所损失的权重 \(\sum(\log p)/p\) 至多 \(O(N^{-\epsilon}\log N)\)。对每个其余素数，除 \(o(N)\) 阶外，有
\[
 p\nmid m,\qquad B_r(c)\ne0 .
\]
事实上 \(r\le H\) 时用[反射笔记](gamma_pollaczek_reflection_zh.md)的两条对角线零点界或固定参数零点界，\(r>H\) 时先将 \(r\) 反射到 \(p-r\)。两端少数特殊余数直接舍去。

固定一个合格余数 \(r\)。此时 \(c\bmod p\) 已定。因 \(k\) 遍历长度约 \(N/p\) 的区间，排除 \(v\le a\) 或 \(2v+2a\ge p\) 只损失 \(O_a(N/p^2+1)\) 个 \(k\)。固定一个剩余 \(v\) 后，\(T\) 遍历长度约 \(N/p^2\) 的区间。此时 \(2k\equiv2v-T\bmod p\)，故条件 \((2k\bmod p)>2a\) 至多排除 \(2a+1\) 个模 \(p\) 的类。

最关键的是，Beta 公式中的和
\[
 W_0+W_1\frac{T+1}{2v+1}
 +W_2\frac{(T+1)(T+2)}{(2v+1)(2v+2)}
\]
为 \(T\) 的非零多项式。三个权重仅依赖 \(p,r,v,c\bmod p\)，且其和为 \(B_r(c)\ne0\)。三项使用的多项式次数各异，故至多再排除两个模 \(p\) 的类。只计奇数 \(n\) 时，可先在全区间估计坏下标个数。

总计每个素数排除 \(o(N)+O_a(N/p+p^2)=o(N)\) 阶，估计一致。其余阶数由 Beta 公式得到
\[
 v_p(\operatorname{den} R_{n,m})\ge
 2v_p(n!)+1+v_p(D)\ge2\lfloor n/p\rfloor+1 .
\]
原因为 \(q_n(-m^2)\) 在 \(p\) 处整。

## 合并

[大素数反射公式](gamma_pollaczek_reflection_zh.md)已经给出 \(N^{1/2+\epsilon}<p<N^{1-\epsilon}\) 的相同末项下界，每个素数也只有 \(o(N)\) 个例外，忽略整除固定参数的素数。两段总权重为 \((1-4\epsilon+o(1))\log N\)。按下标平均，损失权重为 \(o(\log N)\)，故除 \(o(N)\) 个下标外，保留下来的分母对数至少为
\[
 (2-8\epsilon-o(1))n\log N .
\]
按容差选取足够小的 \(\epsilon\)，与上界合并即可。

[实端误差](gamma_pollaczek_optimal_zh.md)的负对数仅为 \(\Theta(n)\)。因此对密度一的截断阶，精度与清分母成本之间存在一个 \(\log n\) 量级的倍数差距。这个结论没有解决孤立阶数，也没有证明 \(\gamma\) 的无理性。
