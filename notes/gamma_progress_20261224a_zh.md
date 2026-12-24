# 从局部 Frobenius 到单侧有理逼近

[局部计算](gamma_ein_dworkdirect_zh.md)给出唯一过收敛参数 \(\Gamma_p'(0)\)。[二进序列](gamma_ein_dworktwo_zh.md)加上[对数修正](gamma_ein_dworktwolog_zh.md)后，同一列有理数在实处趋于 \(-\gamma\)，在二进处趋于 \(2\Gamma_2'(0)\)。这两个极限没有已证的有理性传递关系。[分母](gamma_ein_dworktwoden_zh.md)与[振荡误差](gamma_ein_dworktwoosc_zh.md)把清分母后误差有界的可能例外限制到 \(m\le X\) 中至多 \(O(\log\log X)\) 个。

[Beta 平均](gamma_ein_dworkbeta_zh.md)消掉半整数阶乘，在 \(b=2^h\) 上组合两个尺度消去对数。[分母下界](gamma_ein_dworkbetaden_zh.md)和[共轭鞍点](gamma_ein_dworkbetaphase_zh.md)将尺度比 2 的可能例外限制到 \(h\le H\) 中至多 \(O(\log H)\) 个。[实鞍点](gamma_ein_dworkbetareal_zh.md)在固定尺度比 \(2^d,\ d\ge3\) 时排除一切充分大的下标。此处排除的是有界的清分母误差。

[数值检查](check_gamma_ein_dworkbetareal.py)用有理数精确计算 \(W_h\)，用高精度浮点数检查误差。\(6\le h\le12,\ d=3,4,5\) 共 21 例误差为正。\(h=12\) 时误差与渐近主项之比分别为 0.998061、0.996124、0.992303。以上工作尚未判定 \(\gamma\) 的无理性。
