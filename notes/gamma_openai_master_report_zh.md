# OpenAI 轨道方法与 Euler 常数总报告

## 结论

目前没有无条件证明 Euler--Mascheroni 常数 gamma 无理。最短的条件性路线是：

  指数周期猜想
  -> gamma 与 2 pi i 代数独立
  -> gamma 超越

Fresan--Jossen 已构造 Euler--Mascheroni 指数动机 M(gamma)，并计算其动机 Galois 群。未解决的是该动机上的指数周期比较。

## 论文已有结果

取 X=Spec Q[x,y]，Y=V(x y (x-1) (y-1))，f=x y。吹起后得到二维指数动机 M(gamma)，并有非分裂扩张：

  0 -> Q(0) -> M(gamma) -> Q(-1) -> 0.

周期矩阵可取：

  [ 1       gamma ]
  [ 0       2 pi i ].

动机 Galois 群为所有上三角矩阵：

  [ 1  b ]
  [ 0  a ]

其中 b 属于 Ga，a 属于 Gm。因此指数周期猜想一旦适用于此对象，就得到 gamma 与 2 pi i 代数独立。

## OpenAI Schanuel 证明的范围

OpenAI 的 Schanuel 预印本处理 z_j = integral from 1 to exp(z_j) of du/u，并使用 Kummer 覆盖、普通相对上同调、2 进平移和缩放，以及固定线检验。

它没有处理 Gamma、gamma、E_1(1) 或 integral exp(-xy) dx dy。Euler 动机使用不规则连接 d-d(xy) 和复快速下降上同调，所以普通周期轨道定理不能直接套用。

## 方形链的 Dwork 计算

令 theta(u)=exp(pi(u-u^p))=sum c_n u^n。Dwork Frobenius 给出：

  Phi(dx dy) = p^2 x^(p-1) y^(p-1) theta(xy) dx dy.

方形链上的系数为：

  I_square,p = sum c_n/(n+1)^2.

标准展开给出 I_square,p - 1 = pi/4 + O(pi^2)，所以方形项非零。

但是 M(gamma) 对应的是方形链减三角链，真正扩张项是：

  b_p = I_square,p - I_triangle,p.

三角项在倒数坐标中含有 exp(-1/(u v))，需要 p 进 rapid-decay 或局部 Fourier 比较。

## 普通 Schanuel 为什么不够

令 a_n=log(n)-H_n。虽然 a_n 趋于 -gamma，但 exp(a_n)=n exp(-H_n) 一般不是代数数。有限 Schanuel 结论不会记录 n 趋于无穷时的极限。

## 最小缺口

只需完成以下四项：

1. 构造与复快速下降实现相容的 p 进指数实现。
2. 证明其 Frobenius 算术像在二维上三角群中 Zariski 稠密。
3. 证明关系沿该算术轨道保持。
4. 证明三角链的局部 Fourier 或 rapid-decay 比较不会抵消方形项的首项。

这四项若完成，OpenAI 的轨道论证即可移植到 M(gamma)，推出 gamma 超越。
