# 平移参数给出的最短关系指数

这是需要独立复核的研究推导。沿用[原点系统](gamma_ein_hp_uniform_zh.md)，设
\[
 U=P(1)-cQ(1),\qquad V=(\theta P)(1)+Q(1)-c(\theta Q)(1),\qquad F=n!.
\]
对任意 \(c\in[0,1]\cap\mathbb Q\)，允许随 \(n\) 改变，只要 \(\log\operatorname{den}(c)=o(n\log n)\)，则最小非零整数关系 \(a+bU+dV=0\) 的最大范数满足
\[
 \rho_n(c)=F^{1/2+o(1)}.
\]
上界由抽屉原理，以下推导下界。参数思路与[有理投影](gamma_ein_hp_projection_zh.md)相关，所需原点消失阶在[插值差分论证](gamma_hp_krylov_zh.md)中给出。

## 选择辅助行

固定 \(r\ge2\)，写 \(D=3r+1,\ q=r+1\)。取固定 \(0<\lambda<q/(2r)\)，\(m=\lfloor\lambda n\rfloor,\ L=\lfloor Dm/q-\delta n\rfloor\)，其中 \(\delta>0\) 充分小。对
\[
 H=A+B(P+tQ)+C(\theta P+Q+t\theta Q)
\]
要求 \(\deg_z\le m\) 作用于 \(A,B,C\)，其 \(t\) 次数分别至多 \(r,r-1,r-1\)。令 \(z^L\mid H\)。未知量个数 \(D(m+1)\)，方程至多 \(qL\) 个。各行分量写成 \(\sum i!b_i z^i\)，其中 \(b_i\) 是整数系数的参数多项式。按[阶乘卷积](gamma_ein_hp_uniform_zh.md)将第 \(j\) 项除以 \(j!\) 并乘 \(\operatorname{lcm}(1,\ldots,n+m+1)^2\)，得到绝对值为 \(e^{O(n)}\) 以内的整数矩阵。抽屉原理给出非零解，归一化系数绝对值至多 \(e^{O_{r,\lambda,\delta}(n)}\)。

令 \(l=L-m-1,\ k=2m+2-l\)。有
\[
 l=(2r\lambda/q-\delta)n+O(1),\quad
 k=(2\lambda/q+\delta)n+O(1).
\]
故 \(l>(r-1)k+\Omega(n)\)，且 \(n>rk+\Omega(n)\)。由[最高参数项估计](gamma_hp_krylov_zh.md)，\(H\) 的 \(t^r\) 项非零。
## 递推的秩

置 \(\partial=z^2 d/dz,\ \mathcal D=\partial+z\partial_t\)。令 \(p=(A,B,C)\) 展开为长度 \(D\) 的系数行，递推一次给
\[
 (\mathcal D A-C,\ \mathcal D B-n^2z C,\ \mathcal D C+z B+(1+2nz)C).
\]
相应 \(H\) 变为 \(\mathcal D H\)，由 \(t=u+\log z\) 时 \(P+tQ\) 满足非齐次二阶方程立即可见。写 \(p_{i+1}=\partial p_i+p_i M\)，\(M\) 为次数至多一的整数矩阵。

基本矩阵 \(W\) 可用任意行 \(p\) 与其各列的配对来描述。第一组取
\(H(z,u+\log z)\) 的 \(q\) 个 \(u\) 系数。另两组对齐次解 \(f=Q,R\) 各取
\[
 B(z,u+\log z)f+C(z,u+\log z)\theta f
\]
的 \(r\) 个 \(u\) 系数。这里 \(R\) 是[五维系统](gamma_ein_hp_uniform_zh.md)中满足 \(Q\theta R-R\theta Q=E_*=z^{2n}e^{-1/z}\) 的形式解。由递推公式 \(\partial W=MW\)。末组各列除去 \(E_*\) 后得到 \(W_0\)，它与逆矩阵均在 \(\mathbb C(\log z)[[z]]\) 中。事实上参数平移在各多项式空间上的行列式为 1，余下的块三角矩阵有常数对角块和 \(r\) 个行列式为 1 的二阶块。

若轨道秩为 \(d\)，取前 \(d\) 行组成 \(C_*\)，则 \(\partial(C_*W)=U_*(C_*W)\)，\(U_*\) 为有理矩阵。第一组的 \(q\) 个配对值在常数域上线性无关，因为作为 \(\log z\) 的多项式次数依次为 \(r,\ldots,0\)，首项不为零。它们满足由第 \(d\) 行相关性给出的同一 \(d\) 阶标量方程，故 \(d\ge q\)，且前 \(d\) 阶导数组成的矩阵在这些列上满列秩。此处只需带对数的有理函数域，亦可在正实轴上使用解析函数的 Wronskian 判据。
每个非零满阶子式满足同一方程 \(\partial f=\operatorname{tr}(U_*) f\)。比较 \(E_*\) 次数，所有这些子式只差非零常数，因带对数的 Laurent 级数的 \(\theta\) 对数导数没有 \(z^{-1}\) 项。可取一个子式包含第一组的全部列，其余列除去 \(E_*\) 后在零点正则（允许对数）。第一组每列均含 \(z^L\)，因为 \(\mathcal D\) 保持该整除性。因此 \(C_* W_0\) 的所有满阶子式的阶至少 \(qL\)，用 \(W_0^{-1}\) 乘回得到
\[
 qL\le dm+d(d-1)/2.
\]
取 \(q\delta<\lambda\)，必有 \(d=D\)。

## 取值与高度

前 \(D\) 行的行列式原点阶至少 \(qL\)，在 1 处阶至多 \(Dm+D(D-1)/2-qL\le q\delta n+O_r(1)\)。对行列式反复施行 \(\partial+\operatorname{tr}M\) 并用逐行替换公式，知递推至 \(J=q\delta n+O_r(1)\) 阶的行在 1 处张成 \(D\) 维。然后代 \(t=-c\)，投影满射给出三维张成。

投影行统一乘 \(\operatorname{den}(c)^r\) 后为整数行，高度至多
\[
 m!\,e^{O_{r,\lambda,\delta}(n)}n^{2J}F^{o(1)}
 \le F^{\lambda+2q\delta+o(1)}.
\]
与 \((1,U,V)^t\) 的内积再乘 \(\operatorname{lcm}(1,\ldots,n+m+1)^2\) 是 \(L!\) 的整数倍。理由是初始 \(H\) 中清分母后所有未消失的项均有此整除性，\(\mathcal D\) 在整系数多项式上保持整性，参数次数不增加。

将目标非零关系与两条投影行补成非零三阶行列式。用内积列代替首列，其绝对值至少为 \(L!e^{-O(n)}\)。故
\[
 \log_F\rho_n(c)\ge (D/q-2)\lambda-(1+4q)\delta-o(1).
\]
依次让 \(\delta\downarrow0,\lambda\uparrow q/(2r)\)，得到下极限至少 \((r-1)/(2r)\)。再取任意大的固定 \(r\)，即得所述指数。

此结论只到阶乘主项。对于真实欧拉常数，若它是有理数，\(e^{-2\sqrt n}\) 这一量级的改变量仍然落在 \(F^{o(1)}\) 内。
[参数递推检验](verify_gamma_hp_half.py)覆盖 \(2\le r\le5\)，每组 \(m=3,5,7\)。检查了插值矩阵的秩、参数最高项、配对递推、阶乘整除和在 1 处的行秩。小样本只检验所选的一行，选用行最简形中最后一个自由变量。\(r=m=3,\ n=14,\ L=9\) 时第一个自由变量对应解的最高参数项确实为零。此时 \(l=5,k=3\)，不满足 \(l>(r-1)k\)，故不在最高项的渐近证明范围内。
