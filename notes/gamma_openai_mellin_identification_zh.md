# 方形减三角链的 Mellin 识别

## 复数恒等式

令

\[
A=\int_0^1\!\int_0^1 e^{-xy}\,dx\,dy,
\qquad
B=\int_1^\infty\!\int_1^\infty e^{-xy}\,dx\,dy.
\]

在第一个积分中作 (t=xy)，固定 (t) 后 (x) 从 (t) 到 (1)，所以

\[
A=\int_0^1e^{-t}\left(\int_t^1\frac{dx}{x}\right)dt
=-\int_0^1e^{-t}\log t\,dt.
\]

在第二个积分中同样作 (t=xy)，固定 (t) 后 (x) 从 (1) 到 (t)，得到

\[
B=\int_1^\infty e^{-t}\left(\int_1^t\frac{dx}{x}\right)dt
=\int_1^\infty e^{-t}\log t\,dt.
\]

因此 Fresán--Jossen 使用的方形减三角周期满足

\[
A-B=-\int_0^\infty e^{-t}\log t\,dt.
\]

由于

\[
\Gamma(s)=\int_0^\infty e^{-t}t^{s-1}dt,
\]

对 (s=1) 求导便有

\[
A-B=-\Gamma'(1)=\gamma.
\]

这给出了周期坐标 γ 的精确 Mellin 解释。它也解释了为什么三角链不能随意从 Frobenius 扩张项中删去。

## (p)-进路线的精确目标

要把上述恒等式移到 (p)-进侧，应构造一个在 (s=1) 附近的 (p)-进 Mellin 对象 (ℓ_p(s))，满足两个比较条件：

\[
\mathcal M_p(s)\quad\text{对应于}
\quad\int_0^\infty e^{-t}t^{s-1}dt,
\]

以及

\[
u_p=-\mathcal M_p'(1)+c_p,
\]

其中 (u_p) 是 filtered-φ 扩张的基底不变坐标，(c_p) 是由归一化和 Tate 线决定的显式代数修正。

Bharadwaj 的构造提供了一个可能的 (p)-进模型。论文证明

\[
\gamma_p=
\left.\frac{d}{ds}\bigl((s-1)\overline H_p(s,0,1)\bigr)\right|_{s=1},
\]

并把 γ_p 解释为 (p)-进 Hurwitz 型 Mellin 对象在 (s=1) 的导数，见
[Bharadwaj, Proposition 3 and (16)](https://cmjpapers.math.cas.cz/full/71/1/cmj71_1_14.pdf#page=16)。

因此一个具体的比较猜想是

\[
u_p\stackrel{?}{=}-\gamma_p+c_p,
\]

或在选择剩余类分解后

\[
u_p\stackrel{?}{=}
c_p'\bigl(\gamma_p(a,F)-\gamma_p(b,F)\bigr)+d_p.
\]

这些等式目前都没有证明。特别是，普通 Dwork 积分只给出过收敛局部，不能自动构造 (t=\infty) 端的 (p)-进快速下降链，也不能自动保证求导与比较同构交换。

## 研究上的好处

这个识别把剩余工作分成三个可检查的命题：

1. 在倒数图表中构造 (p)-进 rapid-decay 链，使 (t=\infty) 端有定义。
2. 证明方形链减三角链的比较周期等于某个 (p)-进 Mellin 导数加 Tate 归一化项。
3. 将该导数写成 γ_p 或剩余类差，并与复数周期比较。

第 2 步完成前，不能把 (p)-进 γ_p 的超越性直接传给复数 γ。第 1--3 步若全部完成，则这条路线会把 OpenAI 的轨道方法和 Euler 指数动机真正接在同一对象上。
