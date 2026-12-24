# 从矩阵指数到 Schanuel 对数周期的整组逼近

截至这部分，未证明欧拉常数无理。主要结果如下。

[首行几何误差](gamma_ein_horizontal_entrysharp_zh.md)适用于有理矩阵 M 的指数。更宽的[第一行整数组合](gamma_ein_horizontal_rows_zh.md)和[两平移限制](gamma_ein_horizontal_pair_zh.md)说明，消去分母时同时保留一个非零目标仍有障碍。

转向作用 \(f(x)\mapsto x f(x-1)\) 的[有限移位矩阵](gamma_ein_shift_log_zh.md) P 后，在从 n 起的 n 个节点上得到
\[
 H_n-(\log P)_{00}-\gamma\sim\pi\sqrt{5/3}(2/27)^n
\]
（在二项式基下）。[每个大素数一组](gamma_ein_shift_blocks_zh.md)的版本有约 \(q/2\) 个对数周期从两侧以误差 \(\exp(-q\log2+o(q))\) 逼近 \(\gamma\)。由 Baker 定理和新素位判据，全部组的数连同 1 在代数数域上线性无关。若采用 OpenAI 的 Schanuel 预印本，则全部近似值代数独立。[区间程序](check_gamma_ein_shift_log.py)已核验 378 个坐标。该结论仅适用于有限关系，不能自动推出极限的算术性质。

[迹权重](gamma_ein_shift_trace_zh.md)把各组对数压缩成一个有理数的对数，[相邻区间](gamma_ein_shift_tracecancel_zh.md)可进一步消去这个对数。但产生的有理数有大量分母素因子，当前的误差估计不足以取矛盾。
