# 指数周期猜想的精确定义与 Gamma 的缺口

Fresan--Jossen 的 Conjecture 8.2.6 包含两部分。周期实现函子对指数动机范畴完全忠实，并且像对取子对象封闭。每个动机的周期结构还要求是 normal。

数值形式 Conjecture 8.2.8 是

trdeg overline(Q)(periods of M) = dim G_M.

对 Euler--Mascheroni 动机，论文已经计算出动机 Galois 群是所有形如

  [ 1  b ]
  [ 0  a ]

的上三角矩阵，其中 b 属于 Ga，a 属于 Gm。它的维数为 2，周期矩阵为

  [ 1       gamma ]
  [ 0       2 pi i ].

因此只需证明这个二维周期结构的 Zariski 闭包维数为 2，就得到 gamma 与 2 pi i 代数独立。难点正是排除周期结构中的隐藏代数关系，这等价于该对象的指数周期猜想专门情形。

来源：[Fresan--Jossen, Section 8.2](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf#page=257)。
