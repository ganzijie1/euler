# 同一组整数权重同时控制多个截断

沿用[整数输出判据](gamma_tensor_mixed_criterion_zh.md)，取固定正整数 \(r\)，用 \(m=d,\ldots,d+r-1\) 作为截断次数，\(D=d+r-1\)。分母形状范围扩至 \(2n\le z\le 2n+D+1\)。记第 \(m\) 个输出为 \(A_m\)，混合差分为 \(G_{m,z}\)。本节考察同一组整数权重 \(w\) 满足
\[
 Bp=Bq A_m+\sum_{z,a,b} w_{zab}G_{m,z}(a,b)
\]
的最小一范数。这里需要一个公共正整数 \(B=e^{o(d)}\)。

## 整数可达性

写 \(v_j=(\binom mj)_{m=d}^{D}\)，令 \(U=[v_1,\ldots,v_r]\)，行列式非零，因为这些列对应的多项式都含 \(m\)，除以 \(m\) 后次数依次为 \(0,\ldots,r-1\)。记
\[
 a_j=(-1)^j(j-1)!\binom{n+j-1}j^{k-1},\quad
 B=|\det U|\prod_{j=1}^r |a_j|.
\]
显然 \(\log B=O_r(k\log n)\)。由[混合差分输出格](gamma_tensor_mixed_lattice_zh.md)，每个 \(j\le D\) 可单独产生向量
\(a_jv_j/\binom{z-1}j^k\)。

对 \(1\le j\le r\)，这些向量在 \(z\) 上的整数张成包含 \(a_jv_j/L\)，其中 \(L=\operatorname{lcm}(1,\ldots,D)\)。事实上对每个素数 \(p\le D\) 选 \(z-1\) 为 \(p^{\lfloor\log_p D\rfloor}\) 的倍数。相应二项式的赋值至少为 \(\lfloor\log_p D\rfloor-v_p(j!)\)。当 \(p>r\) 时无损失，其余有限个素数在取 \(k\) 次方后也足够。由伴随矩阵，整数张成包含 \(B\mathbb Z^r/L\)。这覆盖了所需的常数和调和项，而 \(A_m-H_m\) 的向量原本就由所有 \(j\le D\) 生成，故有整数解。

## 关系行

对单层的对角系数列 \(f_j\)，引入
\[
 (\mathcal T f)_j=j f_j-\frac{(z-j)^k}{j(n+j)^{k-1}}f_{j+1}.
\]
取序列尾部为零。第 \(m\) 个输出对应的 \(c_j^{(m)}=\binom mj a_j/\binom{z-1}j^k\) 是特征值 \(m\) 的特征向量。矩阵上三角且对角元互异，故 \(\prod_{m=d}^D(\mathcal T-m)\) 的核由这些列张成。

在第 \(j\) 行把乘积乘以 \(\prod_{i=0}^{r-1}(j+i)(n+j+i)^{k-1}\) 可清分母，因每次取右上项都把下标增一。所得算子写为 \(\sum_{i=0}^r P_i(j)f_{j+i}\)，其网格实现为
\[
 \sum_{i=0}^r P_i(1+L_a)\nabla_a^i\nabla_b^i .
\]
格点行的一范数至多 \(n^{O_r(k)}=e^{o(d)}\)。和[小整数行](gamma_tensor_mixed_short_zh.md)相同，先用常系数递推及 \(L_a-L_b\) 限定为对角展开，再用上式，网格边界损失 \(O_r(k)\) 不影响多项式恒等式。最后用[层间关系](gamma_tensor_mixed_criterion_zh.md)使各层的 \(r\) 个系数相同。故联立系统的实数核有一组整数张成行，范数均为 \(e^{o(d)}\)，舍入总损失也为 \(e^{o(d)}\)。

## 选取实数解

在 \(1<t_1<\cdots<t_r<(1+\epsilon)^2\) 选定互异点。第 \(i\) 列用 \(a=b=\lfloor n\sqrt{t_i}\rfloor,\ z=2n\)。记 \(x_i>0\) 为
\[
 2x_i(1-e^{-x_i}/t_i)=3\alpha
\]
的唯一正解，\(y_i=t_i e^{x_i}>1\)。有
\[
 \frac{G_{d+j,2n}(a,b)}{G_{d,2n}(a,b)}\to(1-y_i)^j .
\]
事实上分母积分带权 \(R(1-R)^{d-1}\)，其中 \(d\) 为奇数，归一化后是正概率密度。由[指数矩估计](gamma_tensor_weighted_centers_zh.md)，主指数在正侧唯一极大点 \(x_i\) 取得，负侧严格较小。限制到该点任一固定邻域外会损失固定指数，附加任意固定次幂不影响该损失。于是换测度后 \(R\) 趋于 \(y_i\)，各固定阶矩也收敛，得到比值公式。

由于 \(t_i=y_i\exp(-3\alpha y_i/(2(y_i-1)))\) 随 \(y_i\) 严格递增，上述极限矩阵是可逆的 Vandermonde 矩阵。若 \(p=q\gamma\)，右侧所需修正的大小至多 \(\exp((J(\alpha)+o(1))d)\)，而每个所选首行元素的绝对值均为 \(\exp((J_+(t_i)+o(1))d)\)，且 \(J_+(t_i)>J(\alpha)\)。所以实数解范数指数小，整数舍入后为 \(e^{o(d)}\)。

若 \(p\ne q\gamma\)，单取第一个方程得到 \(\exp((\lambda-o(1))d)\) 的下界。让全部 \(t_i\) 任意接近 \((1+\epsilon)^2\)，实数解和舍入给出匹配上界。于是[单个截断的二分结论](gamma_tensor_mixed_criterion_zh.md)对每个固定长度的联立系统仍成立。
