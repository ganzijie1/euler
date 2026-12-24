# 权空间局部项与 Diamond p 进 digamma 的精确恒等式

## Diamond 函数

Diamond 的 p 进 log-gamma 定义在 C_p \ Z_p 上。用 Volkenborn 积分写成

    G_p(x) = ∫_{Z_p} ((x+t) log_p(x+t) − (x+t)) dμ_V(t).

它是局部解析函数，并满足

    G_p(x+1) − G_p(x) = log_p(x).

对 x 求导得到 Diamond 的 p 进 digamma

    G'_p(x) = ∫_{Z_p} log_p(x+t) dμ_V(t).

这些定义和函数方程见
[Murty–Saradha, §2](https://apoels-math-u.net/pdf/p-adic_polylog_values.pdf#page=7)。

## 与局部 Bernoulli 项的识别

对任意 z ∈ Z_p^× 定义

    Λ_p(z) = ∫_{Z_p} log_p(1 + p y/z) dμ_V(y).

令 x = z/p。因为 p 进 Iwasawa 对数满足 log_p(p) = 0，所以

    log_p(1 + p y/z)
      = log_p(p(x+y)/z)
      = log_p(x+y) − log_p(z).

因此有严格恒等式

    Λ_p(z) = G'_p(z/p) − log_p(z).

若 z 是 Teichmüller 单位 [r]，则 log_p([r]) = 0，于是

    Λ_p([r]) = G'_p([r]/p).

这正是上一份 Bernoulli 展开中的局部项。换句话说，权空间斜率的分子可以写成

    G'_{p,a}(0)
      = p^(−1) Σ_{r=1}^{p−1}
        ψ(r) [r]^(−a) G'_p([r]/p).

所以它不是任意新函数，而是 Diamond p 进 digamma 值的有限 Fourier 组合。

## 一个可检验的差分关系

对 z ∈ Z_p^×，Diamond 函数方程给出

    G'_p((z+p)/p) − G'_p(z/p) = p/z.

结合 Λ_p 的定义可得

    Λ_p(z+p) − Λ_p(z)
      = p/z − log_p(1+p/z).

这为比较 Λ_p 与 log-gamma 的标准差分方程提供了直接检验。特别地，不能把 Λ_p 当成 Morita Γ_p 在单位点的导数而跳过这个换坐标步骤。它自然落在 Diamond 函数的外部区域 z/p ∉ Z_p。

## 对 Euler 动机的推进

现在可以把局部比较目标写得更精确：证明 Euler 动机的 filtered-φ 坐标 u_p 是上面的 Fourier 组合加上 Tate 归一化项，或者证明它等价于某个 Diamond digamma 差值。已知的 p 进 digamma 超越性结果可以在这个识别完成后使用。

仍然缺少的是从方形减三角 rapid-decay 链到这个 Fourier 组合的几何比较。该恒等式解决了局部解析函数的身份问题，没有解决复数周期与 p 进周期之间的全局比较问题。
