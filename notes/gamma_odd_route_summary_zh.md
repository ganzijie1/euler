# 欧拉常数无理性研究进度

尚未证明 \(\gamma\) 无理。以下区分计算可复核的有限结论、研究笔记中的推导和仍待解决的步骤。推导未经独立审稿，没有对首创性作判断。

## 一次前缀非负的整数证书

记 \(f_n=H_n-1/(2n)\)。若整数权重的各部分和非负、总和 \(s>0\)、\(\prod n^{w_n}=1\) 且 \(a=\sum w_nf_n\) 为整数，则
\[
 0<s\gamma-a<\tfrac1{12}\sum w_n/n^2 .
\]
[权重实例](gamma_bernoulli_pos100.json)及[纯有理数核验](check_gamma_bernoulli_pos100.py)给出 \(0<26\gamma-15<0.00761044\)。

[线性修正](gamma_bernoulli_linearprefix_zh.md)和[端点控制](gamma_bernoulli_optimalband_zh.md)给出从已有正间距构造整数列的推导。若预先有 \(1\le s(s\gamma-a)\le4\) 且 \(s\) 无界，可得到倒平方和趋零。仍须无条件证明能找到倒平方和趋零的证书。

## 可复核的整数列

[定阈值判据](gamma_bernoulli_oddsparsecoset_zh.md)要求整数权重的乘积为 3，调和项为整数，高度不超过 \(N^8\)，支撑大小为 \(O(N/\log N)\)，并且 \(Q(w)\le1\)。若 \(\gamma\) 有理，则最终每个可行列都有 \(Q(w)\gg_\gamma N^2/\log^2 N\)。若无理，则沿某子列可以达到 \(Q(w)\ll1/\log N\)。已有[19 组权重](gamma_bernoulli_oddsparsecoset.json)通过[独立整数复核](check_gamma_bernoulli_oddsparsecoset.py)。还需无条件证明这样的窗口无穷多。

## 有限分母

若 \(\gamma=u/v,\ v>0\)，[一千万位检验](gamma_ten_million_bound_zh.md)给出 \(v\ge2^{33\,219\,381}\)。Arb 区间和整数贝塞尔级数两路都通过了最终的整数检验。任意有限的下界都与某个更大分母相容。

## 从关系保持出发

对二维指数动机的矩阵 \(\left(\begin{smallmatrix}1&\gamma\\0&2\pi i\end{smallmatrix}\right)\)，若有一次非零平移能保留数值处的有理线性关系，则 \(v\gamma-u=0\) 立刻矛盾。[普通周期与指数周期的适用范围](gamma_openai_period_scope_zh.md)解释了缺失的比较定理。

我检验了把这种平移写成受范数控制的线性映射的办法。[一阶](gamma_bernoulli_oddalltransport_zh.md)在固定全部对数时，非零平移恰有 \(N^2\) 量级的代价。[所有张量阶](gamma_bernoulli_oddtensor_zh.md)若都满足这一增长界，非平凡变化等价于 \(\gamma\) 在奇素数对数生成的域上超越。因而这一步仍需要独立的算术输入。

## 从有理逼近出发

[乘积权重](gamma_bernoulli_oddsquare_zh.md)能精确消去对数，但[分母下界](gamma_bernoulli_oddsquareden_zh.md)排除了直接清分母的办法。[按总阶截断](gamma_bernoulli_oddtriangle_zh.md)得到
\[
 16^n\gamma-A'_n\sim C\frac{\log n}{n}(16/729)^n,\qquad C>0,\quad A'_n\in\mathbb Q .
\]
若能在无穷多个 \(n\) 上证明 \(\operatorname{den}(A'_n)(16/729)^n\log(n)/n\to0\)，则得到无理性。目前精确计算的分母很大，[两阶下界](gamma_bernoulli_oddpairden_zh.md)限制了小分母出现的频率。

## 从有理矩阵出发

[二元型](gamma_bernoulli_oddbinary_zh.md)可用有理数运算构造，满足
\[
 T_N(s,a)\asymp(s\gamma-a)^2+s^2(\log N/N^2)^2 .
\]
[有限矩取整](gamma_bernoulli_oddfixedjet_zh.md)和[二进同余](gamma_bernoulli_oddjetclass_zh.md)处理了实数与整数权重之间的差距。证明这些二元型的最短原始整数方向不会最终固定，即可推出无理性。有限样本只验证了有限次换向。

## 两个对数能提供什么

对指定乘积 \(3^t5^u\) 且质量与调和项为整数的实权重，记最小值为 \(D_N(t,u)\)。令 \(b_N\) 为二元型的非零整数最小值。使用 OpenAI 的曲线周期子空间定理控制两个对数后，[四分之一阈值](gamma_bernoulli_oddquarter_zh.md)给出等价条件
\[
 \gamma\notin\mathbb Q\iff
 \text{无穷多个 }N\text{ 满足 }
 4b_N\max_{1\le t,u\le N^{3/5}}D_N(t,u)>\det T_N.
\]
十个窗口都通过了有限检验。证明无理方向时，均匀分布依赖二元型在某子列上不退化。若无条件沿用该步骤，会循环论证。

[对照序列](gamma_bernoulli_oddcontrol_zh.md)说明，即使保留全部奇分母数据、完整幂次渐近展开及任意有限批检验，也能构造最终不越界的序列。补入相邻差的精确分母约束后，扰动最终只能是有理常数。这个结论限制了扰动，但没有排除原极限为有理数。事实上对任意固定 \(v\)，[完整分母格](gamma_bernoulli_oddfullgrid_zh.md)在所有充分大窗口都包含 \(1/v\)，所以仅检验调和投影能否取到该值也不能排除固定分母。仍缺对实现该值所需范数的独立估计。
