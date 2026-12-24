# 过滤后的 p 进扩张参数与 p 进 Euler 常数

Frobenius 矩阵的非对角项可以通过基变换消去，因此需要在 filtered phi 模中定义扩张类。对于

  0 -> Q_p(0) -> V -> Q_p(-1) -> 0

其 de Rham 扩张参数属于相应的 Bloch--Kato 商

  D_dR(V) / (F^0 D_dR(V) + D_cris(V)).

这与 Kummer 扩张由 p 进对数给出是同一种结构。Euler 动机若有 p 进实现，其参数很可能表现为 Morita p 进 Gamma 函数在 1 处的对数导数，也就是文献中的 p 进 Euler 常数 gamma_p。

目前只能得到候选识别：

  extension parameter at p  =  a_p gamma_p + b_p,

其中 a_p,b_p 需要从 blow-up 的比较同构中计算。尚未证明这个识别，也不能用已知的 gamma_p 结果直接推出复数 gamma 的无理性。

参考 p 进 Euler 常数的定义：[Chatterjee--Gun, Czechoslovak Mathematical Journal 2020](https://articles.math.cas.cz/10.21136/CMJ.2020.0336-19)。
