# 多组齐次变量与两个选定坐标

取固定个数 \(d\) 的不同正整数 \(1=s_1<\cdots<s_d\)，\(x=2^\ell,\ N=4x\)。整数 \(c_i\ne0\) 可以依赖 \(x\)，要求 \(\log\max|c_i|=O(x)\)，\(\sigma=\sum c_i\ne0\)。对[三阶截断比值](gamma_cubic_bessel_zh.md)，以下研究推导给出
\[
 \log\operatorname{den}\left(\sum_{i=1}^d c_i R(s_i x)\right)\ge(6-o(1))x\log x.
\]
这一估计与固定尺度个数无关，特别适用于 \(C(x)\)。采用[分级逼近](gamma_cubic_bessel_graded_zh.md)的思路，将选择坐标的行也设为变量。

## 辅助多项式与条件数

记[修正导数列](gamma_cubic_bessel_reduced_zh.md)为 \(U_i,V_i\)，系统矩阵为 \(T_i\)。引入独立的三维行变量 \(t_i\)，记
\[
 A=\prod_i t_i U_i,\qquad B=\sum_i c_i(t_i V_i)\prod_{j\ne i}t_j U_j .
\]
取微分算子 \(\mathscr D=\theta-\sum_i(t_i T_i)\partial_{t_i}\)。有 \(\mathscr D A=0,\ \mathscr D B=\sigma A\)。故对 \(pA+qB\) 的递推为
\[
 (p,q)\longmapsto(\mathscr Dp+\sigma q,\mathscr D q).
\]

固定充分大的整数 \(D\)，令 \(E_D\) 为每一组 \(t_i\) 上均齐次 \(D\) 次的空间，\(M=\dim E_D=\binom{D+2}2^d\)，\(M_-=\dim E_{D-1}\)。取 \(p,q\) 的各次系数在 \(E_D\)。记 \(k=2M,\ h=2M-M_-\)。映射
\[
 E_D^2\longrightarrow E_{D+1},\qquad(p,q)\mapsto pA+qB
\]
在 \(z=0\) 秩为 \(h\)。因为 \(A(0)=\prod t_{i,0}\)，而 \(B(0)\) 与其互素，核是 \((B(0),-A(0))E_{D-1}\)。在有理函数的形式幂级数域上也有同样的核维数，理由是秩不能下降，且已有 \(M_-\) 个独立核向量。因此选取在零点独立的 \(h\) 个输出坐标，强制它们消失至 \(L\) 阶即保证全部输出消失至 \(L\) 阶。事实上其余行通过一个在零点为单位的子式可表示为选定各行的解析线性组合。

令 \(\tau=k/h,\ m=\lfloor N/\tau\rfloor,\ \eta=(\log x)^{-1/2},\ L=\lfloor(\tau-\eta)m\rfloor\)。以 \((m!/j!)^3\) 作为第 \(j\) 次系数的因子，同前文构造 \(z\) 次数至多 \(m\) 的非零整数对 \(p,q\)，使 \(pA+qB=O(z^L)\)。未知数 \(k(m+1)\)，条件 \(hL\)。清分母后的系数对数高度为 \(O_{D,d,s}(x)\)，所以去掉权因子的辅助系数对数高度为 \(O_{D,d,s}(x/\eta)=o(x\log x)\)。

## 递推的满秩性

对每组取基本矩阵 \(\theta Y_i=T_i Y_i\)，以 \(t_iY_i^{-1}\) 代替 \(t_i\)，记替换后的多项式为 \(\widetilde p,\widetilde q\)。则上述递推变成对
\[
 (\widetilde p+\sigma\log z\,\widetilde q,\ \widetilde q)
\]
逐系数作 \(\theta\) 求导。

若 \(q\ne0\)，则 \(\widetilde q\) 的 \(M\) 个系数在复常数域上线性无关。由[不同正尺度的微分 Galois 群](gamma_ein_hp_tensor_sl3_zh.md)，可作 \(Y_i\mapsto Y_i g_i,\ g_i\in SL_3\) 的全部独立变换。这使 \(\widetilde q\) 变为 \(\widetilde q(t_i g_i^{-1})\)。若有非零常数线性泛函消去它，也消去整个轨道，而各组独立的对称幂外张量积为不可约表示。也可由对角环面分离各单项式，再用初等剪切将次数从一个变量转到另一变量，直接得到不可约性。由于 \(\log z\) 在这些基本矩阵生成的域上超越，成对的 \(2M\) 个系数也线性无关。

若 \(q=0\)，同样说明 \(\widetilde p\) 的 \(M\) 个系数线性无关。由 Wronskian 判据，前 \(M\) 个递推行在第一块满秩。它们乘 \(A\) 后消失至 \(L\) 阶，因 \(A(0)\ne0\) 且多项式环无零因子，各行本身均被 \(z^L\) 整除。这与 \(p\ne0,\ L>m\) 矛盾。

故前 \(k\) 行的展开行列式非零。由零点处的 \(h\) 个独立输出坐标，它被 \(z^{hL}\) 整除，次数至多 \(km+k(k-1)/2\)。如[张量秩论证](gamma_cubic_bessel_tensor_zh.md)，在 \(z=x^3\) 可从行号至多 \(o_D(m)\) 的行中取满秩的一组。

## 选定坐标

将 \(t_i\) 全部取为 \((1,0,0)\)，代入后的整数二元行仍张成二维空间。它们的坐标绝对值至多 \(x^{3m}\exp(o_D(x\log x))\)。每步 \(\mathscr D\) 在加权范数上放大至多 \(O_{D,s}(m+i+x^3)\)，且第 \(i\) 次迭代的第一项为 \(\mathscr D^i p+i\sigma\mathscr D^{i-1} q\)，所以 \(\sigma\) 只引入一次。

将 \(A,B\) 的各因子分别截到 \(4s_i x\)，代入 \(x^3\) 和上述各行变量，得到 \(\widehat A,\widehat B\)。则 \(\widehat A\) 为二进单位，\(\widehat B/\widehat A=3\sum c_i R(s_i x)\)。辅助行在这两数上的内积赋值至少为 \(3L\ell-O_{D,s}(x)\)，因为全部截断都保持前 \(L\) 项。

设 \(\sum c_iR(s_i x)=a/b\) 既约，取一个与 \((-3a,b)\) 线性无关的辅助行，二阶行列式的赋值仍至少为 \(3L\ell-O_{D,s}(x)\)。用 \(\log\max(1,|a/b|)=O(x)\) 即得
\[
 \log b\ge3(L-m)\log x-o_D(x\log x)
 =\left(6\frac{M_-}{M}-o_D(1)\right)x\log x .
\]
因 \(M_-/M=(D/(D+2))^d\)，先固定 \(D\) 再令其增大即得结论。特别对消去对数的 \(C(x)\)，结合[相位下界](gamma_cubic_bessel_phase_zh.md)得到
\[
 \log\big(\operatorname{den} C(x)\cdot |C(x)-\gamma|\big)
 \ge (6-o(1))x\log x .
\]

[有限域检验](verify_gamma_cubic_bessel_multigraded.py)对 \(d=1,\ 1\le D\le4\) 及 \(d=2,\ 1\le D\le2\) 检查零点映射的秩 \(h\)。用一组指定的测试多项式递推，在 \(z=512\) 处展开行秩为 \(k\)，取全部 \(t_i=(1,0,0)\) 后秩为二。测试多项式未强制高阶消失，检验只涉及递推和坐标映射。

## 全部正整数尺度

分母下界仍适用于任意趋于无穷的正整数 \(x\)。只需对每个 \(p\mid x\) 分别估计同一个二阶行列式。代入 \(z=x^3\) 时 \(\widehat A\) 在这些位置均为单位，因为 \(v_p(n!)<n\) 对 \(n\ge1\) 成立。截断乘积的系数只涉及总下标至多 \(Mx\) 的项，此处 \(M=4\sum s_i\)。每项的阶乘分母整除 \(((Mx)!)^3\)，每项至多含一个调和数。因此该行列式的赋值至少为
\[
 3Lv_p(x)-3v_p((Mx)!)-\lfloor\log_p(Mx)\rfloor.
\]
按 \(\log p\) 加权求和，后两项合计 \(O_M(x\log\log x)\)，如[单尺度估计](gamma_cubic_bessel_den_zh.md)。实数端估计不变，故所得主项仍为 \(6x\log x\)。

这条推广没有给出任意整数上的正弦下界。若 \(x\) 的素因子限于固定有限集合，则[相位估计](gamma_cubic_bessel_phase_zh.md)中将二进坐标型换为该集合内全部有限位的坐标型，仍有 \(\prod_{p\in S}|x|_p=1/x\)，故正弦下界也保持。
