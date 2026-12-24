# 经典 Schanuel 对 Euler 常数的直接路线为何没有矛盾

## 单变量检验

假设 \(\gamma=b\in\mathbb Q^\times\)。把 \(\gamma\) 直接作为 Schanuel 输入时，输入空间只有
\[
V=\mathbb Q b.
\]
对应的字段是
\[
\mathbb Q(b,e^b)=\mathbb Q(e^b).
\]
因为 \(b\) 是非零代数数，Hermite--Lindemann 给出 \(e^b\) 超越，所以
\[
\operatorname{trdeg}_{\mathbb Q}\mathbb Q(b,e^b)=1.
\]
这正好满足长度 \(1\) 的 Schanuel 下界。因而单变量应用不能排除 \(\gamma\) 为有理数。

## 加入 \(2\pi i\) 也不能直接使用

若 \(\gamma=b\in\mathbb Q^\times\)，则 \(\gamma\) 和 \(2\pi i\) 作为两个输入满足 \(\mathbb Q\)-线性独立，一个实且非零，另一个纯虚且非零。此时 Schanuel 预言
\[
\operatorname{trdeg}_{\mathbb Q}\mathbb Q(\pi,e^b)=2.
\]
由于 \(e^b\) 与 \(e\) 互为对方生成域上的代数元，这与对 \(1,2\pi i\) 应用 Schanuel 给出的下界等价。若已经放入 \(1,2\pi i\)，则再加入 \(\gamma=b\cdot1\) 不会产生新的输入方向。

更一般地，若把任意有理数 \(b\) 放入一个已经给定的输入空间，Schanuel 只看这个有理数是否增加输入空间的维数。它不会区分不同的积分常数 \(b\)。

## 与指数周期的差别

\(\gamma\) 的自然出现方式是
\[
\gamma=A-B,
\]
其中
\[
A=\int_{[0,1]^2}e^{-xy}\,dx\,dy,\qquad
B=\int_{[1,\infty)^2}e^{-xy}\,dx\,dy.
\]
这是一个带快速衰减边界的指数周期。它不是有限个 \(z_i,e^{z_i}\) 的显式代数表达。

所以从经典 Schanuel 到 \(\gamma\) 无理性必须增加一个桥梁，把指数周期的积分常数嵌入一个受群轨道控制的周期系统。Fresán--Jossen 的 \(M(\gamma)\) 提供了该系统，所需的额外输入是指数动机版的轨道关系定理。

## 严格的 no-go 结论

\[
\boxed{\text{经典 Schanuel 本身对 }\gamma\text{ 的直接代入不产生矛盾}.}
\]

这不是说 Schanuel 与 \(\gamma\) 完全无关。它可以研究包含 \(\log 2\)、Gamma 值或其他指数数据的更大系统。要把这些系统的关系传到 \(\gamma\)，仍需指数周期比较或更强的 Gamma 函数算术理论。

