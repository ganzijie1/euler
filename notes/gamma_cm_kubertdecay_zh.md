# 全体既约参数上的衰减

令 \(f\) 是有理圆周上的复值奇函数，满足全部倍数分布关系。置
\[
 M(t)=\max_{(a,t)=1}|f(a/t)|.
\]
若 \(f\ne0\)，则 \(M(t)=O(1/t)\) 不可能。另一方面，[全部对称节点上的同时插值](gamma_cm_kubertgrid_zh.md)对于 \(|y_q|\le C/q\) 可达到
\[
 M(t)\le t^{-1+o(1)} .
\]
尤其，在该文预印本假设下，即使对所有有理 Gamma 对数的导数要求这个衰减速度，也可同时有 \(\partial\gamma=0\) 及 \(\partial\log P_n=1\) 最终成立。

## 必要下界

取有非零值的一层 \(m\)，选模 \(m\) 的奇特征 \(\chi\) 使
\[
 B_m=\sum_{a\bmod m} \overline{\chi(a)} f(a/m)\ne0 .
\]
这样的特征由有限群正交性存在。对 \(t\) 为 \(m\) 的倍数，用提升特征在模 \(t\) 的单位上作相同求和，记为 \(B_t\)。对 \(p\nmid t\)，在每个单位的 \(p\) 个提升中去掉分子被 \(p\) 整除的一项，得到
\[
 B_{pt}=(1-\overline{\chi(p)})B_t .
\]
取不同的 \(p_i\equiv-1\bmod m\)，令 \(t_k=m\prod_{i\le k}p_i\)。Dirichlet 算术级数定理保证可以无限选取。于是
\[
 t_k M(t_k)\ge |B_m|2^k .
\]
若按递增次序选这一类中的全部素数，固定模数的算术级数素数定理给出 \(\log t_k\sim k\log k\)。故
\[
 \limsup_{t\to\infty}
 \frac{\log(1+t M(t))\log\log t}{\log t}\ge\log 2 .
\]

## 插值函数的上界

采用单特征构造，记 \(q\) 对应导子 \(d=d(q)\)。对 \(d\nmid t\)，该项贡献为零。对 \(d\mid t\) 和既约分子 \(a\)，单位变量替换使其绝对值与 \(a=1\) 时一样。若 \(t\) 偶，则 \(q\mid t\)，该项贡献至多
\[
 |b_q| 2^{\omega(t)}/\varphi(t).
\]
若 \(t\) 奇，则 \(q=2d\)，在 \(d\) 层要除掉 \(1-\chi_q(2)\)。可在[单个导子的选择](gamma_cm_kubertgrid_zh.md)中要求
\[
 |(1-\chi_q(2))L(1,\bar\chi_q)|\gg1 .
\]
周期分组给出 \(|L(1,\bar\chi_q)|\le\log d+O(1)\)，所以代价至多 \(O(\log(2t))\)。因 \(|b_q|\le q^{o(1)}\)，且只有 \(q\mid 2t\) 能有贡献，对约数求和即得所述上界。这个估计在提高插值起点时一致。

所以给定 \(\delta,\varepsilon>0\)，还可要求所有 \(t\) 同时满足
\[
 M(t)\le\varepsilon t^{-1+\delta}.
\]
事实上先由一致估计控制所有大分母，再把起始导子提高到剩余有限分母以上。
