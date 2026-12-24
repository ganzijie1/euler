# \(M(\gamma)\) 与 OpenAI 轨道方法的逐项缺口矩阵

这份清单把“指数动机版 OpenAI 轨道定理”分解成四个可单独检查的接口。

| 接口 | 当前状态 | 对 \(M(\gamma)\) 的具体内容 |
|---|---|---|
| 复端 Betti 与指数 de Rham 比较 | 已有指数周期理论 | 快速衰减链与带连接 \(d-df\) 的 de Rham 上同调配对，\(f=xy\) |
| \(p\)-进 de Rham 与刚性 Dwork 比较 | 已有文献定理 | Li--Zhang 建立指数扭曲 de Rham 上同调与带 Dwork 晶体的刚性上同调比较 |
| 动机群和轨道维数 | 对 \(M(\gamma)\) 已计算 | \(G=\mathbb G_a\rtimes\mathbb G_m\)，维数为 \(2\) |
| 代数关系沿轨道保持 | 尚无所需指数版本 | 需要把 OpenAI 的普通周期关系定理延伸到不规则连接与快速衰减边界 |

## 已有的两个比较接口

复端指数周期的 Betti--de Rham 比较是指数动机的基本构造。它给出
\[
\int_\sigma e^{-f}\omega
\]
这类周期，但比较对象包含快速衰减链。

在 \(p\)-进端，Li--Zhang 证明了指数扭曲 de Rham 上同调与刚性上同调中 Dwork 晶体系数之间的比较。这个结果提供局部的算术实现，但它本身没有给出复端周期关系的 Galois 轨道不变性。

## 真正的单点目标

对 \(M(\gamma)\) 不需要完整的指数周期猜想。只需证明以下单点命题。

> 若 \(F\in\overline{\mathbb Q}[X,Y]\) 且
> \(F(\gamma,2\pi i)=0\)，则
> \[
> F(b+a\gamma,a\,2\pi i)=0
> \]
> 对所有 \(a\in\mathbb G_m\) 和 \(b\in\mathbb G_a\) 成立。

Fresán--Jossen 已经给出这个对象的动机群和周期矩阵。单点命题一旦成立，轨道计算立即推出 \(F=0\)，从而推出 \(\gamma\) 与 \(2\pi i\) 代数独立。

## 为什么分层和吹起还不够

吹起可以处理 \(Y\) 的交叉点，分层可以处理普通相对上同调的 Mayer--Vietoris 分解。指数连接 \(d-df\) 在无穷远处的不规则性和快速衰减边界仍然存在。普通周期轨道定理需要一个相容的代数连接、Betti 系统和 \(p\)-进系统，现有结果没有自动把这些结构扩展到快速衰减链。

所以当前缺口已经从一个模糊的“证明指数周期猜想”缩小为一个特定二维对象的轨道不变性命题。它仍是开放的数学命题。

参考：

- [Fresán--Jossen, Exponential motives](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf)
- [Li--Zhang, Exponentially twisted de Rham cohomology and rigid cohomology](https://link.springer.com/article/10.1007/s00208-023-02772-x)
- [OpenAI, Monodromy and algebraic relations among periods](https://github.com/openai/math/tree/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026)

