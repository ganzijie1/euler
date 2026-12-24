# 多个固定比例尺度的最优关系高度

固定互异正整数 \(\lambda_1,\ldots,\lambda_r\)，写 \(D=2r+1\)。考虑向量
\[
 Y(x)=(1,V_m(\lambda_i x),\theta V_m(\lambda_i x):1\le i\le r)^t.
\]
对 \(1\le b\le Cm\) 整数，令 H 为 \(hY(b)=0\) 的非零整数行的最小无穷范数。则
\[
 \log H=\left(\frac1{2r}+o(1)\right)m\log m .
\]
上界如[单尺度](gamma_cm_dickmanpairmixedsharp_zh.md)用 D 个坐标的抽屉原理。以下给出下界。

## 频率插值

取 \(N=\lfloor m/(2r)\rfloor,\ K=DN,\ d=2N+1\)。对 \(a=0,\ldots,2r\)，取部分分式
\[
 \frac{z^{2rN-1+a}}{\prod_i(1-\lambda_i z)^{d+1}}
 =\sum_i\sum_{j=1}^{d+1}\frac{c_{ij}}{(1-\lambda_i z)^j}.
\]
所有系数的绝对值和共同分母均为 \(e^{O(m)}\) 以内。事实上用 \(u=1-\lambda_i z\) 展开其余因子至 d 阶，二项式系数至多指数增长，分母只来自固定整数的 \(O(m)\) 次幂。常数可依赖全部固定尺度。

令
\[
 R_i(w)=d!\lambda_i^{-N-1}
 \sum_{j=1}^{d+1}c_{ij}\binom{w-N-1+j-1}{j-1}.
\]
则
\[
 \sum_i\lambda_i^l R_i(l)=0,\qquad N+1\le l\le K-1
\]
因为左侧正是部分分式展开的 \(l-N-1\) 次系数乘 \(d!\)，该次数从零到 \(2rN-2\)。分子次数最大为 \(r(d+1)-1\)，各个 a 产生线性独立的多项式组。

## 共同行列式

对每个 i 用[三行构造](gamma_cm_dickmanpairmixedpade_zh.md)的 \(T_j,D_j\) 展开
\[
 \frac{R_i}{D_N}=\sum_{j=0}^N(a_{ij}+(w-j)b_{ij})\frac{T_j}{D_j}.
\]
在相应两列取 \(\sum_j a_{ij}(\lambda_i x)^j,\sum_j b_{ij}(\lambda_i x)^j\)，首列用常规截断。按[延长后的系数公式](gamma_cm_dickmanpairmixedsharp_zh.md)，所得行乘 Y 在零点的消失阶至少为 K。

若某非零组合使各列次数降至 \(N-1\)，则用 \(D_{N-1}\) 作分母后，得到次数至多 \(2N-1\) 的分子 \(S_i\)，满足
\[
 \sum_i\lambda_i^l S_i(l)=0,\qquad N\le l\le K-1 .
\]
系数公式有效，因为 \(K-1\le m+N-1\)。这是 \(2rN\) 个连续零点，相应数列被阶数 \(2rN\) 的递推 \(\prod(E-\lambda_i)^{2N}\) 消去，故恒为零。各频率不同，逐个除去最大频率即得 \(S_i=0\)。于是无非零组合降次，行列式是非零常数乘 \(x^K\)。

## 分母和高度

每个 \(R_i\) 在 \(|w|=4m\) 上至多 \(m^{2N+1}e^{O(m)}\)，由二项式有限乘积直接得到。将 \(R_i\) 乘共同的 \(e^{O(m)}\) 整数后，它在所有整数处的值和一阶导数都是 \(d!\) 的整数倍。对值由二项式整值直接得到；对导数使用
\[
 \frac{d}{dw}\binom wj=\sum_{h=1}^j(-1)^{h-1}\binom{w}{j-h}/h
\]
并乘最小公倍数。故原节点留数估计照用，以 \(d!\) 替代连乘分子。共同行列式各列清分母后 i 次系数至多 \(m^{N-i}e^{O(m)}\)。

用 \(D-1\) 行和一个整数关系 h 作行列式，有限处给出下界
\(K\log b-m\sum_{p\mid b}\log p/(p-1)\)，实处上界为
\[
 \log\|h\|_\infty+(D-1)N\log m+K\log(b/m)+O(m).
\]
相减即得结论。

## 对数消去

取各个尺度 \(\lambda_i b\) 的下标 \(m,\ldots,m+l\)，其中 \(l\le(1/(2r)-\epsilon)m\)，权重是 \(e^{O(m)}\) 以内的整数。记各组 V 的加权和为 \(S_i\)。若
\(\sum_i S_i\log(\lambda_i b)=0\)，则充分大 b 时各 \(S_i\) 必全为零。事实上逐素数比较得 \(\sum_i v_p(\lambda_i b)S_i=0\)。用单尺度的递推展开并乘同一阶乘比，即产生高度对数至多 \(l\log m+O(m)\) 的关系，故每个分量均为零。每个 \(\lambda_i b>1\) 均有素因子，结论成立。此处还要求 \(b\le Cm\)。
