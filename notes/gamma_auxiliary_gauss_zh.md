# 一次矩在有限域高斯和上的实际 Galois 作用

设 \(0<r_i<1\) 有理，\(a_i\) 为整数且 \(a_i r_i\in\mathbb Z\)，所有 \(a_i\) 均被 \(L\) 整除，令 \(s=\sum a_ir_i\)。取各个分母和 \(L\) 的公倍数 \(D\)，素数 \(q\equiv1\bmod D\)。选取 \(\mathbb F_q^\times\) 的生成元 \(g\)。令 \(\chi_r(g)=\exp(2\pi i r)\) 并记
\[
 G(r)=\sum_{x\in\mathbb F_q^\times}\chi_r(x)\zeta_q^x,\quad
 U=\prod_iG(r_i)^{a_i/L},\qquad J=U^L,\quad K=\mathbb Q(\mu_D).
\]
每个高斯和的绝对值为 \(\sqrt q\)，故负幂有定义。

## 一个精确的有限层扩张

在 \(K(\zeta_q)/K\) 中，取 \(\sigma_c(\zeta_q)=\zeta_q^c\)。变更求和变量即得
\[
 \frac{\sigma_{g^j}U}{U}=\exp(-2\pi i js/L).
\]
因此 \(J\in K\)，\(K(U)/K\) 为次数 \(L/\gcd(L,s)\) 的循环扩张，且
\[
 J\equiv G(1/L)^{Ls}\pmod{(K^\times)^L}
\]
对 \(L>1\) 成立，因为 \(U/G(1/L)^s\) 在 \(K\) 上不变。特别是[最小量级乘积](gamma_auxiliary_optimal_zh.md)给出准确的 \(L\) 阶，任意两个一次矩相同的乘积在此商中相同。各个 \(G(r_i)^{a_i}\) 亦可写为 Jacobi 和、有理数和单位根之积，利用 \(G(r)G(t)=J(r,t)G(r+t)\) 逐次消去，最后用 \(G(r)G(-r)=q\chi_r(-1)\)。

这也计算了各个 \(K\) 中位于 \(q\) 上方的素理想处的赋值。取嵌入使 \(\chi_r(x)\bmod q=x^{-v(q-1)r}\) 对分母整除 \(D\) 的 \(r\) 成立，\(v\) 为模 \(D\) 的单位。对 \(r\ne0\bmod1\)，令 \(h=(q-1)\{vr\}\)。用 \(\lambda=\zeta_q-1\) 展开 \(G(r)\)，第 \(k\) 项的系数模 \(q\) 为
\(\sum_{x\ne0}x^{-h}\binom xk\)。
它在 \(k<h\) 时为零，在 \(k=h\) 时为 \(-1/h!\)。由 \(v_\lambda(q)=q-1>h\) 得 \(v_\lambda(G(r))=h\)。所以在 \(K\) 中取 \(v_\mathfrak q(q)=1\) 有
\[
 v_\mathfrak q(J)=\sum a_i\{v r_i\}=W(v).
\]

## 对实端问题的限制

有限域的作用精确记录一次矩。对两个正整数中心的[相同网格](gamma_auxiliary_uniform_zh.md)，Gamma 递推引入的有理因子是 \(L\) 次幂，代入以上 Kummer 商后无法改变该作用。即使极限的实对数为零，有限层扩张仍可有越来越大的次数。尚须证明有某种比较能利用实端收敛的速度。

## 能否沿固定素数延伸

固定 \(\ell\mid L\)，希望 \(\ell\) 部分的次数趋于无穷。对固定的 \(q\)，即便用 \(\mathbb F_{q^f}\) 并以迹定义加性特征，乘性特征值所在域再加入 \(\zeta_q\) 后的相对次数也至多 \(q-1\)。所以此法必须改变 \(q\)。

若 \(q\) 随层变化，且要求同一绝对 Galois 群上的这些循环特征相容，记第 \(n\) 层的特征为
\(\rho_n:\widehat{\mathbb Z}^{\times}\to\mathbb Z/\ell^n\)
并假定它由有限多个 \(q\ne\ell\) 的模 \(q\) 单位群给出。这些特征在 \(\ell\) 分量上都平凡。在任意固定的 \(q\) 分量上，相容性要求它们共同给出 \(\mathbb F_q^\times\to\mathbb Z_\ell\)，必为零。由有限支撑子群稠密及连续性，全部相容特征均为零。即使允许任意 \(q\) 次幂模数，\(q\ne\ell\) 的主单位群是 pro-\(q\) 群，结论相同。这里考虑的是在各个加性分圆域上的特征，未假设无穷大的共同基域中仍有这些非零相对扩张。

对固定奇素数 \(\ell\) 改用模 \(\ell^k\) 的本原 Dirichlet 特征也有一个限制。对 \(k\ge2\)，主单位群是 \(\ell^{k-1}\) 阶循环群，本原性迫使特征在其中的 \(\ell\) 阶子群上非平凡。因此特征值域已含 \(\mu_{\ell^{k-1}}\)，再加入加性特征所需的 \(\ell^k\) 次单位根，相对次数至多为 \(\ell\)。这限制了通过纯加性特征的 Galois 作用获得无界平移的方式。
