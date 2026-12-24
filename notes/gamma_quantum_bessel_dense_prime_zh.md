# 在保持零阶积分时分离任意高阶矩

设 \(M\sim\eta d\log d,\ D=2d\)。取[连续尺度舍入](gamma_quantum_bessel_dense_round_zh.md)在下标不超过 \(M/4\) 时构造的任一组权重，质量 \(b\ne0\)，整数调和值 \(a\)。则可在下标不超过 \(M\) 上同时保留
\[
 \sum w_j=b,\quad \sum w_jh_j=a,\quad
 \sum w_j\log j=0,\quad \sum w_jj^{-l}=0\quad(1\le l\le D)
\]
及原对数高度上界，还可使下述结论成立。记
\[
 \mathcal P=\{M/3<p<M/2:\ p\text{ 为素数},\ p\equiv2\bmod3\}.
\]
对充分大的 \(M\)，任取至多 \(|\mathcal P|\) 个不同的正整数 \(r\)，[对应积分矩](gamma_quantum_bessel_dense_rank_zh.md) \(J_r\) 在模去 \(\mathbb Q+\mathbb Q\gamma\) 后有理线性无关。若采用 [OpenAI 的 Schanuel 不等式](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)，则这组积分矩在 \(\overline{\mathbb Q}(\gamma)\) 上代数独立。按等差数列素数定理，\(|\mathcal P|\sim M/(12\log M)\)。

## 插入各对下标

用前文 \(c_j=w_j/j^D\) 坐标及 \(C_2(i)=e_{2i}-2^D e_i\)。对每个 \(p\in\mathcal P\) 插入整数向量
\[
 C_2(p)-\sum_{j=1}^{D+1} L_j(p) C_2(j)
\]
其中 \(L_j\) 是连续整数点 \(1,\ldots,D+1\) 的 Lagrange 基。这些插入不改变质量、对数及指定的倒数矩。由前文插值公式，它们的 \(c\) 坐标至多 \(\exp(O(d\log\log d))\)。在实际权重中，各 \(p\) 只出现在 \(p,2p\) 两个下标，权重分别为 \(-(2p)^D,(2p)^D\)。

仍需把调和值改回 \(a\)。只处理新增部分，按前文从大到小消去大素数 \(l>2(D+1)\) 的极点。这一步用 \(C_2((l+1)/2)\) 及其插值修正。因 \(p>M/3\)，\((l+1)/2\le M/2\) 若被 \(p\) 整除就只能等于 \(p\)。但 \(2p-1\) 被 3 整除且大于 3，不会作为素数 \(l\) 出现。故所选的下标对不受干扰。将新增部分乘清小素数分母的正整数 \(B=\exp(O(d))\)，再用[整数步长](gamma_quantum_bessel_dense_unit_zh.md)将其调和值改为零。单位修正支撑仅为 \(O(d)\)，也不影响这些下标。新增部分总高度仍至多 \(\exp(D\log d+o(d\log d))\)。

## 独立性

展开 \(M^{2r}J_r\)，其中 \(\log p\) 的系数恰为
\[
 (-1)^r B (2p)^D(4^r-1)p^{2r}.
\]
任取同样多的所选素数与正整数阶数，去掉非零行列因子后的矩阵为 \((p^{2r})\)，是可逆的广义 Vandermonde 矩阵。这也可由非零的 \(k\) 项实多项式至多有 \(k-1\) 个不同的正根得到。

所有素数对数模去 \(\mathbb Q\) 后有理线性无关。若 \(\gamma\) 在有理数和这些对数的有理线性张成中，它只涉及固定有限个素数。否则把它加入仍然独立。故对充分大的 \(M\)，在任何有理线性关系中比较 \(\mathcal P\) 处的系数即得结论。这个充分大门槛可能无效。

采用 Schanuel 不等式时，各素数对数代数独立。如果 \(\gamma\) 在所有这些对数生成的域上代数，它就在有限多个对数生成的域上代数。因此对充分大的 \(M\)，所选素数的对数在其余素数对数和 \(\gamma\) 生成的域上仍代数独立。可逆矩阵给出第二个结论。

整个操作保持 \(J_0=b\gamma-a\)。这给出了一个精确限制，即便让任意选出的线性数量高阶矩在含 \(\gamma\) 的域上独立，零阶积分仍可以保持原值。

[整数核验](verify_gamma_quantum_bessel_dense_prime.py)检查五组小参数，分别含 3、6、6、9、11 个指定素数。有限例中额外将不超过 \(\sqrt M\) 的素数归入小素数，确保其余素数满足 \(p^2>M\)。
