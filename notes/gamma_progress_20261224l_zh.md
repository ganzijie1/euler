# 从两项换号到反射配对的整数线性式

接续[均值与相邻阶关系](gamma_progress_20261224k_zh.md)。以下是研究推导和有限检查，尚未证明欧拉常数无理。

## 误差和分母

[两项精确换号](gamma_gregory_sharpsign_zh.md)给出全部消去对数、质量一的非退化两项组合的符号，在 \(N=m+n-2\) 处换号，误差的最优指数为 \(H(1/3)\)。[前因子](gamma_gregory_frequency_zh.md)初稿漏掉 \(1-u\)，由球算术发现后已更正。两项族中段的[移动系数分母](gamma_gregory_varyingratio_zh.md)有 \(3/4\) 主项下界，全部两项的分母乘误差趋于无穷。[移动下标](gamma_gregory_movingden_zh.md)与[两组抵消同时出现](gamma_gregory_movingpair_zh.md)给出额外的分母限制。

## 连续阶数

[稀疏权重](gamma_gregory_sparsewindow_zh.md)在短区间内指数级抵消次数至多为带符号系数的变号次数。[单位根整除](gamma_gregory_rootwindow_zh.md)说明 D 个连续相等的截断迫使总权重被前 D 个正整数的最小公倍数整除。若总权重非零、对数消失、权重绝对余项总和有界，D 至多为 \((2+o(1))\sqrt N\)。若支撑在宽度 \(W\asymp\sqrt N\) 的中段，则 D 至多为 \((3.133759+o(1))\sqrt W\)。

## 反射

[显式双侧组合](gamma_gregory_mirror_zh.md)同时满足严格符号及连续两阶相等。另用有符号反射权重在 \(p=227,263,307,317\) 得到[整数线性式](gamma_gregory_mirrorint_zh.md)，满足 \(p\mid q,\ p^2\nmid q,\ B\equiv-q/p\bmod p\)。只要能对无穷多个 p 实现这些条件并使 \(q\gamma-B\to0\)，就能排除有理性。显式族未实现整性，整值样本未推广到无穷多阶。
