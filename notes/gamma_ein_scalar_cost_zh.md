# 固定一次项的最小整数倍

设 \(100\sqrt k\le D\le k,\ U=e^{-x},\,Y=\operatorname{Ein}(x)\)。记 \(C(D,k)\) 为存在整系数总次数至多 \(D\) 的 \(B\)，使
\[
 C\,Y+B(x,U)=O(x^k)
\]
的最小正整数 \(C\)。则
\[
 \log C(D,k)=k\log(k/D)+O(k).
\]
这里仅控制倍数，未控制实现该倍数的全部多项式系数。

## 下界

在次数低于 \(k\) 的多项式 \(f(t)\) 上，Taylor 系数匹配等价于
\[
 C\int_0^1\frac{f(0)-f(t)}{t}\,dt+
 \sum_{i+j\le D}B_{ij}(-1)^i f^{(i)}(j)=0,\qquad
 B=\sum B_{ij}x^i U^j .
\]
由测试 \(f(t)=t^n\) 可直接核对。对 \(p\le (k-1)/D\) 取 \(a=\lfloor(k-1)/p\rfloor,\ f=(t^p-t)^a\)。由费马小定理及乘积求导，第二项每个求值均被 \(p^{a-D}\) 整除。第一项中积分绝对值为
\[
 \frac1{p-1}\mathrm B(a/(p-1),a+1)
 =\frac{(p-1)^a a!}{\prod_{j=0}^a(a+(p-1)j)} .
\]
分母的等差序列在每个模 \(p^l\) 上至少有 \(\lfloor a/p^l\rfloor\) 个零，故该积分的估值至多为零。于是
\(v_p(C)\ge \lfloor(k-1)/p\rfloor-D\)。
乘 \(\log p\) 求和即得下界。

## 上界

对每个素数分别将积分写成节点 \(0,\ldots,L_p-1\) 及其导数的有理线性组合，给节点分配总和 \(k\) 的均衡重数 \(r_j\)。取
\[
 L=\lceil4k/D\rceil,\quad L_p=\max(L,\min(p,\lceil\sqrt k\rceil)),\quad
 R_p=\lceil k/L_p\rceil.
\]
有 \(L_p+R_p\le D\)。具体地写 \(A(t)=\prod_j(t-j)^{r_j}\)，对 \(f/A\) 作部分分式分解，乘回 \(A\)。各基多项式 \(A/(t-j)^h\) 整系数，积分分母整除 \(\operatorname{lcm}(1,\dots,k)\)。故只须另计部分分式中导数系数的代价。

对 \(p\le L\)，展开其余节点的逆幂乘积，局部所需指数至多
\[
 R_p v_p((L-1)!)+R_p\lfloor\log_p L\rfloor+v_p(R_p!).
\]
第一项按素数加权求和为 \(k\log L+O(k)\)，后两项合计为 \(O(k)\)。对 \(p>L\)，节点模 \(p\) 两两不同，费用只来自阶乘 \((R_p-1)!\)，按[纯指数计算](gamma_ein_expcost_zh.md)总计 \(O(k)\)。

最后，所有可行整数倍构成 \(\mathbb Z\) 的非零理想。若某素数处的表示在乘 \(p^h\) 后局部整，则清去其余分母给出一个 \(p\) 进估值至多 \(h\) 的可行倍数。因此允许逐素数选择不同节点。以上合计给出上界。
