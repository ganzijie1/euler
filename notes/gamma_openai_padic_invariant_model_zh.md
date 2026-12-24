# 一个基底不变的 filtered-φ 扩张坐标

## 局部模型

设 (K) 是一个 (p)-进域，(D) 是二维 (K)-向量空间。取基底 (e_0,e_1)，令

\[
\varphi(e_0)=\alpha e_0,
\qquad
\varphi(e_1)=b e_0+\beta e_1,
\qquad \alpha\ne\beta.
\]

设比较同构给出的相关 Hodge 线为

\[
\ell=K(e_1+\lambda e_0).
\]

这只是一个二维局部模型。它把 Frobenius 数据和滤过数据放在同一个对象中。

## 基变换计算

换基

\[
e_0'=e_0,
\qquad e_1'=e_1+c e_0
\]

后，有

\[
b'=b+c(\alpha-\beta),
\qquad
\lambda'=\lambda-c.
\]

因此

\[
u(D):=\lambda+\frac{b}{\alpha-\beta}
\]

满足

\[
\lambda'+\frac{b'}{\alpha-\beta}
=\lambda+\frac{b}{\alpha-\beta}.
\]

所以 (u(D)) 不随上三角换基改变。相反，单独的 (b) 可以被取成零，因而不是扩张不变量。

若采用 α=1、β=p 的规范，则

\[
u(D)=\lambda+\frac{b}{1-p}.
\]

这给出了一个最小的可计算检验。任何声称从 Dwork Frobenius 的非对角元得到 Euler 扩张参数的论证，都必须同时计算滤过斜率 λ，并且最后只能依赖 (u(D))。

## 对 Euler 动机的含义

若 (M(\gamma)) 的 (p)-进比较对象确实构成这样的 filtered-φ 扩张，则应先计算

\[
u_p=\lambda_p+\frac{b_p}{1-p}.
\]

然后才能讨论 (u_p) 是否等于某个 (p)-进 Euler 常数，或是否在比较同构下对应复数周期 γ。现有方形链计算只给出了 (b_p) 的候选级数，尚未给出 λ_p，也尚未证明三角快速下降链的修正项已经包含在同一个 (D) 中。

因此目前可以严格排除的错误推理是

\[
b_p\ne0
\Longrightarrow
\text{扩张非分裂}
\Longrightarrow
\gamma\text{ 无理}.
\]

正确的第一步应是先构造完整的 filtered-φ 比较对象，再计算其基底不变坐标 (u_p)。

## 仍然缺少的识别定理

要把这个局部模型接回复数 Euler 常数，至少还需要证明：

1. (M(\gamma)) 存在与快速下降 Betti 实现相容的 (p)-进 filtered-φ 实现。
2. 该实现的 λ_p 和 (b_p) 可以由吹起空间上的局部 Fourier 或 rapid-decay 计算得到。
3. (u_p) 与 (p)-进 Euler 常数的关系有明确公式，并且这些局部公式能通过指数周期比较反映复数周期 γ。

这三点尚未在本仓库中证明。本文的贡献是给出不依赖基底的局部目标量，避免把 Frobenius 矩阵中的任意非对角元误当成扩张类。
