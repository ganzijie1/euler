# 对数任意次幂宽度的单侧逼近

固定 \(A>0\)，取整数 \(d>A+1\)，固定 \(d\) 个不同奇素数。记 \(L=\log N,\ h=L^{-A}\)。充分大 \(N\) 时，在 \((Ne^{-h},N]\) 内能找到至多 \(d+2\) 个只含这些素因子的奇节点和整数权重，使
\[
 \sum w_n=1,\quad\prod n^{w_n}=1,\quad
 \sum|w_n|=O(L^{A+1}).
\]
只有最大节点为负权重，且
\[
 0<\gamma-\sum_n w_n f_n
 =\frac{1+2L+O(Lh)}{12N^2}.
\]
这一步不预设任何关于 \(\gamma\) 的逼近。所需节点数与 \(N\) 无关。

## 格的覆盖

写 \(\ell=(\log p_i)_{i=1}^d\)。由[曲线周期子空间定理](https://math.mit.edu/~drew/leopoldt/#CurvePeriodApproximation)，对任意固定 \(\epsilon>0\)，
\[
 |\ell\cdot v|\gg_\epsilon |v|^{1-d-\epsilon}
 \qquad(0\ne v\in\mathbb Z^d).
\]
这里用唯一分解排除有理关系，在每个有理子空间上用该线性型与其余独立坐标型，按[四分之一阈值](gamma_bernoulli_oddquarter_zh.md)中的递降法即可。

令 \(\Pi\) 是向 \(\ell^\perp\) 的正交投影。对 \(X\to\infty\)，把整数格映成
\[
 v\longmapsto (X^{-1}\Pi v,\ X^{d-1}\ell\cdot v).
\]
体积固定，最短长度至少为 \(X^{-o(1)}\)。事实上，长不超过一时 \(|v|\ll X\)，故最后坐标的绝对值至少为 \(c_\epsilon X^{-\epsilon}\)。由 Minkowski 第二定理，最大逐次极小值至多为 \(X^{o(1)}\)，取 \(d\) 个独立短向量张成子格即可把覆盖半径也界为 \(X^{o(1)}\)。

取 \(A/(d-1)<\tau<1,\ X=L^\tau\)。因而可同时逼近任意指定的投影和对数值，误差分别为 \(o(L)\) 和 \(o(h)\)。

## 取整后的余量单独使用一个节点

先取正向量 \(\alpha\) 满足 \(\ell\cdot\alpha=1\)。以上述覆盖选整数向量 \(m=L\alpha+o(L)\)，使 \(\ell\cdot m=L-h/4+o(h)\)。取 \(z=\prod p_i^{m_i}\)。在 \(\ell^\perp\) 上选以原点为内部点的 \(d-1\) 维单纯形，顶点 \(b_i\) 的长度都小于 \(\min_j\alpha_j/(10d)\)。再选 \(d\) 个整数向量 \(v_i\)，使
\[
 \Pi v_i=L b_i+o(L),\qquad \ell\cdot v_i=h/(4d)+o(h).
\]
解 \(\sum t_i v_i=m\)。则 \(t_i\asymp L/h\) 且皆为正。为看清此点，将投影行除以 \(L\)，对数行除以 \(h\)，未知量改为 \(t_i h/L\)。右端相应再乘 \(h/L\)，极限为 \((0,1)\)。极限矩阵的列为 \((b_i,1/(4d))\)，可逆且解为正。

令 \(k_i=\lfloor t_i\rfloor\)，则
\[
 v_* =m-\sum k_i v_i=\sum(t_i-k_i)v_i
\]
为整数向量，投影长度至多 \(L\min\alpha_j/10+o(L)\)，对数值在 \([0,h/4+o(h)]\) 内。对 \(v_i\) 和 \(v_*\)，向量 \(m-v\) 均非负。因此 \(z\exp(-\ell\cdot v)\) 是窗口内的奇整数。对每个 \(v_i\) 在这个点放 \(k_i\)，在 \(z\) 放 \(-k_i\)。对非零 \(v_*\) 同法放一次。最后在 \(z\) 加一。向量恒等式给出乘积一，前缀均非负。

## 误差

各个向下移动的对数距离记为 \(\delta_j\)，次数记为 \(k_j\)，包含可能出现的余量。由 \(\sum k_j\delta_j=\log z\) 和 \(0<\delta_j<h\)，
\[
 \sum w_n/n^2=z^{-2}\left(1+\sum k_j(e^{2\delta_j}-1)\right)
 =N^{-2}(1+2L+O(Lh)).
\]
由[正核表示](gamma_bernoulli_oddthreepoint_zh.md)得严格正误差，渐近展开的余量 \(O(N^{-4}L^{A+1})\) 可以吸收。

对数条件还给出窗口内任意此类整数列的总变差至少为 \(2L/h-1\)，因为正权重的总和乘 \(h\) 至少为 \(L\)。故上述权重的量级最优。[公共分母障碍](gamma_bernoulli_commonprimes_zh.md)给出调和投影既约分母的对数等价于 \(N\)。
