# 短区间的有理组合对欧拉常数的误差

沿用[两个分支的估计](gamma_hp_riccati_growing_zh.md)。存在绝对 \(\sigma>0\)，对于 \(0\le k\le n^\sigma\) 和整数 \(a_0,\ldots,a_k,z\)，每个绝对值不超过 \(\exp(n^\sigma)\)，置
\[
 B=\sum_{j=0}^k a_jq_{n+j},\qquad A=z+\sum_{j=0}^k a_jp_{n+j}.
\]
若 \(B\ne0\)，则一致地有
\[
 \log|A/B-\gamma|=-4\sqrt n+O(n^\sigma\log n).
\]
该类分数约分后的分母为 \((n!)^{1+o(1)}\)，所以把误差乘以既约分母后趋向无穷。

## 证明

取 \(0<\sigma<\min(\eta,1/2)\)。由二阶递推可写
\[
 B=xq_n+yn^2q_{n-1},\quad A=x p_n+y(n^2p_{n-1}+1)+w,
\]
其中 \(x,y\) 为整数，\(|x|+|y|+|w|\le e^{O(n^\sigma\log n)}\)，\(w\) 的分母整除 \(\prod_{j=1}^k(n+j)\)。这由每一步系数及常数增量只增加 \(O(\log n)\) 位得出。若 \(B\ne0\)，则 \(x,y\) 不同时为零。

对任意一支，线性因子 \(x+y(n+1)(2-R_n^\pm)\) 的绝对值介于 \(e^{-O(n^\sigma\log n)}\) 和 \(e^{O(n^\sigma\log n)}\) 之间。\(y=0\) 时显然，否则取分母 \((n+1)|y|\)，用前文结论。由正支得到
\[
 |B|=q_n\exp(O(n^\sigma\log n)).
\]
令 \(I_n=(q_nG-s_n)/n!\)。由[尾项公式](gamma_ein_hp_gap_zh.md)与负支，
\[
 A-\gamma B=e^{-1}n! I_n\big(x+y(n+1)(2-R_n^-)\big)
 +O\big(\exp(O(n^\sigma\log n))\big).
\]
第一项的绝对值为 \(n!\exp(-2\sqrt n+O(n^\sigma\log n))\)，压过余项。与分母比较即得。
若 \(A/B=a/b\) 为既约分数，取 \(\xi=(x,y),h=w\)，即由[仿射参数的分母估计](gamma_hp_affine_zh.md)得证。

## 长度为 \(o(n)\) 的区间

现在允许 \(k=o(n)\)，所有整数权重及常数项至多 \(F^{o(1)}\)，其中 \(F=n!\)。递推仍给出上面的 \(x,y,w\)，其有理高度至多 \(F^{o(1)}\)。若 \(B\ne0\)，则[实数处的分母估计](gamma_hp_smooth_zh.md)给出 \(|B|=F^{1+o(1)}\)。由[仿射参数估计](gamma_hp_affine_zh.md)中 \(g=F^{o(1)}\)，约分后分母也为 \(F^{1+o(1)}\)，这里不要求比值有界。

假如 \(\gamma\in\mathbb Q\)，那么
\[
 |A-\gamma B|=F^{1+o(1)} .
\]
事实上上界直接成立，若沿某子列小于 \(F^{1-\epsilon}\)，则
\[
 x(P(1)-\gamma Q(1))+y(V(1)-\gamma\theta Q(1))=A-\gamma B-w
\]
的右侧为分母 \(F^{o(1)}\) 的有理数，清分母后构成[加权下界](gamma_hp_half_weight_zh.md)所排除的关系，取 \(v=\max(1/2,1-\epsilon/2)\) 即可。

因此只要在这样的区间内无穷多次实现 \(|A/B-\gamma|\le F^{-\epsilon}\)，其中 \(\epsilon>0\) 固定，即可推出无理性。这一条件比直接要求误差小于既约分母的倒数弱。短区间中已知的 \(\exp(-4\sqrt n+O(n^\sigma\log n))\) 仍达不到这一条件。

