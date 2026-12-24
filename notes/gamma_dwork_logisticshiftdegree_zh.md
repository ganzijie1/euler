# 平移对数的有理组合需要多大的分母

设 \(D=\operatorname{lcm}(1,\ldots,2N+1)\)，\(b\ge 2N+2\)。对任意有限组 \(i\ge0\)，允许各自选择二次幂 \(M_i\ge4\)，以及正整数格点 \(n\le b\) 上的整数权重 \(W_{i,n}\)，要求 \(M_i(i+1/2)^2\le b\) 且
\[
 \sum_n W_{i,n}P(n)=D\mathcal B\left(P\left(M_i(i-X)(i+1+X)\right)\right),\quad\deg P\le N .
\]
这就是[对数求积](gamma_dwork_logisticlogs_zh.md)在各平移格点上的矩条件。令
\[
 C_i=\prod_n(n/M_i)^{W_{i,n}/(2D)},\quad C=\prod_i C_i^{r_i},\quad
 r_i\in\mathbb Q,\quad\sum_i r_i=1 .
\]
归一化使实对数中 \(-\gamma\) 的系数保持为 1。记 H 为各 \(r_i\) 的最小公分母，\(d=[\mathbb Q(C):\mathbb Q]\)。对每个 \(\sqrt b<p\le N+1\) 的素数，
\[
 p\mid d\qquad\text{或}\qquad p^{\lfloor N/(p-1)\rfloor}\mid H .
\]

事实上，\(2i+1\le\sqrt b<p\)，两根 \(i,-1-i\) 模 p 不同。因此[剩余类公式](gamma_dwork_logisticresidue_zh.md)中的两个相邻指示函数可以改成 \(1_{p\mid X-i}+1_{p\mid X+i+1}\)。平均取任意固定整数平移仍有相同估计，由二项式平移系数为整数得到。于是每个 \(A_{i,p}=\sum_n W_{i,n}v_p(n/M_i)\) 均满足
\[
 A_{i,p}\equiv 2D/p\pmod {p^{\lfloor N/(p-1)\rfloor}}.
\]
若 \(v_p(H)<\lfloor N/(p-1)\rfloor\)，则 \(\sum r_i A_{i,p}\) 是 p 单位。除以 \(2D\) 后赋值为 \(-1\)，故由[有理幂判据](gamma_dwork_logisticradical_zh.md)得出结论。

## 代价

当 \(b=o(N^2)\) 且 \(\log H=O(N)\) 时，必有 \(\log d=\Omega(N)\)。事实上，对任意固定 \(0<\delta<1\)，仅考虑 \(\delta N<p\le N\)，若 \(\log d=o(N)\)，去掉整除 d 的素数只损失 \(o_\delta(N)\)。其余素数迫使
\[
 \log H\ge N(\log(1/\delta)-1)-o_\delta(N)
\]
由素数定理及部分求和即得。让 \(\delta\) 足够小，矛盾。此论证也适用于任意子列。

更具体地，若 \(d\le N^A\) 且 \(b=o(N^2)\)，则
\[
 \log H\ge (1-o(1))N\log(N/\sqrt b).
\]
去掉整除 d 的素数仅损失 \(O_A(N\log N/\sqrt b)\)，取整损失 \(O(N)\)，主项由素数定理在 \([\sqrt b,N]\) 上部分求和得到。特别地，当 \(b\asymp N^{3/2}\)，下界为 \((1/4-o(1))N\log N\)。此结论只约束上述矩条件下的有理组合，未要求任何实精度。
