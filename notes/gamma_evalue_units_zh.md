# E 函数值环的单位问题，严格情形的 Wronskian 推导

已有文献 [LaPierre–Fraccaro, Theorem 1](https://hexagonmath.org/pdf/2611.01208v1#page=2) 给出更广版本的证明。本篇只作严格情形的推导记录，不主张结论首创。

讨论 [Fischler–Rivoal 预印本猜想 1.2](https://arxiv.org/pdf/2610.16603#page=3) 的严格 E 函数版本。下述推导尚待独立审阅。若成立，结论是
\[
 \mathcal E^\times=\overline{\mathbb Q}^{\,\times}\exp(\overline{\mathbb Q}).
\]
这里 \(\mathcal E\) 是 E 函数在代数点的取值环。可以统一在 1 取值。下文的 Galois 群均以 \(\mathbb C(z)\) 为底域。

## 1. 连通分量和取值

设 E 函数 \(h\) 满足一个 E 算子方程，在包含其全体解的有限 Picard–Vessiot 扩张中，记微分 Galois 群为 G，单位连通分量为 H。若
\[
                 (\sigma h)(1)=h(1)\quad(\sigma\in H),
\]
则 \(h(1)\in\overline{\mathbb Q}\)。

事实上，取 h 和直到算子阶数减一的全部导数组成列向量 y，满足 \(y'=Ay\)，矩阵 A 在 1 正则且有代数数系数。可用带普通点 1 的任一此类系统替代，只需包含其基本解矩阵。设 \(Y(1)=I\) 为基本矩阵的归一化，\(y=Yv\)。取值向量的轨道是 \(\rho(H)v\)，其中 \(\sigma Y=Y\rho(\sigma)\)。其维数等于
\[
 \dim G-\dim\operatorname{Stab}_G(v)
 =\operatorname{trdeg}_{\mathbb C(z)}\mathbb C(z)(y).
\]
这是 Picard–Vessiot 基本定理及超越次数公式，因为逐项固定 y 等价于固定 v 的矩阵作用，取单位连通分量不改变维数差。用 \(\overline{\mathbb Q}(z)\) 替换基域不改变右端，因为 y 的 Taylor 系数代数，任一有限次数的多项式关系归结为有限列的代数系数线性方程组。由 [Siegel–Shidlovskii 定理](https://webspace.science.uu.nl/~beuke106/siegelshidlovskii.pdf#page=2)，该维数等于 v 在代数数域上的超越次数。

设 X 为 v 在代数数域上的最小闭子簇。对在 v 上消失的任一代数系数多项式 P，用 Beukers 除法定理，
\(P(y(z))=(z-1)b(z)\)，其中 b 是 E 函数。将自同构提升到包含 b 的 E 算子全部解的合成扩张，在 1 处其像仍正则，故 P 在整个轨道上为零。这里可逐个 P 提升。于是 H 轨道的闭包包含于 \(X_\mathbb C\)，两者维数相等，后者因定义在代数闭域上且不可约而几何不可约。故轨道稠密。h 对应的坐标若在其上恒定，即在 X 上恒定，取 X 的代数点得所述结论。

## 2. 从单位提取特征

取 \(f(1)g(1)=1\)，其中 f,g 均为 E 函数，取双方 E 算子全体解的合成 Picard–Vessiot 扩张。由上面的除法论证，\((\sigma f)(1)(\sigma g)(1)=1\)。两因子是 H 上的正则函数，因它们是有限维解空间表示的矩阵系数。由 [Rosenlicht 单位定理](https://www.mathnet.ru/links/753f79a73cd9afcf5da823368492727c/im2300_eng.pdf#page=3)，
\[
 \chi(\sigma)=\frac{(\sigma f)(1)}{f(1)}
\]
是 H 的代数特征。

设 \(W=\langle\sigma f:\sigma\in H\rangle_\mathbb C,\ W_0=\{w\in W:w(1)=0\}\)。对每个 \(w\in W\)，
\((\sigma w)(1)=\chi(\sigma) w(1)\)，先对生成元用乘法性即可。因此 \(W_0\) 稳定，W 与 \(W_0\) 的行列式特征之商为 \(\chi\)。取两个空间任意基的 Wronskian \(D,D_0\)，零维空间取 1。两者非零，且
\[
 \sigma(D/D_0)=\chi(\sigma)D/D_0 .
\]

## 3. 半不变 Wronskian 的形状

对上述两个行列式中的任意一个，记为 B。断言
\[
 B(z)=R(z^{1/m})e^{\beta z},\qquad
 R\in\mathbb C(t)^\times,\quad\beta\in\overline{\mathbb Q}.
\]
这是需要同时利用 0 和无穷远处信息的一步。

首先 \(B'/B\) 被 H 固定，因而代数于 \(\mathbb C(z)\)。由 [André 关于 E 算子的零点基底定理，见 Fischler–Rivoal 式 (1.1)](https://rivoal.perso.math.cnrs.fr/articles/ateo.pdf#page=3)，B 是有限个 \(z^q(\log z)^j E(z)\) 的复线性组合，其中 q 有理，E 为严格 E 函数。这里用了解的局部展开、E 函数的乘法和求导封闭性，展开可沿 \(\mathbb C^\times\) 延拓。

绕 0 一周的解析延拓作用属于 G，因为所有方程在穿孔平面上普通，延拓及反向延拓互逆，保留微分关系。选 m 同时清除上述分母并使该作用的 m 次幂落在 H。因此该幂把 B 乘常数。另一方面其在上述表达式中仅将 \(\log z\) 平移 \(2\pi i m\)，反复取差足够多次得零，故常数必为 1。于是 \(b(t)=B(t^m)\) 无对数项，单值且在零点亚纯，在 \(\mathbb C^\times\) 全纯。可以固定一点，按平移次数比较多项式系数来消去正次对数。

\(b'/b\) 是单值亚纯代数函数，因此是有理函数。具体地，其代数方程给出无穷远处多项式增长的根界，故在无穷远亚纯。有限极点均为简单极点且留数为整数，积分得 \(b(t)=R(t)e^{Q(t)}\)，其中 R 有理，Q 为多项式。

最后用 [E 函数的大扇形展开及唯一性，Fischler–Rivoal 引理 2.2、定理 2.3](https://arxiv.org/pdf/2610.16603#page=5)。在通用方向 \(\arg t=\theta\) 上，上述不含对数的有限和是有限个 \(t^k E(t^m)\) 的复线性组合。将每项按 \(e^{\rho t^m}\) 合并，所有 \(\rho\) 代数。相同频率若形式展开全部抵消，其和由大扇形唯一性恒零。这里乘 \(z^{k/m}\) 只平移有理幂指数，保留阶乘余项估计。至少有一个频率留下。避开有限个增长率相等的方向，最大的留下频率 \(\rho\) 具有非零的首幂次及首对数系数。因此沿该射线
\[
 \log |b(t)|=\Re(\rho t^m)+O(\log|t|).
\]
与 \(R(t)e^{Q(t)}\) 比较，同时避开 \(Q(t)-\rho t^m\) 的任一非零正次项实部为零的方向，得到 \(Q(t)=\rho t^m+\text{常数}\)。所需形状成立。

## 4. 消去特征

于是 \(D/D_0=A e^{\beta z}\)，其中 A 代数于 \(\mathbb C(z)\)，\(\beta\) 为代数数。将原扩张与指数方程及 \(h=f e^{-\beta z}\) 的 E 算子对应扩张合成，记新单位连通分量为 \(H'\)。新群限制到旧群时将 \(H'\) 映入 H，且 \(H'\) 固定 A，因为它已在合成域中且代数。故对 \(\sigma\in H'\)
\[
 \sigma(e^{\beta z})=\chi(\sigma|_{\rm old}) e^{\beta z}.
\]
这使 \((\sigma h)(1)=h(1)\)。由第 1 节，\(h(1)\) 代数，得到 \(f(1)=h(1)e^\beta\)。反向包含由指数函数立即得到。

此论证不预设 E 算子的 Galois 群连通，也不把代数函数因子自动归入原来的 Picard–Vessiot 域。仍须独立检查上述取值轨道论证及 Wronskian 的扇形唯一性应用。即使单位分类成立，它也没有直接判定欧拉常数是否为单位。
