# Laguerre 整数对易矩阵格的余体积

令 \(\mathcal O=\mathbb Q[T]\cap M_n(\mathbb Z)\)，用各实特征值作坐标，记余体积为 \(V\)。则
\[
 \log V=(\pi^2/12+o(1))n^2.
\]
这里的格可用来构造[有理对易矩阵](gamma_laguerre_jensen_local_zh.md)的分子和分母。

## 大素数的局部指数

令 \(I=[\mathcal O:\mathbb Z[T]]\)。对 \(p>\sqrt n\)，写 \(n=qp+b,\ 0\le b<p\)，则
\[
 v_p(I)=p q(q-1)/2 .
\]
事实上模 \(p\) 后 \(T\) 分成 \(q\) 个 \(T_p\) 和一个 \(T_b\)，前者特征多项式 \(t^p\)，后者常数项为单位。由 Hensel 分解，整格在 \(\mathbb Z_p\) 上分成前后两块，投影是 \(T\) 的整系数多项式，模 \(p\) 为坐标投影。两个子代数的指数相乘。尾块有循环向量（投影后的 \(e_{qp}\)，模 \(p\) 由次对角非零可知），故指数为一。

前块记限制为 \(S\)，有 \(S^p\in p M_{qp}(\mathbb Z_p)\)。因此 \(S^j/p^{\lfloor j/p\rfloor}\) 均整，给出指数下界。反向将整对易矩阵作用在 \(e_0\) 的投影上。列 \(T^j e_0\) 对 \(0\le j<qp\) 在前 \(qp\) 坐标内呈三角形，对角为 \((-1)^j j!\)。投影在这些坐标上给出格同构。因此这些列投影后的指数赋值为 \(\sum_{j<qp}v_p(j!)=pq(q-1)/2\)，给出上界。若 \(q=0\) 则仅有尾块。

## 小素数

在分裂域内令 \(E_i=w_i u_i u_i^t\)，其中 \(u_i=(L_j(x_i))_{0\le j<n}\)，\(w_i=1/(u_i^t u_i)\)。这些是各根的正交投影。对整格基底组成的 \(n^2\times n\) 矩阵，由于格饱和，最大阶子式中至少一个是 \(p\) 进单位。该矩阵是投影展平列阵乘以特征值坐标阵，后者行列式为 \(\pm V\)。于是
\[
 0\le v_p(V)\le-\sum_i v_p(w_i)-2\sum_i\min_{j<n}v_p(L_j(x_i)).
\]
非负性来自 \(V^2\) 为整迹配对行列式。对[多边形](gamma_laguerre_jensen_unique_zh.md)中横长 \(p^a\) 的每段（论证也适用于 \(p\nmid n\)），对应根的赋值为 \((1-p^{-a})/(p-1)\)，由多项式显式公式，各分量赋值至少 \(-n/(p^a(p-1))\)。逐段求和得第二项为 \(O(n(1+\log_p n))\)。

又 \(w_i=x_i/(nL_{n-1}(x_i))^2\)，由首一多项式 \(P_j=(-1)^j j!L_j\) 三项递推，
\(\left|\prod_i P_{n-1}(x_i)\right|=\prod_{j=1}^{n-1}j^{2j}\)。
故 \(\prod_i w_i=(n!)^{2n+1}/\prod_{j=1}^n j^{4j}\)。逐个 \(p^k\le n\) 计数，令 \(m=\lfloor n/p^k\rfloor\)，对乘积赋值的贡献为 \(m(2n+1-2p^k(m+1))=O(n)\)。从而 \(p\le\sqrt n\) 对 \(\log V\) 贡献 \(O(n^{3/2}\log n)\)。

## 求和

由 \(x_i P_n'(x_i)=n^2P_{n-1}(x_i)\) 及上面的乘积，Vandermonde 行列式绝对值为 \((n!)^{-1/2}\prod_{j=1}^n j^j\)，即 \(VI\)。减去 \(\sum_{j<n}\log j!\) 后其对数为 \(n^2/2+o(n^2)\)。对小素数，该差的每个 \(p^k\) 对应指数为 \(\sum_{p^k\mid j,\ 1\le j\le n}(2j-n-1/2)=O(n)\)，故可忽略。大素数上，阶乘和对应指数与 \(v_p(I)\) 之差恰为 \(bq\)。由素数定理及 \(bq\le n\) 控制靠近零的区间，得
\[
 \lim n^{-2}\log V=\tfrac12+
 \sum_{q=1}^\infty\int_{1/(q+1)}^{1/q}q(1-qx)\,dx
 =\tfrac12+\sum_{q=1}^\infty\frac1{2(q+1)^2}=\frac{\pi^2}{12}.
\]
