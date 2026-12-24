# 一次和二次对数矩的同时同余

沿用[所有素数幂](gamma_period_log_allpowers_zh.md)的 \(m=\lfloor n/4\rfloor,\ K=\lfloor n/100\rfloor\)。本节证明一个有限域秩公式，以下推导待复核。对 \(z^j\) 定义
\[
 \mathcal H z^j=H_j z^j,\qquad
 \mathcal T z^j=\tfrac12(H_j^2-H_j^{(2)})z^j .
\]
在 \(y=1-z\) 处取前 \(K\) 项。对给定的两个有理向量，分别要求分母整除 \(D_m,D_m^2\)。可选整数系数差分列之和 \(U=\sum c_j z^j y^K\)，使 \(\mathcal H U\) 与第一向量之差为整数向量，\(\mathcal T U\) 与第二向量之差在第 \(i\) 处属于 \(D_{n-i}^{-1}\mathbb Z\)。

## 列的公式

引入 \(\mathcal B_s z^j=\binom{s+j}j z^j\)，其关于 \(s\) 的一次和二次系数为上述两算子。二项展开给出
\[
 [y^i]\mathcal B_s y^l=\binom{i+s}i(-1)^{l-i}\binom{s}{l-i}\qquad(i\le l).
\]
当 \(i<l\)，相应两个系数为 \(-1/(l-i)\) 和 \((H_{l-i-1}-H_i)/(l-i)\)。取 \(r=K-i\)，对 \(z^j y^K\) 列的两个系数为
\[
 \frac{-1}{r\binom{j+r}r},\qquad
 \frac{H_{r-1}-H_j-H_i}{r\binom{j+r}r}.
\]
第二式可从
\(\sum_{a=0}^j(-1)^a\binom ja(-1)^{r+a}\binom{s}{r+a}
=(-1)^r\binom{j+s}{j+r}\)
求系数得到。因此仍可按 \(\operatorname{lcm}(j+1,\ldots,j+K)\) 合并各素数的解，因所用 \(j\le 2m\) 保证调和数分母整除 \(D_{n-i}\)。

## 大素数幂

第一组行乘 \(q\)，第二组乘 \(q^2\)，其中 \(q\) 为最大的不超过 \(m\) 的 \(p\) 幂。当 \(q\ge K\)，使用[两组连续列](gamma_period_log_allpowers_zh.md)及相同的倍数 \(e_i\)。每组的第一方阵模 \(p\) 可逆。由上式，第二方阵模 \(p\) 等于第一方阵乘 \(qH_{s_i-1}\)，因为 \(r-1,i<K\le q\)，而 \(s_i-K\le j<s_i\) 之间无新的 \(q\) 倍数。两个比例不等，故合并后的 \(2K\) 阶矩阵可逆。

## 小素数幂

当 \(q<K\) 时选 \(J=\lfloor m/2\rfloor-K\le j\le m-K\)。若有行关系，将它作用于 \(y^l\)，得序列 \(b_l\) 满足 \(\Delta^J b_l=0\) 于 \(K\le l\le m\) 的可用范围，理由与[一次插值](gamma_period_log_explift_zh.md)相同。在模 \(q\) 的每个余数类 \(l=a+qt\) 上它等于一个次数小于 \(d=\lceil J/q\rceil\) 的多项式 \(P(t)\)。记 \(h\) 为同类行下标 \(i=a+qu<K\) 的个数。因为模 \(p\) 有
\(qH_{l-i-1}\equiv H_{t-u-1}\)，所以
\[
 P(t)=\sum_{u=0}^{h-1}\frac{b_u'+c_u H_{t-u-1}}{t-u}.
\]
这里 \(qH_i\) 的贡献并入 \(b'_u\)，\(c_u\) 为二阶行系数。令 \(D(t)=\prod_{u<h}(t-u)\)，用
\(H_{t-u-1}=H_{t-1}-\sum_{v=1}^u1/(t-v)\) 得
\[
 H_{t-1}C(t)D(t)=N(t),\qquad
 C(t)=\sum c_u D(t)/(t-u),\quad \deg N<d+2h .
\]
若 \(C\) 非零，以连续两点的方程交叉相乘并代入 \(H_t-H_{t-1}=1/t\)，得到
\[
 F(t+1)-F(t)=1/t,\qquad F=N/(CD).
\]
清分母时直接交叉相乘，故 \(C\) 在取值点有零点也不影响。清分母后次数至多 \(d+4h\)，点数至少 \((m-K)/q-2\)，大于次数，因为 \(m\sim25K,\ q<K\)。所以是有理函数恒等式，逐次平移求和矛盾。于是 \(C=0\)，由留数得各 \(c_u=0\)，再由一次插值各 \(b'_u=0\)。这证明满秩，按各列模数合并即得结论。

## 若 \(\gamma=A/B\)，前若干二阶积分能同时到哪里

令 \(U\) 为 \(Bz^m\) 加差分修正，\(V\) 为常规取整后非对数项的系数多项式，\(G\) 为二者对应的对数多项式。以下均在模 \(y^K\) 下进行，记 \(L=\log z\)。同余目标取
\[
 C=\mathcal H U+LU\in\mathbb Z[y]/y^K,\qquad
 \mathcal T U-\tfrac12 L^2 U
 \ \text{第 }i\text{ 项落在 }D_{n-i}^{-1}\mathbb Z .
\]
这合法，因为 \(U\equiv Bz^m\) 已固定，且 \([y^l]L^2/2=H_{l-1}/l\) 对 \(l\ge1\) 成立。于是 \(V+C-\gamma U=0\)，由指数精度构造的取整保证。

定义
\[
 E(z)=z^{-1}\int e^{-t/z}G(t)\log t\,dt.
\]
对 \(\Gamma(1+s)z^s(\partial_s\mathcal B_s U+\mathcal B_s V+(\psi(1+s)+L)\mathcal B_s U)\) 在 \(s=0\) 求导，利用普通矩消失，可得
\[
 E(z)=\zeta(2)U+2\mathcal T U+\mathcal H V+(L-\gamma)\mathcal H U.
\]
将 \(\mathcal H U=C-LU\) 代入。由于 \(\gamma U=Az^m\)，而 \([y^i]\mathcal H V\) 的分母整除 \(D_{n-i}\)（将 \(V\) 在 \(y\) 基展开，使用对角项和严格上三角项公式），对充分大 \(n\) 得
\[
 [y^i]E\in (-1)^i B\binom mi\zeta(2)+D_{n-i}^{-1}\mathbb Z .
\]

对 \(0\le i<h=\lfloor n/10000\rfloor\)，可以同时达到各陪集的最近零点。先按[全素数幂](gamma_period_log_allpowers_zh.md)中的范数界构造。取 \(|y|=10^{-4}\) 时 \(\Re(1/z)\ge1-10^{-4}\)。在投影和取整的柯西不等式中，把带权因子换为 \(e^{10^{-4}t}(1+|\log t|)\)。对所有 \(j\le n\)，在 \(e_j(t)e^{-t}dt\) 下其平方均值的平方根至多 \(O((1-2\cdot10^{-4})^{-(n+1)/2}\log(n+2))\)，由直接换元可见。故圆周上的误差指数比原始取整的 \(0.02800\ldots\) 至多损失 \(0.00011\)，再以柯西系数界损失 \(0.00093\) 以下。于是各坐标小于 \(e^{-0.025n}\)，再用[同时调整](gamma_period_log_vector_grid_zh.md)即得所述结论。

[有限域秩检查](../check_gamma_period_log_doublejet.py)取十二个 \(m\) 值，分别用 \(K=\lfloor m/25\rfloor,\lfloor m/10\rfloor\)，检查所有 \(p\le m\) 的相应矩阵。24 组均为满行秩。
