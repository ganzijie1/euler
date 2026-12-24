# Frobenius 非对角项的基变换障碍

假设 p 进实现中的二维矩阵为

  F = [ 1  b ]
      [ 0  p ].

由于两个特征值不同，取上三角基变换

  T = [ 1  c ]
      [ 0  1 ]

可把 b 改成 b + c p - c。取 c=b/(1-p) 就得到对角矩阵。于是单独的 Frobenius 非对角项 b 不是扩张类的不变量。

因此方形链计算出的 I_square,p - I_triangle,p 即使非零，也不能单独证明 p 进实现非分裂。真正需要同时保留：

* Frobenius；
* de Rham 的 Hodge filtration；
* Betti 或 rapid-decay 比较同构。

这也是为什么只计算 Dwork Frobenius 矩阵不足以推出复周期的代数独立性。扩张类应当在带 filtration 的比较对象中定义，而不是在单独的 isocrystal 矩阵中定义。
