# 贝塞尔乘积的有限部与有理参数分次

对 \(0<u<1\) 定义
\[
 F(u)=8^{-u}u\int_0^\infty 2 I_0(t)K_0(t)t^{-u}\,dt .
\]
则
\[
 F(u)=16^{-u}\Gamma(1+u)
 \frac{\Gamma((1-u)/2)^2}{\Gamma((1+u)/2)^2},\qquad F(0)=1,\quad F'(0)=\gamma .
\]

事实上由 \(K_0(t)=\tfrac12\int_0^\infty e^{-v-t^2/(4v)}dv/v\) 得
\(\int_0^\infty t^{s-1}K_0(t)dt=2^{s-2}\Gamma(s/2)^2\)。乘 \(I_0(t)\) 的级数逐项积分，用 \(a=(1-u)/2\)，剩下的和为
\[
 \sum_{j\ge0}\frac{(a)_j^2}{(j!)^2}
 =\frac1{\Gamma(a)\Gamma(1-a)}
 \int_0^1 v^{a-1}(1-v)^{-2a}dv
 =\frac{\Gamma(1-2a)}{\Gamma(1-a)^2}.
\]
这里用 Beta 积分展开其中一个 \((a)_j/j!\)，并用正项交换。代回得到上式。对数求导并用 \(\psi(1/2)=-\gamma-2\log2\) 即得一阶系数。

## 有限部

实轴上 \(2I_0(t)K_0(t)=1/t+O(1/t^2)\)，可分别在两个实积分的鞍点作高斯缩放并保留首项。零点处增长为 \(O(1+|\log t|)\)。在 \([1,\infty)\) 减去 \(1/t\)，支配收敛给出
\[
 \lim_{X\to\infty}\left(2\int_0^X I_0(t)K_0(t)dt-\log(8X)\right)=\gamma.
\]

## 剥离有理点的权重

令 \(R(u)=1/\Gamma(1+u)\)，则
\[
 F(u)=R(u)D(u),\qquad
 D(u)=16^{-u}
 \left(\frac{\Gamma(1+u)\Gamma((1-u)/2)}{\Gamma((1+u)/2)}\right)^2 .
\]
括号中总权重恰为 1。因此按[有理参数次数定理](gamma_cm_dickmantwistjet_zh.md)，对有理 \(0<u<1\)，D 的值属于普通周期分式域。利用倍角式
\(\Gamma(1+u)=2^u\Gamma((1+u)/2)\Gamma(1+u/2)/\sqrt\pi\)
得到准确结果
\[
 D(u)=4^{-u}\frac{u^2}{4}B(u/2,(1-u)/2)^2 .
\]
其一阶系数为零。因此 F 与 R 在有理参数的权重完全相同，在 0 处的差也是二阶小量。有限部的提取仍需处理[跨中心相容性](gamma_cm_dickmanslopegrade_zh.md)。
