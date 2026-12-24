# 通过微分 Galois 群在代数点上取值

设 \(\mathcal E\) 为 \(E\) 函数在代数点的值环，\(\alpha_i\) 为有限多个相异非零代数数，\(\beta_j\) 为有理线性无关的代数数。以下推导给出
\[
 \mathcal E\cap\overline{\mathbb Q}(e^{\beta_j},\operatorname{Ein}(\alpha_i))
 =\overline{\mathbb Q}[e^{\pm\beta_j},\operatorname{Ein}(\alpha_i)].
\]
可取任一族为空。这把[绕数计算](gamma_ein_winding_zh.md)推广到多个参数，且不要求 \(\alpha_i\) 有理线性无关。

## 为什么取值后仍可用群作用

用 [Fischler 与 Rivoal 预印本](https://arxiv.org/pdf/2610.16603)定理 2.3 前所述的 \(E\) 算子性质及命题 3.1 证明中所用的 Beukers 除法定理。有限多个 \(E\) 函数在代数点的值均可写作 \(f_i(1)\)。若代数系数多项式 \(P\) 在这些值处为零，则
\[
 P(f_i(x))=(x-1)h(x)
\]
其中 \(h\) 也是 \(E\) 函数。把 \(f_i,h\) 的 \(E\) 算子放进同一个 Picard–Vessiot 扩张，基域为 \(\mathbb C(x)\)。任何微分自同构 \(\sigma\) 把 \(h\) 映为同一方程的解，仍在普通点 1 全纯，故
\[
 P((\sigma f_i)(1))=0 .
\]
可预先指定较小 Picard–Vessiot 子扩张上的任意微分自同构，再提升到合成扩张。这用到[微分 Galois 基本定理中的限制满射](https://impan.pl/shop/en/publication/transaction/download/product/85808)。此论证只在有限个函数及给定关系上使用。没有假定微分自同构作用后仍得到 \(E\) 函数。

## 轨道

取所有 \(\alpha_i,\beta_j\) 生成的加法群的一组整数基 \(\lambda_1,\dots,\lambda_r\)，置 \(u_j=e^{\lambda_j x}\)。这些函数在 \(\mathbb C(x)\) 上代数独立，因为有限多个不同频率的指数函数在该域上线性无关，可沿实部增长率两两不同的射线比较。加入
\[
 L=\log x,\qquad v_i=\operatorname{Ein}(\alpha_i x)-L,\qquad
 L'=1/x,\quad v_i'=-e^{-\alpha_i x}/x .
\]
这些函数同 \(u_j\) 生成 Picard–Vessiot 域，可取每个指数的一维方程、对数的二阶三角系统及 \((e^{-\alpha_i x},v_i)\) 的二阶三角系统。基域 \(\mathbb C(x,u_1,\ldots,u_r)\) 上的群为全部加法平移。否则某非零常系数线性组合 \(c_0 L+\sum c_i v_i\) 属于该域。对右边有理函数作逐变量形式 Laurent 展开，求导保持单项式的指数向量。比较零次项及对应 \(-\alpha_i\) 的系数，得到
\[
 R_0'=c_0/x,\qquad R_i'-\alpha_i R_i=-c_i/x,\quad R_i\in\mathbb C(x).
\]
零点的极点阶比较强制所有 \(c_i=0\)。

指数域的群为全部乘法缩放。由于 \(\beta_j\) 有理线性无关，相应单项式映射在复环面上满射，可取复对数后解满行秩线性系统。因此可先任意指定 \(e^{\beta_j x}\) 在 1 的非零取值，再以独立平移任意指定 \(\operatorname{Ein}(\alpha_i x)\) 在 1 的取值。得到全轨道
\[
 (\mathbb C^\times)^{\#\beta}\times\mathbb C^{\#\alpha}.
\]

## 分式的判据

轨道立即给出这些数的代数独立性。设互素 Laurent 多项式之商 \(P/Q\) 在这些数处等于 \(g(1)\in\mathcal E\)。对关系 \(P-Qg=0\) 用上节轨道，得 \(Q\) 在轨道上的每个零点都是 \(P\) 的零点。由零点定理，\(Q\) 的每个不可约因子都整除 \(P\)，故 \(Q\) 只能是非零常数乘指数变量的 Laurent 单项式。反向包含由环性质得出。

## 代入欧拉常数

若 \(\gamma\) 代数，则 \(G=e(\operatorname{Ein}(1)-\gamma)\) 与 \(e\) 代数独立，且
\[
 \mathcal E\cap\overline{\mathbb Q}(e,G)=\overline{\mathbb Q}[e^{\pm1},G].
\]
例如 \(1/G\) 属于 \(\mathcal E\) 将足以推出 \(\gamma\) 超越。当前没有对这个倒数的此类表示。把 \(v_1\) 换成 \(E_1(x)=v_1-\gamma\) 时，未知常数属于微分基域的常数域，所有上述微分自同构都固定它。因此轨道本身尚不足以推出无理性。
