# 去掉相邻权重的紧区间限制

存在绝对常数 \(c>0\)，使得 \(m=2^k\) 充分大、\(1<a<e\) 有理且 \(H(a)\le H=\exp(c\sqrt k)\) 时，对所有 \(L\) 都有
\[
 |R_L(1-aX)-\gamma|\gg k e^{-m}/m .
\]
沿用[有理权重通式](gamma_floor_ein_project_roots_zh.md)。记 \(d=a-1\)，则 \(d\ge1/H\)，\(e-a\gg H^{-3}\)，后者可由 \(e\) 的无理性指数 2 得到（也可用 [Fischler–Rivoal 的定理](https://arxiv.org/abs/2312.12043)）。下文的 \(O(1)\) 次幂均有绝对常数。

## 端点附近

记 \(J=L+1,\ \lambda=J/m\)。比值的正分母为 \(dS_L+a w_J\)，误差分子为
\[
 d A+W,\quad W=a t_J w_J-d T_J,\qquad A\sim(1+k/2)/m.
\]
当 \(J\le m+10k\) 时，[中心条带](gamma_floor_ein_project_finite_zh.md)的负项仍支配，因为 \(Hk^2/\sqrt m\to0\)。当 \(J\le m-10k\) 时误差分子绝对值至少为 \(d\gamma\)，足够。若 \(m+10k<J\le m+m/(100H)\)，则前 \(\lceil20H\rceil\) 个尾项内 \(w_{J+i}/w_J\ge1/2,\ t_{J+i}/t_J\ge1/2\)。前者由乘积式，后者由 \(t_j=\log(j/m)+O(4k/j)\) 及 \(J>m+10k\) 得到（用[有符号展开](gamma_floor_ein_project_signed_zh.md)可把常数 4 改为 2）。故 \(d T_J\ge5t_J w_J\)，此处 \(w_J\) 指数大。若 \(\lambda\ge4\)，则 \(T_J/(t_J w_J)\le4/3+o(1)\)，由 \(w_{J+i}/w_J\le4^{-i}\) 和 \(t_{J+i}/t_J\le1+O((k+i)/J)\) 得到。于是 \(W>0\)，且 \(w_J=o(de^m)\)。

## 中间区域

在 \(1+1/(100H)\le\lambda\le4\) 上，有
\[
 W/w_J=\log\lambda\cdot(\lambda-a)/(\lambda-1)+O(kH^{O(1)}/m).
\]
这是简单根展开的一阶截断。保留到 \(1/J\) 项后余项为 \(O(kH^{O(1)}/m^2)\)。为看出一致性，取 \(x=1/\lambda\)，在求和中使用
\[
 \prod_{l=1}^i(1+l/J)^{-1}=1-\frac{i(i+1)}{2J}
 +O((i+1)^4/J^2).
\]
当 \(i^2>J\) 时该界仍成立。对数项的二阶余项也可以直接用 \(O(i^2/J^2)\) 控制。各个固定次幂加权和 \(\sum_{i\ge0}(i+1)^s x^i\) 至多为 \(O_s(H^{s+1})\)。

若 \(\lambda\ge(e+a)/2\)，则 \(W>0\)。整个中间区域有 \(w_J=o(de^m)\)，由 Stirling 公式与 \(m/H^2\gg\log m\) 得到。因此只需排除 \(\lambda<(e+a)/2\) 且 \(|d A+W|<d A/2\)。此时 \(\log w_J\gg m/H^3\)，上述展开迫使 \(|J-am|\le kH^{O(1)}\)。在根处展开一次并记 \(s=J-am,\ \sigma=(-1)^J\)，得
\[
 (s+a/(a-1))\log a=1-\sigma k(a-1)/(a+1)+O(k^2H^{O(1)}/m).
\]

## 唯一可能的同时为零

式中对数的系数与右侧主项都是有理数，高度至多 \(k^{O(1)}H^{O(1)}\)。若只有一个为零，下界 \(a-1\ge1/H\) 与有理数分母界已给出矛盾。若均非零，使用[紧区间论证](gamma_floor_ein_project_roots_zh.md)所引的 Waldschmidt 定理 4.2。当前 \(0<\log a<1\)，该定理允许一致取 \(\log A=O(1+\log H)\)、\(\log B=O(\log k+\log H)\)。取 \(c\) 足够小仍得矛盾。

若二者均零，则 \(\sigma=1,\ a=(k+1)/(k-1)\)，并且
\[
 J=2^k+2^{k+1}/(k-1)-(k+1)/2.
\]
由整数性 \(k-1\mid2^{k+2}\)，所以 \(k-1=2^t\)，其中 \(t\ge2\) 对充分大 \(k\) 成立。但这时 \(J\) 为奇数，与 \(\sigma=1\) 矛盾。

这就得到所述一致下界。前文的分母论证同样适用，因而这一范围的有理权重不能给出分母乘非零误差趋零的证明。
