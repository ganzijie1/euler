# 整数伸缩权重的分母、范数与正性

令 \(E(x)=\int_0^x(1-e^{-u})\,du/u\)。对 \(1\le j\le 2d\) 取有理权重 \(w_j\)，质量 1，次数 1 至 \(d-1\) 的矩为零，每个素数的赋值加权和也为零。此时
\[
 F(x)=\sum_j w_j E(jx)=\gamma+\log x+\sum_j w_j E_1(jx).
\]

本轮研究稿给出了以下结果，长证明尚待独立核验。

* [最小公分母的局部公式](gamma_ein_scale_alltwo_zh.md)用[单位群上的加法性](gamma_ein_scale_unitall_zh.md)处理乘法关系。[在两倍长度下](gamma_ein_scale_boundtwo_zh.md)，最小公分母满足 \(\log D=\tfrac12 d\log d+O(d)\)。
* [取整论证](gamma_ein_scale_sharpheight_zh.md)允许按最小公分母逼近任何符合约束的实解，绝对误差至多 \(\exp(-(\tfrac12+o(1))d\log d)\)。
* [正积分](gamma_ein_scale_real_zh.md)给出一组实解，取整后仍有 \(0<F(x)<\log x+\gamma\) 对 \(x\ge1\) 成立。
* [范数计算](gamma_ein_scale_norm_zh.md)把最小范数的指数率限制在 \(\frac12\log(27/16)\) 与 \(\log 2\) 之间。有限数据偏向下端。

## 与无理性的距离

即使在 \(x=1\) 处乘 D，左端仍含 E 函数值。若转到 [Gregory 截断](gamma_cm_gregorysmall_zh.md)，需要另证截断和的整性及余项非零。两套积分的核不同，前者的严格正性不能直接转移。
