# 两个对数的平均最小值和无理性指数

沿用[固定乘积判据](gamma_bernoulli_oddcoset_zh.md)，令 \(D_N(p,t)\) 对应乘积 \(p^t\)，\(p=3,5\)。取 \(T=\lfloor N^{2/3}\rfloor\)，
\[
 R_N^2=\frac1{2T}\sum_{p=3,5}\sum_{t=1}^T D_N(p,t),\qquad
 \eta=\frac{\log N}{N^2},\qquad
 \beta=\min_{q\ge1}\max(q\eta,\|q\gamma\|).
\]
对充分大的 \(N\equiv3\bmod6\)，有
\[
 R_N\asymp \frac{\eta}{\beta}\asymp\frac{\eta}{\sqrt{b_N}},
\]
其中 \(b_N\) 是[二元型](gamma_bernoulli_oddbinary_zh.md)的最小非零值。把平均换成最大值也成立。以下用到 OpenAI 的曲线周期子空间定理，应用对象限于两个对数。

## 平面格

写 \(r(z)=\min_{s\in\mathbb Z}\max(\eta|s|,\|s\gamma+z\|)\)。有
\[
 \sqrt{D_N(p,t)}\ll r(t\log p)+T/N^2,\qquad
 r(t\log p)\ll\sqrt{D_N(p,t)}+T/N^2 .
\]
下界用[泛函估计](gamma_bernoulli_oddalltransport_zh.md)，上界在二元实极小列上加 \(t(T_p-1)Q_*\) 以指定乘积，其中 \(T_p[n]=[pn]\)。端点列质量一，支撑在 \([A,N/5]\)，范数 \(O(N^{-2})\)。其伸缩差的调和项为 \(\log p+O(N^{-2})\)。先从目标调和项中扣除这个修正量的 \(t\) 倍，再使用二元型实参数上界。整数初始列取质量 \(s\) 的三次幂列，用三倍差抵消 3 的赋值，再加 \(t([pA]-[A])\)。调和项和整数化同固定乘积判据。

格 \((\eta s,s\gamma-a)\) 面积为 \(\eta\)，最短欧氏长度与 \(\beta\) 同阶，故 \(\beta\ll\sqrt\eta\)。以最短向量为第一基向量，把第二向量沿第一向量的投影约化到半长以内，垂直分量为面积除以第一向量长。因此每点到格的距离皆为 \(O(\eta/\beta)\)。又 \(T/N^2=o(\sqrt\eta)\)，得上界。

## 对数给出下界

取达到 \(\beta\) 的 \(q\ll1/\sqrt\eta\)。对所有 \(z\) 有
\[
 \|qz\|\le q\|s\gamma+z\|+|s|\|q\gamma\|
 \le 2(\beta/\eta)r(z)
\]
其中第二步取最优 \(s\)。由[曲线周期整数子空间定理 integer_subspace](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean)，
\[
 \max(\|q\log3\|,\|q\log5\|)\gg q^{-3/5}.
\]
事实上取空有限素数集和三个线性型 \(q,q\log3-m,q\log5-n\)。若两误差均小于 \(q^{-3/5}\) 无穷多次，乘积小于 \(q^{-1/5}\)，高度与 \(q\) 同阶，取定理参数 \(1/10\)。某真有理子空间包含无穷多个这样的点。除以 \(q\) 取极限，得到 \(1,\log3,\log5\) 的有理线性关系，与 Hermite–Lindemann 定理及唯一分解矛盾。

选取达到最大值的 \(p\)，则 \(T\|q\log p\|\to\infty\)。几何级数求和给出
\[
 \frac1T\sum_{t=1}^T\sin^2(\pi tq\log p)=\tfrac12+o(1).
\]
由 \(|\sin\pi x|\le\pi\|x\|\) 和上述距离界，平均平方根尺度至少为常数倍 \(\eta/\beta\)，误差 \(T/N^2\) 可吸收。

## 收敛速度

若 \(\gamma=u/v\) 既约，则最终 \(\beta=v\eta\)。若无理，最优 \(q\) 趋于无穷，故 \(R_N\to0\)。在无理情形还得到
\[
 \liminf_N\frac{-\log R_N}{\log N}=\frac{2}{\mu(\gamma)} .
\]
若 \(w>\mu(\gamma)\) 有限，则 \(\|q\gamma\|\gg_w q^{1-w}\)，从而 \(\beta\gg_w\eta^{1-1/w}\)。反向取 \(1<w<\mu(\gamma)\)，沿无穷多个满足 \(\|q\gamma\|<q^{1-w}\) 的 \(q\) 取 \(\eta\sim q^{-w}\)，得 \(\beta\ll q^{1-w}\)。令 \(w\) 逼近指数即得，包括无穷指数的情形。

这个估计指出了平均法的困难。要由平均值趋零证明无理性，仍需独立排除二元型在所有大阶上沿同一有理方向取得最小值。
