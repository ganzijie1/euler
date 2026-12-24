# 强抵消只能出现在稀疏区间

沿用[长度为次线性的区间](gamma_hp_small_windows_zh.md)中的 \(A,B,x,y,w\)，记 \(F_n=n!\)。权重上界和区间长度上界由预先给定的序列控制，分别为 \(F_n^{o(1)}\) 与 \(o(n)\)。固定 \(0<\epsilon<1\)，称一个下标可用，若有这样的组合满足
\[
 B\ne0,\qquad |A/B-\gamma|\le F_n^{-\epsilon}.
\]
以下推导不假设 \(\gamma\) 有理。对任意 \(0<\eta<\epsilon/2\)，充分大的可用下标 \(n\) 对应的区间
\[
 [(1+\eta)n,(1+\epsilon-\eta)n]
\]
中没有可用下标。因而可用下标集的自然密度为零。

## 转为同一个实数的有理逼近

记 \(D=B,\ E=x s_n+y n^2 s_{n-1}\)，其中 \(s_j\) 是[齐次递推的第二个解](gamma_ein_hp_gap_zh.md)。本节允许 \(D,E\) 共有因子。由[分母估计](gamma_hp_smooth_zh.md)及齐次递推的行列式，
\[
 |D|=F_n^{1+o(1)},\qquad
 \gcd(D,E)\mid F_n^2\gcd(x,y),\qquad
 \gcd(D,E)\le\gcd(D,F_n^2)\gcd(x,y)=F_n^{o(1)}.
\]
故 \(E/D\) 的既约分母为 \(F_n^{1+o(1)}\)。又由[尾项展开](gamma_ein_hp_gap_zh.md)，
\[
 A-\gamma B=e^{-1}(D G-E)+O(F_n^{o(1)}),\qquad G=e E_1(1).
\]
于是可用下标给出 \(|G-E/D|\le F_n^{-\epsilon+o(1)}\)。

## 行列式的整除性

若 \(m>n\) 也是可用下标，把第二组整数记作 \(D',E'\)。由递推的整系数，\((D',E')\) 属于由 \((q_n,s_n),n^2(q_{n-1},s_{n-1})\) 张成的整数格。故
\[
 F_n^2\mid DE'-D'E .
\]
若 \(1+\eta\le m/n\le1+\epsilon-\eta\)，两分数的既约分母在阶乘指数上相差至少 \(\eta-o(1)\)，所以行列式非零。但其绝对值至多
\[
 F_n^{1+m/n-\epsilon+o(1)}\le F_n^{2-\eta+o(1)},
\]
矛盾。

最后固定 \(0<\eta<\epsilon/4\)。在每个倍数为 \(1+\epsilon/2\) 的几何区间内，所有充分大的可用下标都落在最小可用下标的 \(1+\eta\) 倍以内。把这些区间从 \(N\) 向下求和，可用下标个数至多 \(O_\epsilon(\eta N+\log N)+O_{\epsilon,\eta}(1)\)。令 \(\eta\downarrow0\) 即得结论。

该论证允许相邻下标传递同一分数，也允许相隔足够远的不同分数。它尚未排除无穷稀疏子列。
