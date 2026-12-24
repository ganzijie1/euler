# 欧拉常数的反函数、素数平移和有理逼近

**尚未证明欧拉–马歇罗尼常数无理。** 以下为研究草稿，未独立审稿，不主张首创性。出发点是[算术平移](gamma_transfer_zh.md)，目标是证明代数端的同余限制与实端点的有理性矛盾。最重要的困难是同余可以保留，而实端点仍有一定的变动自由度。

## 反函数的检验

取 \(1-z/(-\log(1-z))=\sum G_nz^n\)，\(H_n=G_n/n\)，\(H(z)=\sum H_nz^n\)。有 \(H(1)=\gamma\)。令 \(B\) 是 \((1+r)z-H(z)\) 的局部反函数。它的[正实收敛半径](gamma_gregory_inverse_zh.md)为 \(1+r-\gamma\)。在充分大素数处有
\[
 p^2 b_{p+j}\equiv -(r+1/2)^{-1}(j+1)b_{j+1}\pmod p
 \quad(0\le j\le p-4).
\]
这条式子由[588 项整段同余与 6000 项赋值计算](check_gamma_gregory_inverse.py)检验。将形式导数关系传到实端点的步骤仍然缺失。

[伸缩对照](gamma_gregory_dilation_zh.md)和[正测度对照](gamma_gregory_moment_zh.md)给出实半径 1 的其他级数，同样满足相应首层同余。对固定素数集合，[分母与区间长度](gamma_gregory_capacity_zh.md)说明限制哪些素数可以发生变化会影响这种自由度。

## 两列从下方逼近的有理数

记 \(s_k=\sum_{j=1}^kH_j\)。令 \(R_n\) 是 \(\det(y-s_{i+j})_{0\le i,j\le n}\) 的唯一零点。另一列 \(A_n\) 用显式 Legendre 多项式给出。两者满足
\[
 \gamma-R_n\sim\gamma-A_n\sim\frac{1}{4n^2\log^2 n}.
\]
- [矩行列式逼近](gamma_gregory_threshold_zh.md)在 \(n=p^a,\ p\ge5\) 时有 \(nR_n\equiv4\bmod p\)。[平移组合检验](check_gamma_gregory_threshold.py)检查前 65 阶、18 个素数幂及 61 个组合。[行列式本身](gamma_gregory_hankel_zh.md)另有 [503 组计算](check_gamma_gregory_hankel.py)。
- [显式逼近](gamma_gregory_explicit_zh.md)消除了大于 \(2n+1\) 的分母素数。然而[余数分块证明](gamma_gregory_lucas_zh.md)给出 \(\log\operatorname{den}A_n\ge(1-o(1))n\log n\)，并限制可行的局部线性组合。[两段同余](check_gamma_gregory_explicit.py)分别核对 1600 与 758 个样例。
- 另在[指数积分与素数数字模型](gamma_ein_digit_zh.md)中，非零第一行可以用计数和素数赋值同时保证。该模型的解析系数代价与可用的高度呈相同的指数增长。[圆盘反例](check_gamma_ein_disk.py)说明不能将常数模型的最优高度公式照搬。

已排除的有理分母范围见[百万位证书](gamma_million_bound_zh.md)。

## 整多项式与两个伸缩

[等距变换](gamma_gregory_unitary_zh.md)给出单用倍增时的非零误差下界。[加入三倍伸缩](gamma_gregory_distance_zh.md)后，整系数差分和到目标核的距离正好是 \(|a-b\gamma|\)。对平坦核，[高度与次数估计](gamma_gregory_sharp_zh.md)给出 \(2/3\) 指数。[有限次数符号判据](gamma_gregory_sign_zh.md)进一步说明，若 \(a/b\ne\gamma\)，可用整多项式使余项处处严格同号，所需次数随差值缩小按 \((\log |a/b-\gamma|^{-1})^{3/2}\) 增长。尚未证明对每个有理数都有这样的多项式。
