# 允许端点零点的整系数证书

采用[调和数正性证书](gamma_cm_dickmanround_zh.md)的记号。固定非负整数 s，记 \(r=s+1\)，
\[
 U_*=\frac{e^{1-1/t}}t,\qquad L_j=[h^j]U_*(1-h)
 =\sum_{i=0}^j\binom ji(-1)^i/i!.
\]
要求 \(\mathcal LU\) 在 \(n+1\) 次 Bernstein 基下系数非负，并在 1 处有恰好 s 阶零点。U 为次数至多 n 的整系数多项式，\(A(U)=a,\ B(U)=b\) 为整数。

必须 \(s!\mid b\)。在此前提下令 \(\lambda\in\{1,\ldots,r\}\) 是 \(r b L_r\) 模 r 的最小正代表。则有
\[
 a-b\gamma\ge \frac{\lambda s!\log n-O_s(1)}{n^{s+1}} .
\]
反过来，对于固定 D 和 \(|b|\le n^D\)，当
\[
 a-b\gamma\ge\frac{\lambda s!\log n+C_s}{n^{s+1}},
\]
且 n 充分大时存在这样的证书。这里 \(C_s\) 只依赖 s。

## 必要条件

写 \(h=1-t\)。若 \(\mathcal LU\) 在 1 处消失到 s 阶，则 \(U-bU_*=O(h^{s+1})\)，直接将 \(\mathcal L\) 作用在首个非零差异项即可。对每个素数 \(p\le s\) 取 \(j=p\lfloor s/p\rfloor\)。因为 \(j!L_j\equiv(-1)^j\bmod p\)，必须 \(v_p(b)\ge v_p(j!)=v_p(s!)\)。反向 \(s!\mid b\) 保证前 s 阶均整。第 s 阶的 \(\mathcal LU\) 系数等于
\(r(b L_r-[h^r]U)\)，故至少 \(\lambda\)。由 Bernstein 系数非负，
\(\mathcal LU\ge\lambda t^{n+1-s}h^s\)。
对[正积分密度](gamma_cm_dickmanround_zh.md)有 \(w(1-h)=-\log h+O(1)\)，故对固定 j，
\[
 \int_0^1 t^{n+1-j}h^j w(t)dt=(j!\log n+O_j(1))/n^{j+1}.
\]
可用 beta 积分及其导数得到。左端相应积分 \(\int t^j h^{n+1-j}w=O_j(n^{-j-1})\)，因为 w 在 0 附近有界。

## 舍入的边界条件

额外规定 U 在 0 至少消失 r 阶，且在 1 固定至 r 阶的整数 Taylor 系数，取最后一项为 \(bL_r-\lambda/r\)。可先用整数多项式同时满足两端约束，因为 \(t^r,h^{r+1}\) 在整数多项式环互素。还可使 A 为任意指定的整数。事实上先取端点特解 \(U_0\)，\(a-A(U_0)\) 为有理数，增加 \(t^i h^j,\ i\ge r,\ j\ge r+1\) 的整数倍可调 A，因其 A 值为 \(-1/(j\binom{i+j}i)\)，可取 j 为所需分母的倍数。为使校正次数与 a、b 无关，取次数至多 \(2r\) 的端点特解，则所需分母整除 \(\mathrm{lcm}(1,\ldots,2r)\)。

在 \(F_j=t^j h^{n-j}\) 下，可变范围为 \(r\le j\le n-r-1\)，仍可用[相邻向量](gamma_cm_dickmanround_zh.md) \(E_j\) 舍入。以下均用未除二项式系数的原始系数。令 \(e_j\) 是 U 的舍入误差，则两端可变范围首末处为 \(O_s(1)\)，其他可变项为 \(O(n)\)，范围外为零。于是 \(\mathcal L\) 的误差
\[
 (i-1)e_{i-1}-(n+2-i)e_{i-2}-e_i
\]
全局为 \(O(n^2)\)，在左右两端距离 j 处，\(j<r\) 时为零，\(j=r,r+1\) 时分别为 \(O_s(1),O_s(n)\)。
## 逐项留出舍入余量

以下构造实多项式。用[光滑逼近](gamma_cm_dickmanbern_zh.md)取 W 近似 \(U_*\)，使其在左端至 \(r-1\) 阶和右端至 r 阶完全吻合，并保持 \(A(W)=\gamma\)。这是有限个连续线性条件，可对更高阶导数作同样的 Chebyshev 截断和固定次数修正。对任意固定 L，\(\mathcal LW\) 的归一化系数均为 \(O(n^{-L})\)，且在两端距离小于 r 处全零。下文取 L 大于 \(D+4r+10\)。

令 \(J=2r+2\)。对固定 \(s\le j\le J\)，设
\[
 a_i=[h^i](U_*/t^{n-j}),\quad M=(j+1)a_{j+1},\quad
 Z_j=M^{-1}\left(t^{n-j}\sum_{i=0}^j a_i h^i-W\right).
\]
这里 \(a_i\sim n^i/i!\)。有 \(Z_j(1)=0\)，并且
\[
 \mathcal L Z_j=t^{n+1-j}h^j-\frac{\sum_{i=0}^j a_i}{M}t^{n-j}h^{j+1}-\mathcal LW/M .
\]
理由是截断前的齐次方程使前 j 项消失，下一项为 M，提取 \(t^{n-j}\) 后括号次数至多 \(j+1\)，在 0 处取值为负系数和。第二项的因子为 \(O_s(1/n)\)。

左端用 \(-F_j\)，其像在位置 \(j,j+1,j+2\) 的原始系数为 \(1,-j,n-j\)。取
\[
 U_1=bW+\lambda Z_s+
 \sum_{j=r}^J C_j n^{\min(j-r,2)}(Z_j-F_j).
\]
依次选择固定正数 \(C_j\)，足以超过相应位置的舍入误差界和上一个位置产生的负贡献。左、右两端的这些项在大 n 时互不相交，W 的误差在固定位置由 L 的选择可忽略。故两端距离 r 到 J 处均留出了严格余量。右端距离 s 处系数为 \(\lambda\)，且 U 的左右 Taylor 条件满足。由正积分估计，
\[
 A(U_1)-b\gamma=\frac{\lambda s!\log n+O_s(1)}{n^r}.
\]

## 中间部分与精确调节

取固定多项式 \(Y=-t^r h^{r+1}(1-t/2)^k\)，k 充分大。其像为 \(t^r h^r\) 乘严格正多项式。事实上去掉正因子 \((1-t/2)^k\) 后括号为
\[
 h^2-rt h+(r+1)t^2+\frac{k t^2 h}{2-t}.
\]
两端本已为正，中间由最后一项保证。故 \(A(Y)>0,\ B(Y)=0\)，其高次 Bernstein 展开在第 i 处的原始系数下界为常数乘 \(\binom{n+1-2r}{i-r}\)，对 \(r\le i\le n+1-r\) 成立。这是因为固定正多项式的归一化系数一致趋近网格取值。

最后取 \(U=U_1+(a-A(U_1))Y/A(Y)\)。按假设选 \(C_s\) 充分大，Y 的系数至少是 \(n^{-r}\)。在距两端均大于 J 的位置，所增原始系数至少为常数乘 \(n^{J+1-2r}=n^3\)，足以压过舍入和两端附加项剩余的 \(O_s(n^2)\) 误差。W 的误差也被压过，因为归一化后新增量在这些位置至少为常数乘 \(n^{-3r}\)。四舍五入保持 A 及两端条件，得到整系数解。
[整数与有理数核验](verify_gamma_cm_dickmanjetround.py) 在 \(0\le s\le24\) 检查端点阶乘条件，以及 425 个修正多项式和 250 次舍入误差。
