# M(gamma) 的最小 p 进候选模型

固定素数 p，在过收敛 dagger 代数 A dagger = Q_p<x,y> dagger 上考虑指数连接

  nabla_f = d - d(f) wedge,   f = x y.

相对边界取四条直线 D = V(x y (x-1) (y-1))。候选 p 进对象是带相对边界条件的 twisted rigid cohomology

  H^2_rig,rd(A^2,D;f)
  = hypercohomology of (Omega dagger(log D), nabla_f),

再取 blow-up (1,1) 后拉回像的二维商。

## 需要验证的三项

1. 该复形有限维，blow-up 像的维数为 2。
2. Dwork splitting function theta(t)=exp(pi(t-t^p)) 给出 Frobenius 半线性作用，并与 nabla_f 相容。
3. 在相应的 p 进比较同构下，Frobenius 与惯性群的像包含二维上三角群的 Zariski 稠密子群。

第 3 项若成立，就能对 M(gamma) 得到 OpenAI 轨道证明所需的局部群作用。它仍然不能单独替代复 Betti--de Rham 周期比较，因而还需要一个全局比较定理。

## 当前状态

这是一套可计算的候选定义，不是现成定理。Fresan--Jossen 第 12.8 节只计算了复快速下降实现，没有给出上述 p 进对象、Frobenius 矩阵或稠密性证明。
