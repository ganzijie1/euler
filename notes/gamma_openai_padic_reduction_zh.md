# xy 指数连接的单项式约化递推

对 f=xy，扭曲微分在二形式上的两个基本关系是：

  nabla(g dy) = (partial_x g - y g) dx dy
  nabla(h dx) = (x h - partial_y h) dx dy

取 g=x^r y^s，得到相对 de Rham 约化

  x^r y^(s+1) dx dy  is congruent to  r x^(r-1) y^s dx dy.

反复使用可把

  x^n y^n dx dy

约化到 n! dx dy。Dwork Frobenius 的方形项展开为

  p^2 sum c_n x^(p+n-1) y^(p+n-1) dx dy.

因此可以逐项用上述递推约化，再把每一步的边界限制记录在 delta_00 和 delta_11 坐标中。这给出了一个完全代数的算法来计算三维相对 de Rham Frobenius 矩阵。

目前尚未完成的是把边界限制项的约化规则写全，以及从三维矩阵取出 blow-up 像 M(gamma) 的二维非对角坐标。
