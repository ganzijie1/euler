# Dwork 内部链系数的首项非消失

取奇素数 p，并令 pi 满足 pi^(p-1)=-p。Dwork splitting function

  theta(u) = exp(pi (u-u^p))

满足标准展开

  theta(u) = 1 + pi u + O(pi^2)

在过收敛环中。于是内部方形链的候选系数

  I_p = integral from 0 to 1 integral from 0 to 1 of (theta(x y)-1) dx dy

满足

  I_p = pi/4 + O(pi^2).

因为 pi/4 的 pi-adic 赋值为 1/(p-1)，而余项赋值更高，所以 I_p 不为零。

这给出一个比有限和更直接的非消失判据。尚未完成的几何步骤是证明 blow-up 后相对扩张的非对角 Frobenius 坐标恰好等于 I_p，或等于 I_p 乘以一个 p-adic 单位。若该识别成立，则每个奇素数都得到非零局部扩张类。
