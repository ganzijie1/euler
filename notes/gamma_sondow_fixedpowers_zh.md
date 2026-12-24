# 固定多项式的连续幂必引入新素数对数

令 \(F(x,y)\in\mathbb Q[x,y]\)，\(F(1,1)=0\)，记其[逐下标对数多项式](gamma_sondow_massbarrier_zh.md)为 \(0\ne W(t)\in t\mathbb Q[t]\)。给定非常数多项式 \(B(t)\in\mathbb Q[t]\)，令 \(d=\deg B,\ e=\deg W\)。考虑分子
\[
 F_n(x,y)=F(x,y) B(xy)^n .
\]
对每个充分大的素数 \(p\) 和每个满足 \(e+d(m+p-1)<p^2\) 的整数 \(m\ge0\)，在连续 \(p\) 个指数 \(m\le n<m+p\) 中，至少一次出现非零的 \(\log p\) 系数。这里没有关于高度和消失阶的假设。

## 单位根上的取值

由纤维积分，\(F_n\) 的对数多项式是 \(WB^n\)。在规定范围内，所有下标都小于 \(p^2\)，所以 \(\log p\) 的系数正好为
\[
 a_p(n)=\frac1p\sum_{\xi^p=1}W(\xi)B(\xi)^n.
\]
若 \(p>d^2+d+2\)，这些 \(B(\xi)\) 两两不同。首先 \(B(\zeta)\ne B(1),0\) 对任意本原 \(p\) 次单位根成立，因为 \(\Phi_p\) 次数为 \(p-1\)。若 \(B(\zeta)=B(\zeta^k)\)，在 \(X^p-1\) 下约化 \(B(X)-B(X^k)\)，余式为 \(\Phi_p\) 的常数倍，在一处取值零，故恒等于零。于是 \(B\) 的非零正指数集合 \(S\subset[1,d]\) 在乘 \(k\bmod p\) 下不变。设 \(r=\min S,\ s=kr\bmod p\in S\)。对 \(j\in S\) 记 \(j'=kj\bmod p\in S\)，则 \(rj'\equiv sj\bmod p\)。两边都小于 \(p\)，故 \(j'=sj/r\)。取 \(j=d\) 得 \(s\le r\)，从而 \(s=r\)，\(k=1\bmod p\)。

若连续 \(p\) 项都为零，范德蒙德矩阵可逆，推出全部 \(W(\xi)B(\xi)^m=0\)。对本原根有 \(W(\xi)\ne0\)，因 \(e<p-1\)，得矛盾。若 \(B(1)=0,m=0\)，这里依照多项式恒等式规定 \(B(1)^0=1\)。

## 连续窗口

对固定 \(c>\sqrt d\)，令 \(L=\lceil c\sqrt m\rceil\)。在 \([m,m+L)\) 上，对每个满足
\[
 \sqrt{e+d(m+L)}<p\le L
\]
的素数都至少出现一次非零系数。故此窗口涉及的素数个数至少为
\[
 (2(c-\sqrt d)+o(1))\sqrt m/\log m .
\]
同一结论也适用于固定步长的等差子列，因可把起始幂吸收入 \(F\)，把步长吸收入 \(B\)。

## 前 \(N\) 项的秩

令 \(S\subset\mathbb Z/d\mathbb Z\) 为所有幂 \(WB^n\) 的非零系数下标模 \(d\) 的并集。对每个可逆剩余类 \(a\bmod d\)，定义
\[
 g_a=\min\{j\ge1: ja\bmod d\in S\}.
\]
于是 \(1\le g_a\le d\)。当 \(d=1\) 时只有一个剩余类，取 \(g_a=1\)。设 \(L_n\) 为逐素数对数和，则
\[
 \dim_{\mathbb Q}\langle L_0,\ldots,L_N\rangle
 \sim \frac{N}{\log N}\frac{d}{\varphi(d)}
 \sum_{a\in(\mathbb Z/d\mathbb Z)^\times}\frac1{g_a}.
\]
同一渐近式适用于积分 \(I(F_0),\ldots,I(F_N)\) 的有理秩。因为加上 \(1,\gamma\) 后两个张成空间相同，维数之差不超过二。这里 \(\varphi(d)\) 表示欧拉函数。

### 首次出现

对素数 \(p\equiv a\bmod d\)，所有 \(jp,\ 1\le j<g_a\) 的系数恒零。写反向多项式 \(\widehat W=X^eW(1/X),\ \widehat B=X^dB(1/X)\)。对每个固定的 \(r\ge0\)，
\[
 [t^{e+dn-r}]WB^n=\widehat B(0)^n P_r(n),\qquad
 P_r(n)=[X^r]\widehat W\left(1+\frac{\widehat B-\widehat B(0)}{\widehat B(0)}\right)^n
\]
其中 \(P_r\) 是次数至多 \(r\) 的有理多项式，由有限的二项式展开即得。取使 \(e-r\equiv g_a a\bmod d,\ P_r\not\equiv0\) 的最小 \(r=r_a\)。存在性来自 \(S\) 的定义。对充分大的 \(p\)，该素数首次出现于
\[
 n_p=(g_a p-e+r_a)/d.
\]
确实，此时只有倍数 \(g_ap\) 可能贡献，且 \(P_{r_a}(n_p)\ne0\)。更早的幂次若次数足够，则相应 \(r\) 小于 \(r_a\)，系数为零。由等差数列素数定理，计数 \(n_p\le N\) 就得到秩的渐近上界。

### 首次位置重合

同一剩余类内的首次位置互异。对于不同的 \(a,b\)，重合要求 \(g_ap+r_a=g_bq+r_b\)。若 \(r_a=r_b\)，对充分大的素数必须 \(p=q\)，不可能。若 \(r_a\ne r_b\)，固定任意有限素数集合 \(\mathcal P\)，避开 \(dg_ag_b(r_a-r_b)\) 的素因子。除去有限个 \(q\)，对每个 \(\ell\in\mathcal P\)，素数 \(p\) 在模 \(\ell\) 的单位类里至少还要避开 \(g_ap\equiv r_b-r_a\) 这一类。由中国剩余定理及固定模数的等差数列素数定理，重合比例的上极限至多
\[
 \prod_{\ell\in\mathcal P}(1-1/(\ell-1)).
\]
逐步扩大集合使上界趋于零。因此可在损失 \(o(N/\log N)\) 个素数的情况下保留互异的首次位置。按位置排序所得子矩阵为对角非零的三角矩阵。不同素数的对数有理线性独立，故得到匹配的下界。

### 进一步的限制

因 \(1\le g_a\le d\)，主项常数至少一。若 \(B(t)=t(1-t)\)，则任意非零 \(W\) 都使 \(S\) 覆盖模二的两个类，常数为二。若 \(B(t)=t^d,\ W=t^d\)，则逐项只有 \(\log(d(n+1))\)，常数为一。

任何满足固定阶有理函数系数线性递推的数列，其全部值张成有限维有理空间，因最高阶系数仅有有限个零点。因此上述积分序列不满足这样的递推，任意固定步长子列也一样。该论证排除了用有限个固定常数的有理线性组合同时表示整列积分。它并不限制以非线性运算生成的域，也不排除随 \(n\) 改变基本分子的构造。

## 加入 Schanuel 定理后的超越次数

若采用 [OpenAI 的 Schanuel 预印本主定理](https://mathcommunity.github.io/oai-math-revised/papers/Schanuels-conjecture-December-11-2026/)，还能把上述渐近式中的有理秩换为
\[
 \operatorname{trdeg}_{\mathbb Q}\mathbb Q(I(F_0),\ldots,I(F_N)).
\]
事实上在 \(L_0,\ldots,L_N\) 中取一组有理线性基，它们的指数都是正代数数，因此按 Schanuel 定理，这组基代数独立。两边的域各自添加一个 \(\gamma\) 后相同，故积分的超越次数与上述秩之差至多一。特别地，不存在一个有限超越次数的域包含全部积分值。这也排除取值于固定有限生成域的线性递推，以及能以有限初值逐步通过域运算和取代数根得到后继项的递推。

该结论对 \(\gamma\) 有理或无理都成立。它测出的是素数对数带来的独立性，不能从这个渐近主项中判定 \(\gamma\)。
