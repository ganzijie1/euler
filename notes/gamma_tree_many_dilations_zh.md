# 混合伸缩将公分母对数控制到 O(n log n log log n)

在[二倍伸缩构造](gamma_tree_probability_zh.md)中增加少量伸缩倍数。对充分大 \(n\)，可以构造质量为 1、全部素数对数消去的有理权重，满足
\[
 V_n^*=\sum_{m=n}^{nY}a_m W_m,\qquad
 Y=O(\log n\log\log n),\qquad \sum |a_m|=O(\log n).
\]
各 \(W_m\) 所对应的节点权重合并到标准 \(e_j\) 坐标后，所有坐标与有理输出 \(R_n^*=B(V_n^*)\) 的公分母对数至多 \(O(n\log n\log\log n)\)。这里的公分母界针对 \(e_j\) 坐标及输出。实误差界为 \(O(|\rho|^{-n}(\log n)/\sqrt n)\)。还可以让 \(R_n^*\) 与原来的 \(R_n\) 相差至多 \(O(10^{-n})\)。

## 同时控制所有阶的公因子

取前 \(t=\lceil\log_2(2n)\rceil\) 个素数组成集合 \(D\)，\(Y=\max D\)。令
\[
 g_l=\gcd_{d\in D}(d^l-1),\quad
 G=\operatorname{lcm}_{1\le l<n}g_l.
\]
取 \(D\) 的所有平方自由子集乘积，得到 \(M=2^t\) 个不同整数，记作 \(u_i\)。其对数至多 \(O(\log n\log\log n)\)。若 \(p^h\mid G\) 且 \(h=v_p(G)\)，则 \(p>Y\)，并存在某个 \(l<n\) 使各 \(u_i\) 均为模 \(p^h\) 的 \(l\) 次单位根。单位群循环，故剩余类不超过 \(n\) 个，至少 \(M^2/(2n)-M/2\ge M/2\) 对发生重合。因此
\[
 G^{M/2}\ \bigm|\ \prod_{i<j}|u_i-u_j|.
\]
由此 \(\log G=O(n\log n\log\log n)\)。

## 构造接近二倍方案的有理矩

取 \(L=G n!(100Y)^n\)。每个 \(1\le l<n\) 取整数解
\[
 \sum_{d\in D}(d^l-1)z_{d,l}=L.
\]
由公因子定义可解。将所有 \(d>2\) 的 \(z_{d,l}\) 对 \(2^l-1\) 取最小绝对剩余，再调节 \(z_{2,l}\)。置
\[
 x_{d,l}=d^l z_{d,l}/L .
\]
则 \(\sum_d(1-d^{-l})x_{d,l}=1\)，且相对于二倍方案的目标矩 \(x^0_{2,l}=1/(1-2^{-l}),\ x^0_{d,l}=0\ (d>2)\)，有
\[
 \sum_d|x_{d,l}-x^0_{d,l}|\le 3t(2Y)^n/L .
\]
定义 \(b_m\) 如[质量为一的构造](gamma_tree_probability_zh.md)，置
\[
 c_{d,m}=\sum_{l=1}^m [X^l]b_m(X)\,x_{d,l},\qquad
 V_n^*=e_1+\sum_{d\in D}(T_d-I)\sum_{m<n}c_{d,m}(W_m-W_n).
\]
因 \(\sum_{m\le l} b_m(X)\langle W_m,j^{-l}\rangle=X^l\)（在所有 \(X=1/j\) 成立），各伸缩前的零质量行第 \(l\) 个倒数矩恰为 \(x_{d,l}\)。故全部所需倒数矩和对数消去。

## 高度与误差

\(b_m\) 的系数绝对值之和为 \(m\,m!\)。故全部 \(c_{d,m}\) 相对原方案的差的绝对值之和至多 \(3tn^2 n!(2Y)^n/L=O(10^{-n})\)。由[伸缩的正性](gamma_tree_dilation_zh.md)，变化到 \(W\) 坐标后最多再乘 4。因 \(S_m\) 有界，实端性质全部成立。

在标准节点坐标中，\(W_m\) 的分母整除 \(m!\)，伸缩只是更换节点。因此公分母可取
\[
 L n!\operatorname{lcm}(1,\ldots,nY).
\]
由前述碰撞计数与素数定理，其对数为 \(O(n\log n\log\log n)\)。
