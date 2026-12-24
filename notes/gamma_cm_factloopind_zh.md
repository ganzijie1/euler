# 旋转族的代数独立性

令 \(k=\overline{\mathbb F}_p,\ U=\bar H_0\)，见[单位根乘积](gamma_cm_factlooptrans_zh.md)。对任意 \(c\in\mathbb Z_p\)，全部
\[
 \bar H_c(aX)=U(aX)(1-aX)^{-c},\qquad a\in k^\times
\]
在 \(k(X)\) 上代数独立。更一般地，给定有限个旋转与有限个参数，单项式
\[
 M=\prod_a U(aX)^{n_a}(1-aX)^{b_a},\quad n_a\in\mathbb Z,\ b_a\in\mathbb Z_p
\]
代数当且仅当所有 \(n_a=0\) 且所有 \(b_a\in\mathbb Q\)。模去这些乘法关系后不再有多项式关系。

## 乘法部分

若 \(M\) 代数，取 \(d>1\) 使 \(p\nmid d,\ a^d=a\) 对全部所取参数成立。由单位根乘积可知
\[
 M(X^d)/\prod_{\zeta^d=1} M(\zeta X)^d
 =\prod_a (1-aX^d)^{(1-d)b_a}
\]
代数。按[局部参数证明](gamma_cm_factlooptrans_zh.md)，现在分别在 \(Y=1/a\) 上取赋值，得每个 \(b_a\) 有理。去掉这些因子后，对任意充分大的素数 \(d\ne p\)，取
\(V(X)=\prod U(aX)^{n_a}\)，有
\[
 \prod_{\zeta^d=1} V(\zeta X)^d=\prod U(a^d X^d)^{n_a}.
\]
需要选 \(a^d=a\) 的大素数，可用等差数列素数定理，也可取 \(d\) 为某个大素数的适当幂，使 \(d\equiv1\) 模所有 \(a\) 的阶。后一情形照原来的域次数证明，\(X^d=Y\) 在初始位置完全分歧，乘积开根扩张次数为该大素数的幂，故 \(V\) 为常数。若有非零指数，除去共同的 \(p\) 幂后对恒等式取对数导数。得到
\[
 \sum_a n_a a^j=0\quad(j\ge1),
\]
因为 \(\Lambda(X)\) 的每个正次系数非零。Vandermonde 矩阵可逆，矛盾。

## 高阶导数

记 \(\partial^{[j]}f=[T^j]f(X+T)\)。每个单项式 \(M\) 的 \(\partial^{[j]}M/M\) 都在 \(k(X)\) 上代数。对于二项式因子直接展开即可。只需处理 \(U\)。

在特征零中令 \(U_0=H_0\)，令 \(\lambda_n=1/(n/p^{v_p(n)})\) 对 \(n\ge1\)，\(\lambda_0=0\)。写 \(\theta=X\,d/dX\)。由 \(\theta U_0/U_0=\sum\lambda_nX^n\)，递推
\[
 P_0=1,\quad P_{j+1}=(\theta-j)P_j+P_j\sum\lambda_nX^n
\]
得 \(P_j=j! X^j\partial^{[j]}U_0/U_0\)。

在环 \(\mathbb Z/p^m\) 上，级数 \(\sum\lambda_nX^n\) 经过任意次抽取下标 \(pn+i\) 后只有有限多个结果。因为零剩余类返回原序列，非零剩余类给出周期序列。此性质对加法、\(\theta\) 以及级数乘法封闭。对乘法，取两组有限抽取结果 \(A,B\)，由 \(0\le i,j<p\) 相加至多进一位，所有 \(AB,XAB\) 的有限环线性张成对抽取封闭。故 \(P_j\) 也有此性质。取 \(m=v_p(j!)+1\)，将系数逐个除以 \(j!\) 再模 \(p\)，这是在可除的剩余类上的确定映射，抽取结果仍有限。

最后，对 \(\mathbb F_p\) 上一组对抽取封闭的有限级数 \(f_i\)，有 \(f_i=\sum_{r=0}^{p-1} X^r f_{i(r)}^p\)。故 \(L=\mathbb F_p(X,f_i)\) 满足 \(L=L^p(X)\)，从而 \([L:L^p]\le p\)。对有限生成域，该次数等于 \(p^{\operatorname{trdeg}L}\)，由取超越基后用 Frobenius 比较有限扩张次数可证。所以每个 \(f_i\) 代数，证得高阶导数断言。

## 排除额外关系

在 \(k((X))\) 内，令 \(K\) 为所有在 \(k(X)\) 上代数的元素组成的域。该域对 \(\partial^{[j]}\) 封闭。事实上有限子扩张 \(L/k(X)\) 中，取 \(p^m>j\)，用基 \(1,\ldots,X^{p^m-1}\) 在 \(L^{p^m}\) 上展开即可。

若有单项式两两相除均不在 \(K\)，但在 \(K\) 上存在线性关系，取项数最少的一个，除以第一项后写成
\[
 1+\sum_i f_i M_i=0
\]
其中 \(f_i\in K^\times\)。对任意 \(j>0\) 取 \(\partial^{[j]}\)，有 \(\partial^{[j]}(f_i M_i)/M_i\in K\)。由最少项性，这些导数全部为零。所有正阶 Hasse 导数为零的 Laurent 级数是常数，故 \(M_i\in K\)，矛盾。这就完成了代数独立性的证明。

特别地，在给定全部 \(U(aX)\) 后，加入 \(\bar H_c(aX)\) 的增量在 \(c\in\mathbb Q\cap\mathbb Z_p\) 时为零，在 \(c\in\mathbb Z_p\setminus\mathbb Q\) 时每个不同的 \(a\) 增加一个超越次数。
