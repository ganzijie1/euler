# 共轭极点抵消的例外长度

对固定非零整数多项式 C，记 \(S_{n+1}\) 为长度 \(n+1\) 的[Gregory 截断](gamma_cm_gregorysmall_zh.md)。固定素数 p，令 \(q=p^a,\ a\ge1\) 为使 C 在本原 q 次单位根上不消失的最小正 p 幂，\(d=\varphi(q)\)。则除 \(X\le n\le2X\) 内
\(O_q(X^{1-1/(d+2)})\) 个例外外，
\[
 v_p(S_{n+1})=-n/d+O_{q,C}(X^{1/(d+2)}\log X).
\]
因而在自然密度一的长度上，\(\log\operatorname{den}(S_{n+1})/n\) 趋向无穷。最后一步只需选择任意大的固定有限素数集，因为除有限个 p 外都有 \(q=p\)，且 \(\sum_p\log p/(p-1)\) 发散。

## 相邻截断的行列式

取 \(\lambda_j=1/(1-\zeta_j)\)，其中 \(\zeta_j\) 遍历本原 q 次根。给定不同的正整数 \(h_1,\ldots,h_d\)，均为 \(4q\) 的倍数，记 \(H=\max h_i\)。则
\[
 D(x)=\det\left(\sum_{l=1}^{h_i}\frac{\lambda_j^l}{x+l}\right)_{i,j=1}^d
\]
不是零有理函数，分子次数至多 \(dH\)。

为证非零，在 \(x=\infty\) 作形式展开。对 \(\lambda=\lambda_j\)，令 \(G_\lambda(x)\) 为形式级数 \(\sum_{l\ge1}\lambda^l/(x+l)\)，每个系数以有理函数延拓，即对 \(\lambda/(1-\lambda)\) 反复用 \(\lambda\partial_\lambda\) 并加交替符号。于是
\[
 G_\lambda(x)=\frac{\lambda}{1-\lambda}\left(x^{-1}-\frac{x^{-2}}{1-\lambda}+O(x^{-3})\right).
\]
有限和等于 \(G_\lambda(x)-\lambda^{h_i}G_\lambda(x+h_i)\)，由有理函数恒等式可知。各列除以相应 G 后，第 i 行为
\[
 1-\lambda^{h_i}\left(1-h_i/x+
 (h_i^2+h_i/(1-\lambda))/x^2+O(x^{-3})\right).
\]
这里 \(\lambda^{h_i}=|\lambda|^{h_i}\)，不同模长对应不同共轭对或一个实根，没有模长为 1 的根，因为那将要求 q 为 6。每对共轭列保留一列，用另一列减去它再乘 \(x^2\)。得极限列为
\(1-e^{c h_i}\) 以及非零常数倍的 \(h_i e^{c h_i}\)，其中 \(c=\log|\lambda|\ne0\)。

极限矩阵可逆。若存在线性关系，取实系数，此指数多项式在 \(0,h_1,\ldots,h_d\) 有 \(d+1\) 个不同零点。但由常数和各组 \(e^{cx},xe^{cx}\) 组成的 \(d+1\) 维空间，非零函数至多有 d 个零点。将函数除以其中一个指数再求导，空间维数减一，应用 Rolle 定理归纳即可。

## 局部估计

由[素数幂分层](gamma_cm_gregorypolelayers_zh.md)，
\[
 S_{n+1}=\sum_{j=1}^d b_j T_n(\lambda_j)+E_n,\quad
 b_j=-\zeta_j C(\zeta_j),\quad v_p(E_n)\ge-n/(pd)-O_q(\log n).
\]
显然 \(v_p(S_{n+1})\ge-n/d-O(\log n)\)。取正整数 \(K=\lfloor X^{1/(d+2)}\rfloor\)。若在长度 K 的区间内有 \(d+1\) 个同模 \(4q\) 的异常位置 \(n,n+h_1,\ldots,n+h_d\)，其中异常定义为
\[
 v_p(S_{s+1})>-s/d+A K\log X,
\]
则取截断差可知上述矩阵在 x=n 处乘向量 \((b_j\lambda_j^n)_j\)，结果各项赋值均大于 \(-n/d+(A-2)K\log X\)。这里 X 足够大，且 \(K\log X=o(X)\)。

若 \(D(n)\ne0\)，矩阵逆元各项赋值至少 \(-O_q(K\log X)\)。事实上将各项乘 \(q^H\prod_{l=1}^H(n+l)\) 得代数整数，其所有复共轭绝对值至多 \(\exp(O_q(K\log X))\)。取行列式的域范数，再用伴随矩阵即得。取 A 充分大，与 \(v_p(b_j\lambda_j^n)=v_p(b_j)-n/d\) 矛盾。

所以只有 \(D(n)=0\) 能允许这样的组合。全部差值组至多 \(K^d\) 种，每组至多 \(dK\) 个起点。从每个长度 K 的区间中按剩余类将异常位置每 \(d+1\) 个分为一组，不足一组的合计 \(O_q(X/K)\) 个。由此得到例外数 \(O_q(X/K+K^{d+1})\) 和所述结论。
