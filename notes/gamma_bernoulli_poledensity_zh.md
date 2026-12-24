# 固定节点附近，几乎所有截断阶数都有大分母

固定 \(h\)、奇素数 \(p\nmid h\) 和 \(0<\alpha<\beta<1\)，记 \(\lambda=2/(p-1)\)。令 \(n\to\infty\)，给定 \(\epsilon>0\)，则在 \(\alpha n\le m\le\beta n\) 中，除去 \(o(n)\) 个例外，
\[
 |v_p(T_{h,m}(n))+\lambda m|\le\epsilon n.
\]
因此任给 \(B>0\)，除去 \(o(n)\) 个阶数，最简分母超过 \(e^{Bn}\)。后一结论只需选择有限多个素数，使 \(\alpha\sum_p\lambda_p\log p>B\)，再将误差取得足够小。

## 相邻截断值的差

由[局部界](gamma_bernoulli_triangle_zh.md)已知赋值至少为 \(-\lambda m-O(\log n)\)。若有 \(d+1\) 个例外，其中 \(d=(p-1)/2\)，写成 \(m+t_i\)，\(0=t_0<t_1<\cdots<t_d\le L\)，\(L\) 为固定常数。由[圆分主项](gamma_bernoulli_poles_zh.md)，相邻例外值相减再除以 \(U_m(n)\)，得到
\[
 \sum_{j=1}^d M_{ij}\, c_j\theta_j^{-m},\qquad
 M_{ij}=\sum_{r=t_{i-1}+1}^{t_i} \theta_j^{-r}\frac{U_{m+r}(n)}{U_m(n)} .
\]
左边的赋值至少为 \(-\lambda m+\delta n\)，其中 \(\delta>0\) 可取小于 \(\min(\epsilon,\lambda\alpha(1-1/p))\) 的固定数。这里同时使用了差值及余项的赋值下界，且所有 \(U\) 的赋值为 \(O(\log n)\)。

若 \(M\) 可逆，则逆矩阵中各项的赋值至少为 \(-O_{p,L}(\log n)\)。事实上比值由至多 \(2L\) 个线性因子的商给出，清分母后各共轭绝对值为 \(n^{O_{p,L}(1)}\) 量级的上界。非零代数整数行列式的范数为非零整数，故其赋值为 \(O_{p,L}(\log n)\)。这与 \(v_p(c_j\theta_j^{-m})=-\lambda m+O(1)\) 矛盾。

## 奇异矩阵的计数

对固定的 \(n\) 和偏移模式，将 \(m\) 当作变量。由于
\[
 \frac{U_{m+r}(n)}{U_m(n)}
 =\prod_{i=1}^r\frac{(2m+2i-2)(2m+2i-1)}{n^2-(m+i)^2},
\]
行列式为次数有界的有理函数，且形式极限 \(m\to+\infty\) 给出矩阵
\(\sum_{r=t_{i-1}+1}^{t_i}(-4/\theta_j)^r\)。各 \(-4/\theta_j\) 为不同的正实数。将列按递增排列，按行展开行列式后，每项都是严格正的广义 Vandermonde 行列式，因为所选整数指数严格递增。故奇异的 \(m\) 只有 \(O_{p,L}(1)\) 个。

将区间分成长度 \(L\) 的块，除去 \(O_{p,L}(1)\) 个块，每块至多 \(d\) 个例外。因此上密度至多 \(d/L\)，令 \(L\to\infty\) 即得。

## 消去对数后

对 \(n/4\le m\le n/2\)，按[远处节点](gamma_bernoulli_trianglelog_zh.md)消去对数，所有校正中心至少为 \(8n\)，校正截断取 \(\lfloor 3m/4\rfloor\)。由局部估计校正项赋值至少为 \(-3\lambda m/4-O_h(\log n)\)，故同一密度结论成立。校正的误差指数按 \(m\) 计至少为
\[
 (16+3/4)\log(16+3/4)-(16-3/4)\log(16-3/4)
 -\tfrac32\log(3/4)>5\log5-3\log3,
\]
故严格符号也保留。此结论允许一组稀疏的特殊截断阶数。
