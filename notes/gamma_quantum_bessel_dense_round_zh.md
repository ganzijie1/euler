# 在对数约束下控制每个整数权重

以下为研究草稿。固定 \(\eta>0\)，令 \(M=\lfloor\eta d\log d\rfloor,\ D=2d\)。目标是在[总质量条件](gamma_quantum_bessel_dense_mass_zh.md)下同时取得
\[
 b=\sum w_j>0,\qquad \sum w_j\log j=0,\qquad
 \sum w_j j^{-2r}=0\ (1\le r\le d),\qquad
 \log\max |w_j|\le (2+o(1))d\log d .
\]

## 列与对偶

固定 \(0<\epsilon<1/20\)，令 \(U=\lfloor d^\epsilon\rfloor\)。仍用 \(w_j=j^D c_j\)，生成列
\[
 C_y(i)=e_{yi}-y^D e_i,\qquad 2\le y\le U,\quad 1\le i\le M/y .
\]
各块的形式对数坐标为 \(i^D\) 乘同一基向量，代表 \(y^D\log y\)。低阶坐标为 \((y^j-y^D)i^j\)，这里为便于舍入，**取所有 \(0\le j<D\)**。对偶多项式为
\[
 P(X)=\sum_{j=0}^{D-1}u_jX^j,\qquad
 F_y(X)=P(yX)-y^DP(X)+\lambda_yX^D .
\]
前文对所有低次系数的估计逐字适用，指数 \(D-2r\) 换成 \(D-j\)。大素数计数取参数 \(\epsilon\)，分界常数记为 \(C_\epsilon\)。对 2 的乘法阶估计遇到奇指数时直接取 \(v_2(3^l-1)=1\)。此外 \(\lambda_2,\lambda_3\) 的分母都被 \(D!\) 控制。

## 在加入第 \(y\) 块前的估计

设 \(H=\lfloor M/(2(D+1))\rfloor\)。假设 \(F_a(i)\) 在 \(p\) 处整，对 \(a<y\) 的所有已有列成立。对 \(H<y\le U\)，考虑一组有理整数 \(v_i\) 满足
\[
 \sum v_i i^D=0.
\]
还假设它来自分数点的形式关系，即存在整数 \(h_{ia}\)，满足
\[
 \sum_a h_{ia}=v_i,\qquad
 \sum_{i,a}h_{ia}a^D F(i/a)=0\quad(\deg F\le D),
 \qquad 1\le a<y.
\]
则有一个与此关系无关的正整数 \(J_y\)，使 \(J_y\sum_i v_i C_y(i)\) 在低阶及形式对数坐标上是此前各列的整数组合，且
\[
 \log J_y\le O(\epsilon d\log d)+o_{\epsilon,\eta}(d\log d).
\]
这里以及下文 \(O(\epsilon d\log d)\) 的常数独立于 \(\epsilon\)。由对偶判据，只需控制 \(\sum v_i F_y(i)\) 的分母。以下分四段。

1. \(p\le d^\epsilon\)。\(\lambda_y\) 自动消去，直接用 \(F_2\) 或 \(F_3\) 的系数界控制 \(u_j\)。总损失至多 \(\sum_{p\le d^\epsilon}v_p(D!)\log p+O(d^{2\epsilon}+d^\epsilon\log d)=O(\epsilon d\log d)+O(d)\)。
2. \(p>C_\epsilon d\)。前文的大素数归纳在第 \(y\) 块以前已给出所有 \(F_a\) 的整系数。约定 \(F_1=0\)。由
\[
 F_y(i)-a^D F_y(i/a)=F_a(yi/a)-y^D F_a(i/a)
\]
和形式关系，所求值整。
3. \(d^{1-3\epsilon}<p\le C_\epsilon d\)。若 \(y\le H^4\)，前文的光滑分母插值给出所有 \(a<y\) 的 \(F_a\) 系数负赋值至多 \(O(d/p+1)\)，可用第二段的交换式。若 \(y>H^4\)，前文的非 Wieferich 乘数论证直接控制 \(u_j\)，界相同。总损失 \(O(\epsilon d\log d)+O_{\epsilon,\eta}(d)\)。
4. \(d^\epsilon<p\le d^{1-3\epsilon}\)。此段只需要 \(F_a\) 在 \(\mathbb Z_p\) 上的值。下面给出逐层传播。

### 值的传播

对 \(a\le H\) 用连续整数点得全盘整值。若已有 \(a\le B\) 的全盘负赋值界 \(s\)，考虑 \(B<l\le2B,\ l<y\)。令 \(L=\lfloor M/l\rfloor,\ T=\lceil1000d/L\rceil\)。对充分大 \(d\) 有 \(T\le B,\ p>T,\ L\gg pT\)。由交换式，\(F_l(i/a)\) 在 \(L/2<i\le L,\ a\le T,\ (i,a)=1\) 上的负赋值至多为 \(s\)。注意 \(F_l(i)\) 已按假设取整。

可取 \(D+1\) 个点在模 \(p\) 各类均衡分布。确实每类对每个 \(a\) 至少有 \(\lfloor L/(2pa)\rfloor-1\) 组完整的模 \(a\) 分子，每组有 \(\varphi(a)\) 个可用点，且 \(\sum_{a\le T}\varphi(a)/a\ge T(1-\sum_{j\ge2}j^{-2})\)。在任意 \(x\in\mathbb Z_p\) 处用 Lagrange 公式，每个基多项式的分母一次损失至多为 \(\lceil(D+1)/p\rceil-1\)，分子收回至少 \(\lfloor(D+1)/p\rfloor-1\)。二次及更高次损失由交叉差的重数界至多 \(O(d/p^2)\)。故新界为 \(s+O(1+d/p^2)\)。至多 \(O(\log d)\) 层后，由交换式得到所求和的负赋值上界。此段总对数代价为
\[
 O\left(\log d\sum_{d^\epsilon<p\le d^{1-3\epsilon}}(1+d/p^2)\log p\right)
 =o_\epsilon(d\log d).
\]
四段合并给出 \(J_y\) 的估计。

## 新块的短关系

固定 \(H<y\le U\)，同样取 \(L=\lfloor M/y\rfloor,\ T=\lceil1000d/L\rceil\)。取 \(D+1\) 个不同的既约点 \(i/a\)，其中 \(L/2<i\le L,\ a\le T\)，按分母递增、同分母按分子递增取前 \(D+1\) 个。称这些为基点。再任取一个其他点 \(i/a,\ i\le L,\ a\le T\)，允许未约分。对这 \(D+2\) 个带标号的点 \(i_j/a_j\)，若互异，令
\[
 \Delta_j=\prod_{l\ne j}(i_j a_l-i_l a_j).
\]
次数不超过 \(D\) 的多项式有
\[
 \sum_j a_j^D F(i_j/a_j)/\Delta_j=0,
\]
直接比较 Lagrange 插值最高项即可。若新点与某一基点重合，只需对这两项用 \(a^D\) 的交叉倍数作关系。

断言互异时用 \(\operatorname{lcm}_j|\Delta_j|\) 清分母后，最大系数的对数至多
\[
 O(\epsilon d\log d)+o_{\epsilon,\eta}(d\log d).
\]
首先每个 \(|\Delta_j|\le(LT)^{D+1}\)。对于 \(d^\epsilon<p\le d^{1-3\epsilon}\)，每个交叉差中的分母指标都小于 \(p\)。固定 \(j\)，按 \(a_l\) 分组后，条件 \(p\mid i_j a_l-i_l a_j\) 选定分子一个模 \(p\) 的类。因基点在每个分母上占据互素分子的一个连续段，由容斥得其个数等于该段基点个数除以 \(p\)，误差至多 \(2\tau(a_l)\)，此处 \(\tau\) 为约数个数函数。于是每个 \(\Delta_j\) 在这些素数中至少贡献
\[
 \sum_{d^\epsilon<p\le d^{1-3\epsilon}}
 (D/p-O(T\log(2T)))\log p
 \ge D(1-4\epsilon)\log d-O(d)-o_\epsilon(d).
\]
故每个分母本身已足够大。对基点间的乘积，模 \(p\) 计数也给出同样的上界误差，所有高次幂额外贡献至多 \(O(d/p^2)\)。其余素数由基点交叉差至多三重，赋值至多 \(6v_p(\lfloor LT\rfloor!)\)，在两端素数段总对数损失为 \(O(\epsilon d\log d)+O(d)\)。每个基点再多一个与新点的交叉差，统一乘 \(\operatorname{lcm}(1,\ldots,LT)\) 只增加 \(O(d)\)。最后，新点自己的乘积可用上面的模 \(p\) 下界扣除与基点公分母已有的重叠，新增对数至多 \(O(\epsilon d\log d)+O(d)+o_\epsilon(d)\)。这就证明了断言。

## 投影与从大到小的舍入

把上述关系按相同分子 \(i\) 相加得到向量 \(v\)。它们张成 \(\sum v_i i^D=0\) 的全空间。证明时设 \(z_i\) 与所有投影正交。先用基点插值，得到次数至多 \(D\) 的 \(F\) 使 \(a^DF(i/a)=z_i\) 在基点上成立。每条新增关系使此式在对应的新点成立，包括重复点。比较分母 \(a,2a\)，得 \(F(x)-2^DF(x/2)\) 在 \(x=i/a,\ a\le T/2\) 上消失。这组点中有超过 \(D\) 个不同的点，仍由前文互素计数。故 \(F\) 只能是 \(X^D\) 的常数倍。

先固定前文得到的正质量 \(b\)，取任一整数解。按 \(y=U,U-1,\ldots,H+1\) 递减。第 \(y\) 块的当前向量属于上述零和空间。从投影中选基，乘以 \(J_y\) 后每个基向量都能补上已有的较小块整数列，使其成为完整的零关系。将当前向量在所选乘过 \(J_y\) 的基下的实系数取最近整数，减去对应完整关系。留下的第 \(y\) 块每项对数高度至多
\[
 O(\epsilon d\log d)+o_{\epsilon,\eta}(d\log d).
\]
因为每个系数误差至多 \(1/2\)，且维数至多 \(M\)。该步给更小的块带来的整数可能很大，但不会再改变已完成的块。映到 \(c\) 坐标时另乘的 \(y^D\) 仍在同一界内。记以上大块的合成像为 \(c^{\rm big}\)。

## 小块的实解

小块中只用第 2 块就能给出低阶矩及形式对数行的实数解。先把 \(b e_1\) 改写成 \(b m^{-D} e_m\)，其中 \(m=2^l\in[d,2d)\)，所加的第 2 块列为
\[
 \sum_{j=0}^{l-1} b\,2^{-D(j+1)} C_2(2^j).
\]
这给第 2 块的形式行 \(\sum_i i^D c_{2,i}\) 增加 \(lb/2^D\)。再在 \(d\le i\le d+D\) 上选实数 \(x_i\)，满足
\[
 \sum_i x_i(i/d)^j=
 \frac{b m^{j-D}+\sum_s c^{\rm big}_s s^j}{(2^D-2^j)d^j}
 \quad(0\le j<D),\qquad
 \sum_i x_i(i/d)^D=-lb/(2d)^D .
\]
因为 \(M/d=O_\eta(\log d)\)，且 \(\log b\le D\log d+O_{\epsilon,\eta}(d\log\log d)\)，右端最大绝对值至多 \(\exp(O(\epsilon d\log d)+o_{\epsilon,\eta}(d\log d))\)。节点 \(1+i'/d,\ 0\le i'\le D\) 的 Lagrange 基系数至多为 \(4^D d^D/(i'!(D-i')!)=\exp(O(d))\)。因此合成后的实数解在实际 \(c\) 坐标上也有同一高度界。搬移时很大的辅助坐标已经在像中抵消。

## 小块整数核

对每个小块，连续 \(D+2\) 点的 \(D+1\) 阶差分张成该块所有 \(0,\ldots,D\) 矩均为零的子空间。对 \(3\le a\le H,\ 1\le i\le D\) 另取交换关系
\[
 C_a(2i)-2^D C_a(i)-C_2(ai)+a^D C_2(i)=0.
\]
其形式对数行也全为零，所有下标合法。交换关系投影到 \(a\) 块的低阶矩为 \(((2^j-2^D)i^j)_{0\le j<D}\)，故张成所有低阶矩方向。于是任意实零关系可先消去各非 2 块的低阶矩，再由第 2 块低阶约束知该块各矩也为零。上述两类整数关系张成整个实核。

小块的当前整数解与所造实解之差在实核中。取上述整数关系的一个实基，舍入差向量的基系数。各基向量的像高至多 \(\exp(O_\eta(d\log\log d))\)，项数仅为多项式级。因此保留原有全部约束并得到
\[
 \log\max(1,\|c\|_\infty)\le O(\epsilon d\log d)+o_{\epsilon,\eta}(d\log d).
\]
乘回 \(j^D\)，先令 \(d\to\infty\) 再令 \(\epsilon\downarrow0\) 即得开头的上界。由[连续尺度的必要高度](gamma_quantum_bessel_dense_zh.md)，主项常数 2 已经达到下界。该结果仍不控制消去矩后实际线性形式的绝对值。

## 让调和数加权和同时为整数

置 \(h_j=H_j-1/(2j)\)，令 \(a=\sum_j w_j h_j\)。对 \(2(D+1)<p<M\) 的素数取 \(i=(p+1)/2\)。用节点 \(1,\ldots,D+1\) 插值，令基函数为 \(L_j\)。加入第 2 块的关系
\[
 C_2(i)-\sum_{j=1}^{D+1}L_j(i)C_2(j).
\]
其低阶矩、质量与形式对数行都为零。且 \(L_j(i)=(-1)^{D+1-j}\binom{i-1}{j-1}\binom{i-j-1}{D+1-j}\) 是整数，绝对值至多 \(\exp(O_\eta(d\log\log d))\)。其实际调和值仅 \(p+1\) 处的项有 \(p\) 极点，乘 \(p\) 后约化为 1。原和在该处至多有一阶极点，因 \(M<p^2\)。从大到小加入这条关系的 \(0,\ldots,p-1\) 倍便可逐个消去极点。若 \(M\) 自身是大素数，端点权重为 \(M^D c_M\)，也不会产生极点。

剩余分母由 \(2\prod_{p\le 2(D+1)}p^{\lfloor\log_p M\rfloor}\) 清掉，额外对数代价为 \(O_\eta(d)\)。因此同时要求 \(a\in\mathbb Z\) 时，质量和最大权重的对数主项均仍为 \(2d\log d\)。
