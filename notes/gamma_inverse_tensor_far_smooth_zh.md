# 二次区间内很小的齐次解

固定 \(0<\alpha\le1\)，正整数 \(r\) 和非负整数 \(s\)。令 \(L=\log d,\ R=\sqrt{L\log L}\)。存在位于 \([d^2,2d^2]\) 内、长度至多 \(d^{1+\alpha}\) 的一个区间和非零整数权重 \(w_i\)，支撑在该区间，满足
\[
 \sum w_i i^{-h}=0\ (1\le h\le d),\quad
 \sum w_i i^j F(v(i))=\sum w_i i^j H_i=0
 \quad(0\le j\le s,\ \deg F\le r),
\]
\[
 \log \sum |w_i|\le d^{1-\alpha}\exp(O_{s,r}(R)).
\]
这里 \(v(i)\) 收集各素数的赋值。在 \(\alpha=1\) 时，权重的对数为 \(d^{o(1)}\) 以内。对比[线性长度下界](gamma_inverse_tensor_far_lower_zh.md)，长度只改变一个任意小的固定幂次就足以使最小高度的对数降为 \(o(d)\)。

## 节点

取 \(k=\lfloor\sqrt{L/\log L}\rfloor\)，\(Y=d^{2/k}\)。从所有不超过 \(Y\) 的奇素数中任选 \(k\) 个，乘积 \(m\le d^2\)。选唯一非负整数 \(a\) 使 \(d^2\le 2^a m<2d^2\)。所得整数互异。由素数计数的初等下界及 \(\binom nk\ge(n/k)^k\)，总数至少为
\[
 (cY/(k\log Y))^k=d^2\exp(-O(R)).
\]
把大区间均分成 \(\lceil d^{1-\alpha}\rceil\) 段，必有一段包含 \(N\ge d^{1+\alpha}\exp(-O(R))\) 个节点。全部节点都整除
\[
 D=2^{\lfloor\log_2(2d^2)\rfloor}\prod_{2<p\le Y}p,\qquad
 \log D\le\exp(O(R)).
\]

## 计数

设各节点的系数在整数 \(0,\ldots,H\) 中选。每行乘适当分母后输出为整数。前 \(d\) 行各乘 \(D^h\)，全部输出可能数的对数至多
\[
 d\log(3NH)+d(d+1)\log D/2 .
\]
形式矩只需取 \(O_{s,r}((Y+2)^r)\) 个单项式行，每行最大系数为 \(d^{O_{r,s}(1)}\)。调和数行乘 \(\operatorname{lcm}(1,\ldots,2d^2)\)，每行最大系数对数为 \(O_s(d^2\log d)\)。因此全部输出可能数的对数至多
\[
 (d+e^{O_{s,r}(R)})\log(H+1)+d^2 e^{O_{s,r}(R)}.
\]
取 \(H=\lceil\exp(d^{1-\alpha}e^{C R})\rceil\)，常数足够大，则该界严格小于 \(N\log(H+1)\)。相同输出下两个不同向量之差即为所求。

## 所能说明的范围

这些解的总质量为零。以 \(\rho(t)=2/[t(e^{2\pi t}-1)]\)，Binet 核的绝对积分至多 \(d^{-d}e^{O(d)}\)，由倒数矩余项直接得出，有向积分则精确为零。因此在二次区间内，极小权重、极小绝对积分和有限多个零有向积分可以同时成立。增加总质量为 1 的条件会使这个计数论证失效。
