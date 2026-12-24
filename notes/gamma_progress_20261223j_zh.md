# 欧拉常数研究进展｜调和数的乘法关系和差商行列式

尚未证明 \(\gamma\) 无理。接续[短区间调和和](gamma_progress_20261223i_zh.md)。以下是研究笔记中的推导，尚需独立复核。

## 识别目标

[补集的反例模型](gamma_interval_complement_zh.md)说明某些对称信息丢失了目标。[调和数与圆群特征](gamma_harmonic_character_zh.md)及[有限组乘法关系](gamma_harmonic_three_zh.md)把问题转为与整数倍 \(\gamma\) 有关的极限约束。对逆调和数的取整问题，[三个例外之间的间隔](gamma_inverse_gap_zh.md)、[交叉关系](gamma_inverse_cross_zh.md)和[埃尔米特矩阵](gamma_inverse_hermite_zh.md)限制了例外分布。

## 产生有理逼近

从[差商行列式](gamma_loewner_zh.md)出发，用[参数平移](gamma_loewner_shift_zh.md)使根趋近任意目标。正向平移需要付出[分母对数约为 \(2r\log r\)](gamma_loewner_height_zh.md)的代价。[负向平移](gamma_loewner_negative_zh.md)在中心附近导出六步递推，分母对数约为 \(r\)。在[第一处极点](gamma_loewner_resonance_zh.md)附近，能对任意固定实目标实现无穷多次误差 \(O(r^{-1/8}\log^4 r)\) 的逼近。

## 精度和频率

[三个下标的间隔](gamma_loewner_rare_zh.md)使用周期数无理性指数假设。[整数行列式方法](gamma_loewner_count_zh.md)无条件给出，对任意 \(\epsilon>0\)，取足够大的固定 \(B\)，在 \(N\le l/6\le2N\) 中误差至多 \(r^{-B}\) 的下标数为 \(O(N^\epsilon)\)。

[指数精度的间隔](gamma_loewner_expgap_zh.md)进一步给出，第一处极点附近的值最终互异，达到 \(\exp(-r+o(r))\) 精度的阶数在每个充分大的 \([X,2X]\) 中至多三个。对 \(\gamma\) 而言，若能使既约分母乘非零误差趋于零，就会证明无理性。目前只有数量上界，没有这类逼近存在的证明。
