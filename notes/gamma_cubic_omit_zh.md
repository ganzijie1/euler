# 略去一个素数的代价

固定整数 \(s\ne0,a\) 和 \(B\ge1\)。给定充分大的 \(R\) 和素数
\[
 R^{29/27}\le q\le R^{10/9},
\]
总能在 \([R/4,1000R^{10/9}]\) 上找到整数权重，满足
\[
 \sum w_n=s,\qquad\sum w_n\log n=0,\qquad
 \sum w_n U(n)=a+\frac{Bz}{q},\quad z\in\mathbb Z,\quad q\nmid z,
 \qquad \sum|w_n|\ll_{s,B,\epsilon} R^{52/27+\epsilon}.
\]
对每个 \(\ell\ne q\)，投影都在 \(\ell\) 处为整，且满足模 \(\ell^{v_\ell(B)}\) 的候选值条件。这里只需 \(R\) 充分大使 \(q\nmid B\)。无需假定 \(s\gamma=a\)。

取[分组构造](gamma_cubic_blocks_zh.md)的初始投影 \(A_0\)，选择距 \(q(A_0-a)/B\) 最近的非 \(q\) 倍数 \(z\)。于是
\[
 |A_0-a-Bz/q|\le B/q .
\]
按[稀疏路径证明](gamma_cubic_paths_zh.md)消去来自 \(A_0\) 的大素数。单独保留 \(q\)，将 \(d_q\) 所在节点分配到相应二叉树中。该节点下标 \(q\) 属允许范围，且 \(q\mid d_q\)，新增路径的代价为 \(O(q)\)。其余分配不变。根上的初始差额成本由 \(O(R^3 B/q)=O_B(R^{52/27})\) 控制。全部模条件和高度估计随之成立。

所以若只用逐素数的整性条件和任意固定模数 \(B\) 上的目标值来证明[整数最小值判据](gamma_cubic_report_zh.md)，上述范围内的任一素数都不能简单略去。
