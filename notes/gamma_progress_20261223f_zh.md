# 欧拉常数研究进展｜局部留数与二次幂 Fejér 和

尚未证明 \(\gamma\) 无理。以下推导接续[同时逼近](gamma_progress_20261223e_zh.md)，仍需独立复核，没有作首创性判断。

## 局部生成函数

对奇素数，[调和数的归一化跳跃](gamma_mantissa_jump_zh.md)给出几乎处处的代数独立性，并由[轨道](gamma_mantissa_orbit_zh.md)和[线性微分关系](gamma_mantissa_differential_zh.md)推得局部半径的限制。[提取欧拉常数的组合](gamma_mantissa_gamma_zh.md)在复数处的主部含 \(\gamma\)，所有奇素数处却只能收敛到半径 \(1/2\)。[不同尺度生成函数的微分代数独立](gamma_mantissa_joint_zh.md)无法单独推出留数的算术性质。

给定 \(x>0\)，[任意素数处的判据](gamma_mantissa_allp_zh.md)把 \(x\) 有理等价地写成
\(\sum_m H_{\lfloor p^m x\rfloor}z^m\)
在 \(p\) 进闭单位圆盘上亚纯。对 \(x=\gamma\) 可用有理运算确定修正下标，另有[复端边界](gamma_mantissa_boundary_zh.md)及[二进版本](gamma_mantissa_binary_zh.md)。

以 [OpenAI 的 \(p\) 进对数预印本](https://raw.githubusercontent.com/openai/math/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/build/main.tex) 为前提，[单位根筛选](gamma_mantissa_cyclotomic_zh.md)给出有理斜率时的极点留数。由[两处共同分母](gamma_mantissa_rank_zh.md)，若 \(\gamma\) 有理，二进和三进两组留数中至少有一组包含 33219354 个在代数数上代数独立的数。仍缺能使这一推论产生矛盾的上界。[低秩素数同余](gamma_mantissa_test_zh.md)、[有限层](gamma_mantissa_finite_zh.md)和[三位判据](gamma_mantissa_three_zh.md)给出另一种等价表述。

## Fejér 和

取 [Karpukhina 的预印本](https://www.alphaxiv.org/abs/2612.dyadic-fejer-kernel-euler-constant.pdf#page=2) 中的 \(X=2^n,\ M=4(n+1)\)，
\[
 y_n=4X((n+1)H_{X-1}-nH_{2X-1}),\qquad
 S_n(y)=\sum_{h=1}^n\left|\frac1M\sum_{j=0}^{M-1}e^{2\pi i jhy}\right|^2.
\]
该文定理 1 对无理相位给出下极限至多 \(3/16\)。从[分行求和](gamma_fejer_rows_zh.md)、[相邻三层](gamma_fejer_doubling_zh.md)到[连续改变的分母](gamma_fejer_switch_zh.md)，这里推导出无理 \(\alpha\) 满足
\[
 \limsup n\min_{1\le q\le n}\|q2^n\alpha\|\ge7/17,\qquad
 \liminf S_n(2^{n+2}\alpha)<1/16.
\]
后一常数使用[区间核验](../check_gamma_fejer_switch.py)。因此 \(\gamma\) 无理等价于 \(S_n(y_n)<1/16\) 无穷多次。

[连分数](../check_gamma_fejer.py)和[取整和](../verify_gamma_fejer_count.py)在 \(128\le n\le10^6\) 都确认至少 499550 层满足更强的阈值，且每连续 21 层至少有一层满足。[有限区间证明](gamma_fejer_spacing_zh.md)还利用了以往的分母证书。仍需证明有无穷多个成功层，有限样本与有理假设相容。
