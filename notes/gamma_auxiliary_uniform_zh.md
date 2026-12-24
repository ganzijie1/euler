# 有限层上同时保留全部剩余类的权重

取 \(L_N=\operatorname{lcm}(1,\ldots,N)\)，\(M=L_N^2\)。沿用[有理乘积](gamma_auxiliary_product_zh.md)的 \(m_j=(-1)^{j-1}\binom Nj M/j\)，令 \(P_N=\prod_j\Gamma(1+j/M)^{m_j}\)。写 \(W_N(v)=\sum m_j\{vj/M\}\)。

每个 \(m_j\) 均被 \(L_N\) 整除，且 \(\sum_j m_j j/M=1\)。故对每个整数 \(v\) 都有
\[
 W_N(v)=v-\sum_j m_j\lfloor vj/M\rfloor\equiv v\pmod{L_N}.
\]
于是对所有 \(v\in\widehat{\mathbb Z}^\times\) 一致地，\(W_N(v)-W_N(1)\to v-1\) 于 \(\widehat{\mathbb Z}\)。同时 \(\log P_N+\gamma=\exp(-(2+o(1))N^2)\)。相邻乘积之商的投影权重趋向零，因而这两种极限可由剩余类区分。

## 相同格点上能否伪造这个权重

固定 \(C>0\)，令 \(u_j\in\mathbb Z,\ 1\le j\le N\)，\(\sum|u_j|\le e^{CN}\)。设它们满足
\(\sum u_j j^k=0\) 对 \(2\le k\le N\) 成立。写 \(s=\sum u_j j/M\)，\(U=\prod\Gamma(1+j/M)^{u_j}\)。则
\[
 \log U=-s\gamma+O\left(e^{CN}(N/M)^{N+1}\right).
\]
若 \(|\log U|<e^{-3N}\)，则充分大时 \(s=0\)，因为非零时 \(|s|\ge1/M\)。此时取 \(N<v<2N\) 的素数，有 \((v,M)=1\)，且 \(vj<M\) 对所有 \(j\) 成立，故权重差恰为零，与 \(v-1\) 模 \(L_N\) 不同。这一论证也适用于支撑 \(1\le j\le N^d\)，其中 \(d\ge1\) 固定。

若允许乘以 \(e^b\) 且 \(b\in\mathbb Q\) 固定，则小量要求变成 \(|b-s\gamma|<2e^{-3N}\)。一旦 \(\gamma\) 有理，取 \(s=1,b=\gamma\) 即满足全部条件。故仅靠 Gamma 的高阶消去和权重同余，还需要独立控制乘入有理指数因子后的实端距离。

## 可以在同一格点吸收指数因子

令 \(C_N=\prod_{j=1}^N(1+j/M)^{m_j}\)，则 \(C_N\) 是正有理数的 \(L_N\) 次幂。对每个固定整数 \(d\ge1\)，它在 \(\mathbb Q^\times/(\mathbb Q^\times)^d\) 的像最终为 1。同时
\[
 1-\log C_N=I_1,\qquad I_r=\int_0^1\frac1r\prod_{j=1}^N\frac{jt}{Mr+jt}\,dt.
\]
这是[有限差分公式](gamma_auxiliary_product_zh.md)中 \(r=1\) 的一项，也可对 \(\sum m_j\log(1+jt/M)\) 直接求导得到。因此实端 \(\log C_N\) 趋于 1，误差为 \(\exp(-(2+o(1))N^2)\)。

固定整数 \(0<a<b\)，令
\[
 V_N(a,b)=\prod_j\big[\Gamma(1+j/M)^{b-a}\Gamma(2+j/M)^a\big]^{m_j}.
\]
由 Gamma 递推它等于 \(P_N^b C_N^a\)。两种中心的小数部分一致，所以它的投影权重模 \(L_N\) 为 \(b(v-1)\)。又有
\[
 \log V_N(a,b)=a-b\gamma+(b-a)I_1+b\sum_{r\ge2}I_r .
\]
若 \(b\gamma=a\)，最后两项为正且总和渐近等于
\((b-a)N!/((N+1)M^N)\)。
因此证明无理性可以完全限于两个正整数中心的有理点 Gamma 乘积。任何只通过有限幂次 Kummer 类处理有理因子的办法，对 \(C_N\) 的实对数极限都缺少控制。
