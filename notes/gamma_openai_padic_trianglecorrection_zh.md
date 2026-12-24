# 方形减三角形的真正 Frobenius 扩张项

Fresan--Jossen 的周期矩阵中，二维动机 M(gamma) 的链不是单独的方形链，而是

  gamma_square - gamma_triangle.

因此 p 进 Frobenius 的非对角坐标应写成

  b_p = I_square,p - I_triangle,p.

方形项由 Dwork 系数给出

  I_square,p = sum c_n/(n+1)^2

并满足 I_square,p - 1 = pi/4 + O(pi^2)。

三角项对应复侧的 E_1(1) 周期。它在 p 进模型中要先经过无穷远图表的快速下降归一化，不能直接把积分区间写成 [1,infinity)^2。必须证明以下二者之一：

1. I_triangle,p 的非零首项属于独立的 E_1(1) 子对象，在 M(gamma) 商中被消去；
2. I_triangle,p 的赋值严格高于 1/(p-1)，从而不抵消方形项的 pi/4。

在这一步完成前，不能把 I_square,p-1 直接当作 M(gamma) 的扩张坐标。
