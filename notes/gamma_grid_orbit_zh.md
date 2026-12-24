# 同一分母上的多个独立方向

这里借鉴 [OpenAI 的周期论文](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex) 同时考察多个方向的思路。下面的群作用限于有理下标的分布符号。没有假定复数的代数共轭保持解析选定的 Gamma 值。

沿用[整数求导公式](gamma_grid_derivative_zh.md)。固定 \(0<\alpha<1\)，记
\[
 U=\{1\le u\le q^\alpha:(u,q)=1\},\qquad
 B(u)=\prod_{j=1}^m\left(\frac{\Gamma(1-uj/q)}{\Gamma(1+uj/q)}\right)^{a_j},
\quad R(u)=\prod_{j=1}^m\left(\frac{1+uj/q}{1-uj/q}\right)^{a_j}.
\]
对充分大的 \(m\)，所有自变量均为正。设 \(K_m=(m!)^2/((2m+1)q^{2m})\)，\(\sigma_m=(-1)^{m+1}\)。由[对照公式](gamma_grid_control_zh.md)的积分证明，一致有
\[
\begin{aligned}
 \log B(u)&=u\gamma+\sigma_m K_m u^{2m+1}(\zeta(2m+1)+o(1)),\\
 \log R(u)&=u+\sigma_m K_m u^{2m+1}(1+o(1)).
\end{aligned}
\]
这里误差来自 \((1-m^2 q^{2\alpha-2})^{-m}-1=o(1)\)。

若 \(\gamma=a/b\) 且 \(b>0\)，则 \(0<a<b\)。因此 \(Z(u)=B(u)^b/R(u)^a\) 满足
\[
 \log Z(u)=\sigma_m (b-a+o(1))K_m u^{2m+1},\qquad
 0<|Z(u)-1|\le\exp(-(1-\alpha+o(1))(\log q)^2)
\]
对整个 \(U\) 成立。

## 形式秩

令 \(G=(\mathbb Z/q)^\times\)，\(\mathcal X\) 为模 \(q\) 的全部本原奇特征。由[本原特征的计算](gamma_grid_conductor_zh.md)，\(Z(u)\) 的 Gamma 符号在 \(F_\chi\) 下给出 \(-2ba_1\chi(u)\)。有理因子不计。矩阵
\[
 T=(\chi(u)/\sqrt{|G|})_{\chi\in\mathcal X,\ u\in U}
\]
是酉矩阵的子矩阵。其奇异值至多为 1，故
\[
 \operatorname{rank} T\ge \|T\|_{\rm F}^2=\frac{|\mathcal X||U|}{|G|}.
\]
容斥给出 \(|U|=q^\alpha\varphi(q)/q+O(2^{\omega(q)})=q^{\alpha+o(1)}\)。
对每个 \(\ell^a\Vert q\)，本原特征的比例在 \(a\ge2\) 时为 \(1-1/\ell\)，在 \(a=1\) 时为 \((\ell-2)/(\ell-1)\)。因 \(8\mid q\)，每项至少为一半，且二次幂部分允许对半选取奇偶性。故 \(|\mathcal X|/|G|\ge 2^{-1-\omega(q)}=q^{-o(1)}\)。

因此形式秩为 \(q^{\alpha+o(1)}\)。采用[所引奇分布基结论](https://hexagonmath.org/pdf/2612.01638v1) 时，可以抽出这么多个在 \(\overline{\mathbb Q}(\pi)\) 上代数独立的 \(Z(u)\)。

## 全部列的近似正交性

还能进一步证明满列秩。把 \(T\) 的每列归一化到长度 1，记所得 Gram 矩阵为 \(H\)。令 \(X=\lfloor q^\alpha\rfloor\)。有
\[
 \|H-I\|_{\rm op}\le \frac{4X}{q}\,4^{\omega(q)}=q^{\alpha-1+o(1)} .
\]
证明先在所有本原特征上平均 \(\overline{\chi(u)}\chi(v)\)，记为 \(K(u,v)\)。中国剩余定理给出各素数幂平均的乘积。对 \(\ell^a\Vert q\)，局部因子是
\[
 \frac{\varphi(\ell^a)1_{\ell^a\mid v-u}
 -\varphi(\ell^{a-1})1_{\ell^{a-1}\mid v-u}}
 {\varphi(\ell^a)-\varphi(\ell^{a-1})}.
\]
这是从所有特征中去掉低一层提升的特征所得。局部值在同余时为 1，非同余且非零时绝对值为 \(1/(\ell-1)\) 或 \(1/(\ell-2)\)，后者只用于奇素数的一次幂。记 \(r\) 为局部不同余的素数之积，则任何非零项满足 \(q/r\mid v-u\)，并有 \(|K(u,v)|\le 3^{\omega(r)}/r\)。

因奇偶两类恰好等分，\(H_{uv}=K(u,v)-K(u,-v)\)。固定 \(u\)，对 \(v\ne u\) 及这两个符号分别考察差值，均为非零且绝对值至多 \(2X\) 的整数。第一类差值有正负两侧，各长至多 \(X\)，第二类只有一侧，长至多 \(2X\)。所以固定 \(r\) 时两类总共不超过 \(4Xr/q\) 项。按行求和得到
\[
 \sum_{v\ne u}|H_{uv}|\le \frac{4X}q\sum_{r\mid\operatorname{rad}(q)}3^{\omega(r)}
 =\frac{4X}q\,4^{\omega(q)} .
\]
对角为 1，行和界即得结论。因此对充分大的 \(q\)，整个 \(U\) 都可以使用。上述论证还给出所有奇异值的一致下界。相同估计适用于下文的对照组。

## 同时逼近也有对照组

取 \(W(u)=B(2u)B(u)^{-2}\)。一次矩为零，不需要假定 \(\gamma\) 有理。上面的误差估计对 \(2u\) 仍然成立，给出
\[
 \log W(u)=\sigma_m (1+o(1))2^{2m+1}K_m u^{2m+1}.
\]
因为 \(2m+1=O(\log q)\)，仍有相同的 \((\log q)^2\) 指数上界。又 \(F_\chi\) 消去 \(B(2u)\) 的全部项，故同一个矩阵给出相同的秩下界。这个例子表明，若想排除假设中的同时逼近，必须使用比本原特征投影的秩更细的信息。
