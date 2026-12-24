# 小范数整数输出的原像需要多少节点

令 \(P(x)=\sum_{n=0}^N c_n x^n=\sum_{j=0}^N w_jP_j^{(N)}(x)\)，系数为任意实数。设非零 \(c_n\) 的个数为 \(k\ge1\)，
\[
 B=\max_j |w_j|/\binom Nj,\quad S=P(1).
\]
则
\[
 |S|\le B\frac{3^{k-1}(N+k)^k}{(N+1)(k-1)!}.
\]
故只要质量是非零整数且 \(B\le e^{-cN}\) 对某个固定 \(c>0\) 成立，就必须有 \(k\gg_c N\)。结论不使用对数消失，允许任意权重高度。

## 证明

对 \(0\le i<k\)，由 Rodrigues 公式
\[
 m_i=\int_0^1 x^iP(x)\,dx
 =\sum_{j=0}^i w_j\binom ij\frac{(N+i-j)!\,j!}{(N+i+1)!}.
\]
代入权重界，因 \(N^{\underline j}\le(N+i)^{\underline j}\)，得
\(|m_i|\le 2^iB/(N+1)\)。令 \(T\) 为非零支撑，\(Q(z)=\prod_{n\in T}(z+n+1)\)。则
\[
 Q(z)\sum_{n\in T}c_n/(z+n+1)
\]
次数至多 \(k-1\)，其 \(k-1\) 次项系数为 \(S\)。在 \(0,\ldots,k-1\) 插值，得
\[
 S=\sum_{i=0}^{k-1}\frac{(-1)^{k-1-i}Q(i)m_i}{i!(k-1-i)!}.
\]
用 \(Q(i)\le(N+k)^k\) 即得。因对数损失 \(O(k\log(eN/k))\)，得到线性下界。

在[分段加权](gamma_jacobi_bandangle_zh.md)或原二次型中，\(B\) 均不超过实原像范数。这说明若用[指数小的第二极小值](gamma_jacobi_bandminimum_zh.md)来证明无理性，至少一个见证必须采用正比例数量的单项式节点。这个限制与矩阵逐列非零数不同。

## 同时控制调和投影

将首式右边记为 \(L\)，有 \(|A|\ll L\log(2N)\)。事实上写
\[
 b_j=\frac{Q(j)m_j}{\prod_{0\le l<k,\ l\ne j}(j-l)} ,
 \qquad S=\sum b_j,\qquad \sum |b_j|\le L .
\]
由相同插值，对所有整数 \(i\ge k\) 有
\[
 m_i=\sum_{j<k} b_j\frac{\prod_{l\ne j,\ 0\le l<k}(i-l)}{Q(i)}.
\]
最后的比值乘 \(i+1\) 后在 0 和 1 之间，因为分母每个因子至少为 \(i+1\)。各因子配对可见该乘积与 1 的距离至多 \(k(N+k)/(i+1)\)。代入 \(A=\sum_{i\ge0}(S/(i+1)-m_i)\)，前 \(k\) 项用矩估计算出 \(\sum_{i<k}|m_i|\ll L\)，此后对 \(\min(1,k(N+k)/(i+1))/(i+1)\) 求和即得。

## 输出共用少量节点时的放大

沿用[二维面积](gamma_jacobi_bandarea_zh.md)的 \(V,F,\nu\)。设 \(D:V\to V\) 满足 \(FD=JF\)，\(J\) 为行列式绝对值至少 1 的二维矩阵，且每个输出多项式都有至多 \(k=o(N)\) 个单项式非零。由线性性和实数域无限，所有输出自动共用至多 \(k\) 个节点，否则可取线性组合在并集上处处非零。取两个原像 \(x,y\) 为 \(V\) 中 \(\ker F\) 的正交补的标准正交基，则
\[
 |\det(FDx,FDy)|\ge|\det(Fx,Fy)|
 =1/\operatorname{area}_\nu(\mathbb Z^2).
\]
左端由以上两式至多为 \(e^{o(N)}\|D\|^2\)。所以
\[
 \|D\|\ge e^{-o(N)}\operatorname{area}_\nu(\mathbb Z^2)^{-1/2}
 \ge e^{c'N}.
\]
此界排除了这种支撑限制下次指数范数的可逆输出作用。但[轨道判据](gamma_jacobi_bandorbit_zh.md)实际容许更大的范数。
