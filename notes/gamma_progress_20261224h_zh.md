# 割线反射、整数正表示和矩同余的紧群

接续[对称幂与端点估计](gamma_progress_20261224g_zh.md)。以下是研究推导，仍未证明欧拉常数无理。

## 端点与正积分

固定对称幂的[高度下界](gamma_gregory_tensorbarrier_zh.md)限制了绝对割线积分。让次数增长时，[分块构造](gamma_gregory_tensordyadic_zh.md)的小解会丢失端点信息。[绕端点传播](gamma_gregory_tensorrotation_zh.md)解释了这一现象。

对 \(a=2\gamma-1,\ X(z)=2zV(1/z)-1,\ Z=zX\)，在割线下侧虚部严格正且无穷远消失的整数多项式 Q 可实现的 \(Q(T,T)=R(T)\) 恰由 \(R(a)>0,\ R'(a)\ge0\) 刻画。见[取整](gamma_gregory_lens_zh.md)、[单叶坐标与正密度](gamma_gregory_cutpositive_zh.md)、[导数零点](gamma_gregory_cutpolynomial_zh.md)。加入[反射坐标](gamma_gregory_reflection_zh.md)后仅需 \(R(a)>0\)。这个充分性证明需要事先知道符号。若 \(R(T)=(qT-p)^2\) 有 d 次表示，另有[解析延拓界](gamma_gregory_reflectrotation_zh.md) \(-\log|a-p/q|\ll d^4\)。

## 分母与同余

[反射正矩](gamma_gregory_fold_zh.md)给出 \(7-12\gamma>0\)，其前 N 项和最简分母对数至少 \(N\log N-O(N\log\log N)\)。整数权重若只用最后不到一半的部分和且有理部分为整数，绝对积分有指数下界。

[紧群](gamma_gregory_compact_zh.md)处理全部原始 Gregory 矩同余，得到有限范数下的特征标分类。精确格计算与后续整除界说明范数不大于 \(2^{36}\) 时只有整数常数。反向取整给出任意有理积分的整数多项式表示，积分范数不超过绝对值加 \(2^{-34}\)。能否无条件将这个附加项降至任意小，取决于无界范数范围内的分类。即使解决此分类，仍需判断 \(q/(1-t)\) 到闭子群的距离是否为零。
