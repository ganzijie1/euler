# 零输出子格与全部可行格的余体积主项相同

对[固定比例窗口](gamma_tree_all_volume_zh.md) \(0<\theta<1/3\)，令 \(\mathcal L_0\subset\mathcal L\) 再满足 \(A=B=0\)。则
\[
 \log\operatorname{covol}(\mathcal L_0)
 =\log\operatorname{covol}(\mathcal L)+o(N^2).
\]
下面给出两个输出独立、权重高度 \(e^{o(N^2)}\) 的构造。这里高度指最大绝对值。这个界距离需要的 \(e^{O(N)}\) 仍有差距。

## 控制反演分母

选取 \(1\le j\le N/3\) 中只含 \(\le N/\log N\) 素因子的下标，称作可选点。这段内被剔除的个数为 \(o(N)\)，因为
\(\sum_{N/\log N<p\le N} N/p=O(N\log\log N/\log N)\)。
所有可选点及其二倍、三倍的最小公倍数的对数为 \(O(N/\log N)\)，由素数定理或对数估计可见。因此[逆变换](gamma_tree_index_zh.md)清分母的额外对数代价为 \(O(N^2/\log N)\)。

第一组从 \(e_1\) 开始，仿照[补列方法](gamma_tree_all_volume_zh.md)用可选点上的 \(e_{dj}-e_j\)（\(d=2,3\)）消掉前 \(n-1\) 个倒数矩，并让每组系数和为零。对每阶 \(l\)，用 Bézout 等式
\[
 (2^l-1)u_l+(3^l-1)v_l=g_l=\gcd(2^l-1,3^l-1)
\]
取两组目标矩为 \(2^l u_l/g_l,3^l v_l/g_l\)，其位数为 \(O(N)\)，公分母对数为 \(O(N^{3/2})\)。由此质量为 1，对数和为零。

Vandermonde 解在节点 \(1/j\) 处的 Lagrange 基可写成
\(\prod_{i\ne j}j(iX-1)/(i-j)\)。因此插值系统的额外分母整除 \((N!)^2\)，绝对值放大至多 \(e^{O(N\log N)}\)。清掉权重及调和数分母后得到所需第一组。

第二组只用 \(e_{2j}-e_j\)。固定 \(2\theta<\alpha<\beta<2/3\)，取 \(\alpha N<p<\beta N\) 的素数。在 \(j<p/2\) 取 \(n\) 个可选点，另取 \(p/2<j_*<\min(p,N/3)\) 的一个可选点。令 \(j_*\) 的系数为 1，在其余点上插值，使总系数及前 \(n-1\) 个倒数矩为零。由模 \(p\) 互异性其余系数均在 \(p\) 处整，而 \(H_{2j_*}-H_{j_*}\) 赋值为 \(-1\)，故调和输出非零。高度仍符合要求。

## 余体积比较

这两向量连同零输出子格的一组基生成 \(\mathcal L\) 的有限指数子格，所以 \(\operatorname{covol}(\mathcal L_0)\ge e^{-o(N^2)}\operatorname{covol}(\mathcal L)\)。反向用输出格是整数子格，其二维余体积至少为 1。在已消去对数的空间中输出泛函可写成 \(\sum a_m,\sum a_m S_m\)，二者范数至多 \(O(\sqrt N)\)，故余体积公式给出 \(\operatorname{covol}(\mathcal L_0)\le O(N)\operatorname{covol}(\mathcal L)\)。
