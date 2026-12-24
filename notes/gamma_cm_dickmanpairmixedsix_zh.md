# 用第六列处理单位项的对数

沿用[四倍区间](gamma_cm_dickmanpairmixedfourcut_zh.md)中的 \(b=(1,2,4),c=(1,-2,1)\)。固定有理数 \(\rho\)，记
\[
 \ell_\rho(z,T,v)=\sum_i c_i e^{-b_i}v_i/b_i
 -z\sum_i c_i\operatorname{Ein}(b_i)
 -T(\operatorname{Ein}(1)-\rho).
\]
给定 \(0<\epsilon<1/4,\ M=\lfloor(4-\epsilon)a\rfloor\)，考虑非零有理向量 \(Z=(z,T,v_1,v_2,v_3)\)，实高度（坐标绝对值最大值）及 2 处分母均至多 \(e^{Ca}\)。对每个奇素数要求
\[
 (M-1)!z,\ T\in\mathbb Z_p,\qquad
 v_i-(z+\mathbf1_{i=1}T)F_i(1)\in a!\mathbb Z_p,\qquad
 F_i(x)=\sum_{j\ge0}j!(-b_i x)^{-j}.
\]
则对充分大的 \(a\)，
\[
 |\ell_\rho(Z)|>\exp(-a\log a+Ca).
\]
这里 \(F_i(1)\) 只在素数进域使用。结论对固定 \(\rho,C,\epsilon\) 成立。

## 双端多项式

记 \(D=\exp(a\log a)\)，\(\delta=\epsilon/10,\ L=\lceil a/\sqrt{\log a}\rceil\)，取
\[
 u=M-3a+5\lfloor\delta a\rfloor+L,\quad
 h=a+u,\quad r=M-u,\quad k=u+\lfloor\delta a\rfloor .
\]
于是 \(0<u<k<h,\ u/a=1-\epsilon/2+o(1)\)，且 \(3h-r+2u-5k=L\)。

取多项式行 \(R=(P_0,P_*,P_1,P_2,P_3,Q)\)，要求
\[
 A=P_0+\sum P_i F_i=O(x^{-r-1}),\qquad
 B=P_*+P_1F_1=O(x^u)
\]
在无穷远形式成立。取 \(P_i\ (1\le i\le3)\) 次数至多 \(h\)，\(P_0\) 及 \(P_*\) 的高次部分按消去非负次（分别是高于 \(u\) 次）的条件决定，\(P_*\) 的低次部分与 \(Q\) 次数至多 \(u\)。在原点再要求
\[
 R(x)=H(x)\Lambda(x)+O(x^k),
\]
\[
 \Lambda=\left(-x\sum c_i\operatorname{Ein}(b_i x),
 -x(\operatorname{Ein}(x)-\rho),
 (c_i e^{-b_i x}/b_i)_{1\le i\le3},x\right).
\]
可用 \(H=e^x P_1\) 消去比例因子，留下 \(5k\) 条方程。加上 \(A\) 的 \(r\) 条负次幂方程，比 \(3(h+1)+2(u+1)\) 个变量少 \(L+5\) 条。

所有未知多项式在 \(x^j/j!\) 基中取系数。由[四行的系数估计](gamma_cm_dickmanpairmixedfourcut_zh.md)，正次幂方程乘以对应阶乘，负次幂方程除以对应阶乘后，清分母得到大小 \(e^{O_\rho(a)}\) 的整数矩阵。具体地，非负部分由逆二项式系数及 2 的幂控制，\(\operatorname{Ein}\) 项只再引入最小公倍数，指数乘积在阶乘基中用二项式系数卷积。因此抽屉原理给非零解，所有列的阶乘基系数至多 \(D^{o(1)}\)。原始自由系数可取为整数。

## 保持两端的行操作

令 \(\theta=x\,d/dx\)，定义
\[
 \mathcal DR=\left(\theta P_0-x\sum b_iP_i,\
 \theta P_*-xP_1+Q,\
 ((\theta+1+b_i x)P_i)_{i=1}^3,\ \theta Q\right).
\]
因 \(\theta F_i=(1+b_i x)F_i-b_i x\)，形式余项变为 \(\theta A,\theta B+Q\)。实端有 \(\mathcal D\Lambda=\Lambda\)，第二列正是靠第六列抵消额外的 \(-x\)。故任意次迭代都保留两端条件，原点比例因子变为 \((\theta+1)^jH\)。

## 不退化性

若某个 \(P_i\)（\(1\le i\le3\)）为零，则因对应的 \(\Lambda_i(0)\ne0\)，所有列均被 \(x^k\) 整除。此时 \(A\) 的第 \(-m\) 次系数除以 \(m!\binom{m+k}k\)，得到至多两项 \((-1/b_i)^m\) 乘次数至多 \(h-k\) 的多项式之和。这是因为 \(\binom{m+j}j/\binom{m+k}k\) 在 \(j\ge k\) 时是次数 \(j-k\) 的多项式。因 \(r>2(h-k+1)\)，常系数递推迫使所有 \(P_i=0\)。这时 \(P_0=0\)，而 \(P_*,Q\) 次数至多 \(u<k\)，也须为零，矛盾。

若 \(Q=0\)，从 \(xH=O(x^k)\) 得到其余五列都被 \(x^{k-1}\) 整除。取这五列前五个迭代行的行列式。它非零，理由与[五行论证](gamma_cm_dickmanpairmixedfive_zh.md)相同，形式 Wronskian 的对象为 \(A,B,xP_i E^{b_i}\)。其中 \(A,B\) 的常数线性无关性由负次系数的互异底数给出。这个多项式在零点的阶至少为 \(5(k-1)\)，在无穷远用 \(A,B\) 换列后次数至多 \(3h+10-r-1+u=5k+L-u+9\)，矛盾。

现取前六个迭代行的行列式 \(\Delta\)。形式换列后对应
\[
 A,\quad B+Q\log x,\quad xP_i E^{b_i}\ (1\le i\le3),\quad Q .
\]
此处 \(\theta E=xE\)，\(\log x\) 是导数为 1 的形式变量。可在 \(\mathbb C(\log x)((x^{-1}))((E))\) 中验证常数域为 \(\mathbb C\)。非零 \(E\) 次幂用最高 \(x\) 次比较排除，余下每个 \(x^j\) 的系数需要满足 \(f'+jf=0\)，有理函数解只有 \(j=0\) 时的常数和各阶的零解。因此 Wronskian 判据适用。含对数的一列可由对数系数分离，\(A\) 有非零负次项而 \(Q\) 是非零多项式，后三个指数方向互异，故 \(\Delta\ne0\)。

原点用第三列消去其余五列的共同方向，得 \(\operatorname{ord}_0\Delta\ge5k\)。在无穷远仅用 \(A,B\) 换列，得
\[
 \deg\Delta\le3h+15-r-1+2u=5k+L+14 .
\]
所以在 1 的零阶至多 \(L+14\)，前 \(L+20\) 行在 1 张成六维。选择 \(j\le L+19\) 使 \((\mathcal D^j R)(1)\) 与 \((Z,0)\) 的配对非零。

## 两端比较

将配对乘 \(h!4^h\)，得非零有理数 \(J_0\)，多项式行已为整系数。在奇素数处，\(A\) 的贡献乘 \(z\) 后属于 \(h!(r+1)!/(M-1)!\,\mathbb Z_p\)。\(B\) 的负次部分含 \(h!\)，非负部分原来只到 \(u\) 次，每项乘 \(h!\) 后带有 \(h!/(j!)\)（若来自 \(P_1 F_1\)，其非负部分已在高次消去）。对来自 \(P_1 F_1\) 的低次 \(\ell\le u\)，确切的因子为
\[
 \frac{h!}{\ell!}\binom j\ell^{-1}\quad (\ell\le j\le h).
\]
所以所有低次部分均属于 \((h!/u!)/\operatorname{lcm}(1,\ldots,h+1)\,\mathbb Z_p\)。迭代时只需另加 \(\theta^j Q\) 的整数倍，仍满足同一界。因 \(h+r=M+a,\ h-u=a\)，由二项式系数比较与 \(T\) 在奇素数处整，得到
\[
 |J_0|\ge D^{1-o(1)} .
\]
这里 2 处只需利用原行整系数及向量分母限制。其余三列的余项由题设直接带有 \(a!\)。

反设 \(|\ell_\rho(Z)|\le D^{-1+o(1)}\)。迭代 \(j=o(a)\) 次后，在 1 处的比例因子至多 \(D^{o(1)}\)，误差至多 \(D^{-k/a+o(1)}\)。事实上 \(H=e^xP_1\)，原始余项各阶系数至多 \(D^{o(1)}C_1^l/l!\)，从 \(l=k\) 起求和。每次行操作在第 \(l\) 阶只用本阶及前阶，阶乘基中的放大至多 \(C_2(l+1)\)，故 \(j\) 次放大仍可纳入尾界。于是
\[
 |J_0|\le D^{h/a+o(1)}(D^{-1}+D^{-k/a})
 \le D^{1-\delta+o(1)}
\]
与有限处下界矛盾。

## 仍然缺少的条件

取三尺度单位输出，令 \(T=1,\ z=S_3,\ v_i=z+\mathbf1_{i=1}+b_iY_i/c_i\)。由[积分拆分](gamma_cm_dickmanpairmixedsplit_zh.md)，
\[
 \ell_\rho(Z)=\rho+\sum_{i,d}w_{id}A_d(b_i)-\sum_{i,d}w_{id}B_d(b_i).
\]
因此 \(M\le(4-\epsilon)a\) 时，任何给定的有理数 \(\rho\) 最终均不可能由高度 \(e^{O(a)}\) 的单位输出精确实现为 \(-\sum wA_d\)，甚至不能相差 \(e^{O(a)}/a!\) 以内。这一步无须假设 \(\gamma\) 有理。

若假设 \(\gamma=\rho\)，结论只排除了低于四倍的这类高精度构造。[四倍以上的构造](gamma_cm_dickmanpairmixedfourcut_zh.md)没有落在被排除的区间内。因此尚未得到矛盾。

## 有理数复算

[六列复算](verify_gamma_dickmanpairmixedsix.py)直接检查两端消失阶、阶乘因子和在 1 处的秩。在 \(5\le a\le13\) 的 144 组参数中，所取自由解有 32 组出现零列，这些组没有进入满秩检验。在 \(18\le a\le20\) 的 48 组中 \(u\ge16\)，次数差 \(3h+2u-r-5k\) 为 0 或 1，全部通过，最高只用到五阶导数。有限核验只检查代数步骤，不能取代渐近估计。
