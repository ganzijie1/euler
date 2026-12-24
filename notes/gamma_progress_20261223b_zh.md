# 欧拉常数研究进展｜同一组有理数的双端消项与整数关系

目前尚未证明欧拉常数无理。以下是接续[上一轮记录](gamma_progress_20261223_zh.md)的研究草稿，未作首创性判断，仍需独立审阅。

## 从对数的比较到有理数取样

[区间取样](gamma_toeplitz_affine_zh.md)同时出现欧拉常数与分圆对数。[同次关系](gamma_toeplitz_affine_tensor_zh.md)在假定 \(\gamma\) 为非零代数数时也可能保留。加入常数坐标后，所需比较已经包含强算术结论。[分圆对数修正](gamma_toeplitz_cyclotomic_zh.md)及[逐位展开](gamma_toeplitz_digit_log_zh.md)给出另一种局部模型，导出[实数极限](gamma_toeplitz_digit_real_zh.md)与[多素数消项](gamma_toeplitz_manyprimes_zh.md)。

对固定素数 \(p\ge5\)，[互反多项式](gamma_toeplitz_reciprocal_zh.md)同时消去两个展开各自的前 \(k\) 项。当 \(k+1\) 为 \(p(p-1)\) 的倍数，所构造的有理数 \(x=A(k,3k+2)\) 满足
\[
 -\log_p|x-\gamma|=3k^2+O_p(k\log k),\qquad
 v_p(x)=3k^2+O_p(k),\qquad
 \log\operatorname{den}x\sim p^{3k+2}.
\]
[七组精确核算](../check_gamma_reciprocal.py)覆盖其中的赋值公式及实误差符号。[任意低高度权重](gamma_toeplitz_weightcost_zh.md)也存在分母下界。

## 整数关系

[多项式次数分界](gamma_toeplitz_tensorheight_zh.md)及[整基构造](gamma_toeplitz_tensorbasis_zh.md)给出低次数的全部逐次极小值主项。[六组检验](../check_gamma_tensorbasis.py)核对了整基。高次时大量小系数关系自动存在。[相邻次数的导数](gamma_toeplitz_tensorjets_zh.md)表明，若在所列稀疏样本中无限多次取得非零低阶信息，将推出刘维尔性。

加入[二进制修正](gamma_toeplitz_tensorbinary_zh.md)或[平方倒数修正](gamma_toeplitz_tensorsquare_zh.md)，可以精确分开最后两个极小值。其中一个由局部赋值控制，另一个归一化后在无理情形趋零，有理情形趋于 \(\gamma/q\)。[压缩为三个辅助项](gamma_toeplitz_tensorcompressed_zh.md)后保留趋零判据，但有理情形须加入舍入项。[228 组检验](../check_gamma_tensorcompressed.py)核验了这一修正。

仍需得到独立于有理性假设的第二极小值上界，或证明适用于这些样本且能固定常数坐标的周期比较。
