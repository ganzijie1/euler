# 各尺度下标独立变化时的整数关系

取互异固定正整数 \(\lambda_i\)，\(1\le i\le r\)，设 \(m=\min_i m_i\to\infty\)，\(\max_i m_i,b\le Cm\)，b 为正整数。令
\[
 F_i=V_{m_i}(\lambda_i x)=\sum_{j=1}^{m_i}\binom{m_i}j\frac{(\lambda_i x)^j}{(j-1)!},
 \qquad \theta=x\,d/dx .
\]
将各对 \((F_i,\theta F_i)\) 纵向排列，可选在开头加一项 1。用 \(c=0,1\) 标记是否加这一项，记列向量为 Y，长度 \(D=2r+c\)。

按下标递增排列，定义
\[
 R=\min_{1\le k\le r}\frac{m_k}{2k+c-1}.
\]

**最优主项。** 对 \(0\ne h\in\mathbb Z^D,\ hY(b)=0\)，一致有
\[
 \log\|h\|_\infty\ \ge\ R\log m-o(m\log m) .
\]
[同下标情形](gamma_cm_dickmanpairmixedhom_zh.md)的主项由此保留。此界对最小高度的主项也是精确的。只用前 k 对以及可选的 1，乘 \(m_k!\) 即成大小 \(m^{m_k}e^{O(m)}\) 以内的整数，抽屉原理给出高度对数至多 \(m_k\log m/(2k+c-1)+O(m)\) 的关系。

## 一、消失阶

固定小量 \(\delta>0\)，取 \(N=\lfloor(1-\delta)R\rfloor\)。对次数至多 N 的非零多项式行 P，把 \(PY\) 分成各非零块 \(A_iF_i+B_i\theta F_i\) 以及可能有的常数列贡献 C。设有 s 个活跃的二元块，常数列活跃标志为 e。则
\[
 \operatorname{ord}_0 PY\le (2s+e)N+O_r(1).
\]

对多项式逐项乘权，零次权为 1，正次数 l 的权为 \((l-1)!\)。这保留消失阶。每个二元块变为
\[
 G_i=(1+\lambda_i t)^{m_i-N-1}Q_i(t)-A_i(0),
 \qquad \deg Q_i\le 2N+1 .
\]
更方便的做法是对每块**补上** \(A_i(0)\)。事实上对单项 \(x^jF_i\)，变换结果为
\(t^j\prod_{k=0}^{j-1}(\theta_t+k)(1+\lambda_i t)^{m_i}\)，仅在 j 为零时还需减 1。对 \(\theta F_i\) 另作用一次内层 \(\theta_t\)。由此得到次数和因子估计。

补项后的多项式非零。否则取正次数项逆变换即有 \(A_iF_i+B_i\theta F_i=0\)。由
\[
 xF_i''+\lambda_i x F_i'-m_i\lambda_i F_i=0
\]
及常点初值唯一性，\(F_i\) 的 \(m_i-1>N\) 个非零根均为单根，迫使 B 以及 A 为零。

把所有减掉的常数并入一个次数至多 \(eN\) 的多项式（含 C 的变换），为零便删去。所得各非零多项式线性无关。否则在最小相关组去掉其中下标最大的二元块对应的多项式 u，对剩余列取普通 Wronski 行列式 W。其非零性源于多项式线性无关，且可用 u 替换任一列，仅差非零常数倍。于是组内每个二元块 i 在点 \(-1/\lambda_i\) 强制 W 至少有 \(m_i-N-1-O_r(1)\) 重零点，包括被删的块。比较 W 次数上界，记最小相关组内二元块数为 a，在未删的每个二元块上最多余下 \(2N+O_r(1)\) 次，故
\[
 m_u-N-1\le 2(a-1)N+eN+O_r(1),
\]
与 \(m_u\ge m_a\ge (2a+c-1)R\) 矛盾。现在对全部列取 W，把任一列换为总和，零点 0 又贡献至少 \(\operatorname{ord}_0 PY-O_r(1)\) 次。比较次数即证。

## 二、小整数行及满秩

令 \(K=DN-\lfloor m/\sqrt{\log m}\rfloor\)。找 P 使 \(\operatorname{ord}_0 PY\ge K\)，各坐标以 \(x^j/j!\) 为基。第 l 次方程乘 \(l!\) 后有整数系数，绝对值至多 \(e^{O(m)}\)，这是由于 \(l!/(j!(l-j-1)!)=(l-j)\binom lj\)。未知数比方程多 \(\gg m/\sqrt{\log m}\)。抽屉原理给出非零整数解，高度至多 \(\exp(O(m\sqrt{\log m}))\)，即用从 0 到这一界的整数向量比较 K 个输出。把 P 再乘 \(N!\)，其普通系数为整数，第 j 次至多 \(m^{N-j}\exp(o(m\log m))\)。

P 的各块标量输出（包括可能的 C）线性无关。否则在总和中消去一块，第一节将给出 \(K\le(D-1)N+O_r(1)\)。缺块也同样不可能。

写 \(\theta Y=MY\)，二元块矩阵为
\[
 M_i=\begin{pmatrix}0&1\\m_i\lambda_i x&1-\lambda_i x\end{pmatrix}.
\]
定义 \(P_0=P,\ P_{j+1}=\theta P_j+P_j M\)。头 D 行的行列式 \(\Delta\) 非零。为证明这一点，在零点附近的割开圆盘上为各块加入第二解
\[
 Z_i=F_i\int e^{-\lambda_i x}F_i^{-2}\,dx.
\]
绕零点一周，\(Z_i\) 增加 \(F_i\) 的非零常数倍，因为被积函数留数为 \(-m_i\lambda_i/(m_i\lambda_i)^2\)。故 P 作用于基本解矩阵所得的 D 个标量函数线性无关，对任一关系取绕行之差，先由各块原输出独立性消去所有第二解，再消去余项。它们的 \(\theta\)-Wronski 行列式为 \(\Delta\) 乘基本解矩阵行列式。解析函数独立蕴含该行列式不恒零，可在常点将各函数消元至首项次数互异后直接计算。

## 三、在 b 取值

因为 \(P_jY=\theta^j(PY)\)，用 Y 替换一列（即把矩阵乘 Y 的结果写入该列）可见 \(\operatorname{ord}_0\Delta\ge K-1\)。另一方面 \(\deg\Delta\le DN+D(D-1)/2\)。故在 b 的零点重数 \(L=o(m)\)。在 b 取前 \(D+L\) 行可得满秩。事实上对任一行列式施以 \(\theta+\operatorname{tr}M\)，结果等于逐行把 \(P_j\) 提升到 \(P_{j+1}\) 并求和，迭代 L 次在 b 非零。

这些行仍有整数系数，第 k 次大小至多 \(m^{N-k}\exp(o(m\log m))\)。每步至多损失 \(O(m^2)\) 倍，共 \(o(m)\) 步。由二项式和阶乘估计，Y 第 k 次系数至多 \(m^{-k}\exp(O(m))\)，故各行在 b 处至多 \(m^N\exp(o(m\log m))\)，与 Y 的乘积另有因子 \((b/m)^K\)，因为低次项消失。

选 \(D-1\) 行与 h 得非零整数行列式 J。把第一列换成与 \(Y(b)\) 的乘积，得 \(JY_1(b)\)。由 \(Y_1(b)\ge1\) 及 \(hY(b)=0\)，
\[
 \log|J|\le \log\|h\|_\infty+(D-1)N\log m+K\log(b/m)+o(m\log m).
\]
令 \(M_*=\max m_i\)。换列后乘 \(M_*!\) 可被 \(b^K\) 整除。对于 \(p\mid b\)，若首项为 F，则 \(F_1(b)/(m_1\lambda_1 b)\) 为 p 进单位，例外 \(p=2,v_2(b)=1\) 可舍去并损失 \(O(m)\)，见[齐次估计](gamma_cm_dickmanpairmixedhom_zh.md)。所以
\[
 \log|J|\ge K\log b-M_*\sum_{p\mid b}\frac{\log p}{p-1}-O(m)
 =K\log b-o(m\log m).
\]
两边比较再令 \(\delta\downarrow0\) 即得下界。

## 四、对倍尺度的后果

在各组中心 \(m_i\) 两侧允许距离 \(l\le R-\epsilon m\)，取任意高度 \(e^{O(m)}\) 的整数权重，记各组 V 加权和为 \(S_i\)。对数消去
\(\sum_i S_i\log(\lambda_i b)=0\) 时，若所有尺度大于 1，则充分大 m 时所有 \(S_i=0\)。逐素数取赋值后，用[双向递推](gamma_cm_dickmanpairmixedhom_zh.md)把各块化回中心，统一分母可取 \((\prod_i m_i)l!\operatorname{lcm}(1,\ldots,\lceil(C+1)m\rceil)^2\)。产生的整数行高度对数至多 \(l\log m+O(m)\)，应用齐次下界即可。

例如尺度 \(b,2b\) 分别围绕 \(d,2d\) 选下标，两边半径都可达 \((2/3-\epsilon)d\)。这种精确消去同时消掉了欧拉常数的系数，故用这一族短区间组合不能证明无理性。
