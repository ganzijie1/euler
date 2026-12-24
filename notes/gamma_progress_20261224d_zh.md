# 移位矩阵与 Dwork 斜率的共同逼近

令 \(P_n\) 在节点 \(n,\ldots,2n-1\) 上作用为 \(f(x)\mapsto x f(x-1)\) 后插值。令 \(A_n=H_n-(\log P_n\,\mathbf1)_0\)。复端用主对数，p 端用 \(\log_p p=0\) 的分支。对每个固定素数 p、\(n=p^h\)，[同一表达式](gamma_ein_shift_allp_zh.md)
\[
 \frac{A_n-p A_{pn}}{p-1}
\]
复端趋于 \(-\gamma\)，p 端趋于 \(p\Gamma'_p(0)/(p-1)\)。与[指数积分](gamma_ein_dworkdirect_zh.md)的两端斜率相符。[计算](check_gamma_ein_shift_allp.py)在五个素数上核验最高测试层到模 \(p^5\)。[二进归一化](gamma_ein_shift_two_zh.md)和[一阶抵消](gamma_ein_shift_morita_zh.md)给出了二进推导。

[独立周期组的平移](gamma_ein_shift_infinite_zh.md)可以在所有后续分裂域上保留全部偶二进向量。[素数幂序列](gamma_ein_shift_powerorbit_zh.md)也有同样性质。因此各层有足够的算术轨道，但[平移函数发散](gamma_ein_shift_escape_zh.md)。这阻止直接传递有限阶段的轨道判据。[固定旧坐标](gamma_ein_shift_pin_zh.md)可改变算术极限而保持实极限。

[复矩阵幂](gamma_ein_shift_mellin_zh.md)给出 \(1/\Gamma(1-z)\) 的几何逼近。[缩放 p 进解析族](gamma_ein_shift_pfamily_zh.md)收敛，且归一化层差给出同一斜率。[行列式](gamma_ein_shift_detfamily_zh.md)通过平移起点恢复 Morita 对数导数。[双向整数窗口](gamma_ein_shift_samples_zh.md)上的精确有理值可用来做[双向插值](gamma_ein_shift_twosided_zh.md)，实误差为 \(\exp(-\sqrt{m/2}+O(\log m))\) 量级的上界，二进误差赋值至少 \(m/2-O(\log m)\)，但分母对数下界为 \((3/8-o(1))m\log m\)。这些研究推导未判定欧拉常数无理性。
