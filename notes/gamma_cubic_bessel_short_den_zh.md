# 三阶截断分母主项的单端推导

这里用[不同倍数问题](gamma_cubic_bessel_pair_gcd_zh.md)中的最小化方法简化[两端证明](gamma_cubic_bessel_two_ends_zh.md)。所有记号沿用后者，取 \(d\ge2\)，放开 \(s,b\) 次数限制。目标为
\[
 \log\operatorname{den}R(x)\sim 12x\log x.
\]

## 行空间与次数

用 \(C_i=\binom{i+4}4\) 表示五元齐次 \(i\) 次式的维数。令 \(J\) 是 \(pA_*+qB_*\) 的输出丛。对任意点，\(A_*,B_*\) 作为线性式均独立，因为在原点它们是 \(t_0,-t_1\)，在其他点 \(s,b\) 的系数提供可逆子矩阵。故在射影直线上有正合列
\[
 0\to\mathcal O(-2N)^{C_{d-2}}
 \xrightarrow{(B_*,-A_*)}\mathcal O(-N)^{2C_{d-1}}
 \to J\to0 .
\]
特别地，记高度为次数的相反数，则
\[
 \frac{\delta(J)}{N\dim J}
 =\frac{2(C_{d-1}-C_{d-2})}{2C_{d-1}-C_{d-2}}
 =\frac8{d+7}.
\]

取 \(J\) 中非零微分稳定子空间 \(Y\) 使 \(\rho=\delta(Y)/(N\dim Y)\) 最小。这样的空间只有有限个。根据两端证明的分解，在 \(t,A_*,B_*\) 坐标中第 \(j\) 层等于
\[
 \operatorname{Sym}^{d-j}(t)\otimes
 \operatorname{span}\{A_*^{j-l} B_*^l:0\le l<r_j\},\qquad 0\le r_j\le j+1 .
\]
这是因为对数平移的无穷小作用 \(A_*\partial_{B_*}\) 在该二元齐次空间中只有一个 Jordan 块。每个非零空间在 \(t=(1,0,0),s=b=0,z=x^3\) 处都有非零取值。

## 构造与整除

固定 \(d\)，取 \(M=2N-1,\ L=\lfloor(2-\rho-1/\sqrt{\log N})N\rfloor\)。扭曲 \(M\) 后，核是若干份 \(\mathcal O(-1)\)。因此 \(J(M)\) 的全局截面与 \(z\) 次数小于 \(N\) 的输入对一一对应。在 \(Y\) 中要求原点消失 \(L\) 阶，由 Riemann–Roch 至少有
\[
 (M+1-L)\dim Y-\delta(Y)\ge N\dim Y/\sqrt{\log N}
\]
个独立解。将输出中的 \(s,b\) 换成 \((y-tU)/E,(w-tV)/E\)，乘 \(E^d\) 后直接令禁止的单项式系数为零，从而实现 \(Y\) 的约束。

对第 \(j\) 次输入置权 \((N!/j!)^3\)。总次数 \(l\) 的方程乘
\((l!/N!)^3 D^{d+1}\)，其中 \(D=\operatorname{lcm}(1,\ldots,N)\)。所得矩阵含多项式系数的三次方与已清分母的调和数，元素大小至多 \(\exp(O_d(N))\)。抽屉原理给出非零解，去权后整数大小至多 \(\exp(o_d(N\log N))\)。

由输出递推张成空间 \(Y'\) 的维数记为 \(h'\)。前 \(h'\) 个输出的外积在 \(x^3\) 处消失阶至多
\[
 h'(M-L)+\binom{h'}2-\delta(Y')
 \le h'N/\sqrt{\log N}+O_d(1).
\]
故至多 \(o_d(N)\) 次递推可取到非零值。以 \(D^d\) 整化输入后记其代值为 \(P,Q\)。递推中 \(H_N\) 只在降低 \(b\) 次数时出现，故这已足够。与两端证明一样有
\[
 \log\max(|P|,|Q|)\le 3N\log x+o_d(N\log N).
\]
对 \(F=(N!)^3A(x^3),\ G=3D(N!)^3 B(x^3)\)，整数 \(Z=DPF+QG\ne0\) 可被 \(x^{3L}\) 整除。令 \(c=\gcd(F,G)\)。因 \(A(x^3)\) 在每个 \(p\mid x\) 处均为单位，\(\log\gcd(c,x^{3L})=O(N\log\log N)\)。故
\[
 3L\log x-o_d(N\log N)
 \le\log(|Z|/c)
 \le\log(F/c)+3N\log x+o_d(N\log N).
\]
利用 \(F/c=\operatorname{den}(3DR(x))\)，得到归一化分母对数的下极限至少为 \(1-8/(d+7)\)。令 \(d\to\infty\) 得主项。这里与阶乘公因子的反向估计也可以省去。
