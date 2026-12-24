# 小范数强制正比例的支撑

设 \(P=\sum_{j\in S}w_j x^j\)，其中 \(S\subseteq\{1,\ldots,N\}\) 为实际支撑。设 \(P(1)=B\ne0\)，对数和为零且 \(P^{(l)}(1)=0\ (1\le l<k)\)。令
\[
 D=\sum_{j\in S}(j+1),\qquad R=\max(2(N+1),2D/k).
\]
用[积分范数](gamma_cm_harmonicnorm_zh.md)，则
\[
 \|P\|\gg |B|\frac{k}{R}\log(eR/k).
\]
特别地，若 \(k\asymp\sqrt N\) 且 \(\|P\|\ll |B|\log N/N\)，则 \(D\gg N^2\)，所以 \(|S|\gg N\)。

## 由边界值控制 Taylor 系数

写 \(E=\|P\|\)。因积分核除以 x 后有正下界，\(\int_0^1 |P|dx\ll E\)。考虑
\[
 L(z)=\int_0^1 x^z P(x)dx=\sum_{j\in S}\frac{w_j}{z+j+1}.
\]
在右闭半平面有 \(|L|\ll E\)。在左闭半平面，函数
\[
 L(z)\prod_{j\in S}\frac{z+j+1}{z-j-1}
\]
的极点均被消去，边界模长不变，且在无穷远趋零，故由最大模原理亦有同样的上界。由 \(\log((1+u)/(1-u))\le3u\) 对 \(0\le u\le1/2\) 成立，得到
\[
 \max_{|z|=R}|L(z)|\ll E\exp(3D/R)\le E e^{3k/2}.
\]
Laurent 展开每一项系数给出
\[
 \left|\sum_j w_j(j+1)^l\right|\ll E R^{l+1}e^{3k/2}.
\]
对 \(l<k\) 左侧等于 \(|B|\)。令 \(f(t)=e^{-t}P(e^{-t})\)，取 \(\delta=k/(100R)\)。由指数级数和 \(k!\ge(k/e)^k\)，
\[
 |f(t)-B e^{-t}|\ll ER\, 4^{-k}(t/\delta)^k
 \qquad(0\le t\le\delta).
\]
具体地，低阶项恰好抵消，高阶用上述界及 \(|B|\ll ER e^{3k/2}\)，再用 \(e^{3/2}e/100<1/4\)。

## 对数消去

在 \(\int_0^\infty(B e^{-t}-P(e^{-t}))dt/t=0\) 中，近端 \(0<t<\delta\) 的绝对贡献至多 \(O(ER4^{-k}/k)+|B|\delta\)。在 \(t\ge\delta\) 上，P 项由 \(1-t/(e^t-1)\gg\min(t,1)\) 得绝对积分 \(O(E/\delta)\)，B 项在 \([\delta,1]\) 的绝对积分至少为 \(e^{-1}|B|\log(1/\delta)\)。因 \(k\le N\)，有 \(\delta\le1/200\)，吸收 \(|B|\delta\) 后即得下界。

在所列特别情形中，\(\log(eR/k)\gg\log N\)，故 \(R\gg kN\)，只能由 \(2D/k\) 达到所需量级。

## 清分母所需的精确指数阶

沿用[伸缩分母](gamma_cm_harmonicden_zh.md)的 \(Y\)，固定非零整数 B，且 \(k=p-1,\ \|P\|\ll_B\log N/N\)。则
\[
 \log\operatorname{den}(Y)\asymp_B Np^3\asymp p^5.
\]
上界由 \(\operatorname{lcm}(1,\ldots,Np^3)\) 得到。下面给出下界。

记 \(A(t)=\sum_{j\ge t}w_j\)。由 \(|S|\gg N\)，至少固定正比例的整数 \(1\le j\le N\) 有 \(A(j)\ne0\)，因为 \(w_j=A(j)-A(j+1)\)。故有固定 \(c>0\) 使 \(A\ne0\) 在 \([cN,N]\) 上的测度至少为 \(cN\)。定义
\[
 G(t)=\sum_{h\ge1} A(ht)/h,\qquad
 A(t)=\sum_{h\ge1}\mu(h)G(ht)/h
\]
其中 \(\mu\) 为 Möbius 函数，反演式由有限和直接得到。此区间只需 \(h\le1/c\)。因此 \(G\ne0\) 的集合测度为 \(\gg_c N\)，否则上面的反演式不允许 A 有这么大的非零集合。

该区间内的 G 是阶梯函数，跳点均属于 \(L^{-1}\mathbb Z\)，\(L=\operatorname{lcm}(1,\ldots,\lfloor1/c\rfloor)\)。至少 \(\gg_c N\) 个完整的长 \(1/L\) 的网格区间内 G 为非零常数。对落在每个区间乘 \(p^3\) 后的素数 \(\ell\)，有 \(\ell>Np^2,\ \ell^2>Np^3\)。调和数和中含有 \(\ell\) 分母的全部项合起来正是
\[
 \frac{p}{\ell}\sum_{j=1}^N w_j H_{\lfloor jp^3/\ell\rfloor}
 =\frac{p}{\ell}G(\ell/p^3).
\]
故只要 \(\ell\nmid LG(\ell/p^3)\)，它必留在 Y 的最简分母内。

与[前文](gamma_cm_harmonicden_zh.md)相同，\(\log|LG|\ll_c N\) 对每个非零常数段成立。由 [Guth–Maynard 推论 1.3](https://arxiv.org/pdf/2405.20552#page=2)，每个区间的素数对数和为 \((1+o(1))p^3/L\)，因为起点为 \(\asymp_c p^5\)，长度的幂指数 \(3/5>17/30\)。舍去整除 \(LG\) 的素数后每段仍贡献 \(\gg_c p^3\)，累加即证。
