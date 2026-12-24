# 同时保持张量指数因子时的整数高度

给定整数 \(d\ge1\)，令 \(Q,P_1,\ldots,P_d\in\mathbb Z[x]\)，\(Q(0)\ne0\)，
\[
 Q e^{jx}-P_j=O(x^{N+1}),\qquad 1\le j\le d .
\]
记 \(m=\lfloor N/(d+1)\rfloor\)，\(L=\operatorname{lcm}(1,\ldots,d)\)。则
\[
 \frac{N!}{m!}\mid L^{N+1} Q(0).
\]
还可做到 \(Q(0)=N!/m!\)，全部多项式的系数绝对值不超过 \(e^d N!/m!\)。所以固定 d 时最小对数高度为 \(\frac{d}{d+1}N\log N+O_d(N)\)。\(d=1\) 时恢复[水平换基](gamma_ein_horizontal_zh.md)的整除。

## 下界

分配 \(N+1\) 个重数到 \(0,\ldots,d\)，每个 \(r_j\) 为平均值的上取整或下取整。对
\[
 R(x)=\sum_{j:r_j>0}\operatorname{Res}_{t=j}
 \frac{e^{tx}}{\prod_i(t-i)^{r_i}}\,dt
 =\sum_{j=0}^d B_j(x)e^{jx}
\]
在无穷远逐系数计算得 \(R(x)=x^N/N!+O(x^{N+1})\)。每个 \(B_j\) 的次数至多 \(r_j-1\le m\)（零多项式包含在内）。在 j 处展开，其各项除去 \(1/k!\) 后只有整数差 \(j-i\) 的分母，幂次总和至多 N。因此 \(m!L^N B_j\) 均为整数多项式。令 \(P_0=Q\)，计算 \(m!L^N\sum B_jP_j\) 的 N 次系数即得更强的 \(N!/m!\mid L^N Q(0)\)。

## 上界

均分 N 成 \(d+1\) 个整数 \(s_j\)，令 \(F(t)=\prod_j(t-j)^{s_j}\)，
\[
 P_j(x)=\sum_{k=0}^N F^{(k)}(j)x^{N-k}/m!,\qquad Q=P_0.
\]
低于 m 阶的导数均为零，其他导数含因子 \(k!\)。分部积分给出
\[
 Q e^{jx}-P_j=\frac{x^{N+1}}{m!}\int_0^j e^{(j-t)x} F(t)\,dt.
\]
同时 \(|F^{(k)}(j)|\le k!\binom Nk d^{N-k}\)，得到系数界。

在指数积分系统的 d 次张量中有权 \(0,\ldots,d\) 的指数因子。此处要求所有这些指数的截断都以同一个 Q 表示。若只需原系统中的一个有理方向，不能自行附加这组共同分母条件。
