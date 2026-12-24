# 欧拉常数研究进展｜Gamma 导数、正多项式和矩阵谱

尚未证明 \(\gamma\) 无理。接续[差商行列式](gamma_progress_20261223j_zh.md)，本轮推导尚需独立复核。

## 采用 OpenAI 预印本的部分

[指数积分的有限层迭代](gamma_iterated_regular_zh.md)在取正则奇点子商时仍然失去非零指数字母的平移。[端点积分](gamma_iterated_endpoint_zh.md)保留 \(\gamma\)。采用奇数 ζ 预印本及[与对数联合独立性推导](gamma_dwork_mzv_zh.md)，[单点消元](gamma_iterated_rank_zh.md)和[两点联合论证](gamma_iterated_joint_zh.md)给出
\[
 \{\Gamma^{(n)}(1),\Gamma^{(n)}(1/2):n\ge0\}
\]
在代数数域上的线性关系空间维数至多一。因而在[正整数与正半整数](gamma_iterated_half_zh.md)上，二阶及以上导数合计至多一个代数值例外。若 \(\gamma\) 代数，唯一关系就是 \(\Gamma'(1)+\gamma=0\)。[素数尺度](gamma_iterated_primes_zh.md)与[全部有理尺度](gamma_iterated_scales_zh.md)给出进一步的秩判据。

## 无需预印本的部分

[整数阶乘基逼近](gamma_laguerre_lattice_zh.md)可以精确指定调和投影。[平方和限制](gamma_laguerre_squares_zh.md)排除一种保证正性的做法。通过两端系数取整和逆序分母修正，[正多项式存在条件](gamma_laguerre_cone_zh.md)可压到严格 Jensen 不等式。对 \(A-B\gamma>0\) 的整数数据，\(h=|A/B-\gamma|\to0\) 时，[最低次数](gamma_laguerre_degree_zh.md)有[渐近式](gamma_laguerre_sharp_zh.md) \(d(A,B)\sim2\pi^2 h^{-2}\)。

[行列式 3 判据](gamma_laguerre_pair_zh.md)需要无界分母的正多项式对。[固定次数上限下的密度](gamma_laguerre_density_zh.md)在无理情形为 \(1-\sqrt2\pi/5\)，有理情形为有理数。还没有独立确定密度。

[调和数 Hankel 矩阵](gamma_laguerre_pencil_zh.md)的正定区间宽度约为 \(2\pi/\sqrt n\)，可由整数递推检查。[负特征值个数](gamma_laguerre_inertia_zh.md)有一致渐近式。已修正取整检验的基底转换和矩阵递推的行列式因子，修正后通过 52 组同余检验与 3431 个主子式比较。
