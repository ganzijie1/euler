# 有理点 Gamma 分次延伸到导数的准确条件

以 OpenAI [GammaDefs](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/MumfordTate/KZ/GammaDefs.lean) 中的 Result 及其[组装声明](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/Proofs/PeriodComparison.lean) 为前提，记普通周期的分式域为 K，加入所有正有理点的 Gamma 值所得域为 L。取[有理点上的分次](gamma_cm_dickmantwistjet_zh.md)给出的 K 自同构
\[
 \sigma\Gamma(a)=e^{2\pi i a}\Gamma(a).
\]
设 J 为 L 加入全部正有理点的 Gamma 各阶导数所得域。则 \(J=L(\gamma)\)，下列三条等价。

1. 存在 J 的 K 自同构 \(\tau\) 延伸 \(\sigma\)，对每个正有理数 a，在形式幂级数中逐系数作用满足
\[
 \tau(\Gamma(a+t))=e^{2\pi i(a+t)}\Gamma(a+t).
\]
2. 只在 \(a=1\) 且模 \(t^2\) 要求同一等式时也有这样的延伸。
3. \(\gamma\) 在 K 上超越。

## 证明

对 \(a>0\) 有理，
\[
 \psi(a)+\gamma=\int_0^1\frac{1-x^{a-1}}{1-x}\,dx,\qquad
 \psi^{(j)}(a)=(-1)^{j+1}\int_0^1\frac{x^{a-1}(-\log x)^j}{1-x}\,dx\quad(j\ge1).
\]
两式由几何级数展开得到，右侧是普通周期。第一式作有理幂代换后为有理函数积分，第二式可将每个负对数写成从 x 到 1 的 \(du/u\) 积分。于是
\[
 \Gamma(a+t)=\Gamma(a)\exp(-\gamma t)\,H_a(t),\qquad H_a(t)\in1+tK[[t]] .
\]
这给出 \(J\subset L(\gamma)\)，反向由 \(\Gamma'(1)=-\gamma\) 得到。

第一条蕴含第二条。第二条迫使 \(\tau\gamma=\gamma-2\pi i\)，迭代产生无穷个 K 共轭，故第三条成立。反过来 L 在 K 上代数，第三条使 \(\gamma\) 对 L 超越。因此可在 L 上作用 \(\sigma\) 并将自由变量 \(\gamma\) 平移 \(-2\pi i\)，由上式立即推出第一条。

## 对目标的意义

即使只要求自同构与一个一阶系数相容，前提也已强至推出相对普通周期域的超越性。把复变量求导直接当作与分次交换的运算，会把最关键的一步留在假设里。
