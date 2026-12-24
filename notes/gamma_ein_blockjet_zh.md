# 按素数分块的低次数插值

沿用[低次数计算](gamma_ein_lowdegree_zh.md)的 \(J_p(D,k)\)。对充分大的 \(k\) 和 \(100\sqrt{k}\le D\le k\) 有
\[
 \sum_p\log J_p(D,k)\ \ge\ 2k\log D-O(k).
\]
关键是对 \(p\ge5,\ p\le k,\ \lfloor k/p\rfloor+3\sqrt p\le D\) 能得到
\[
 J_p(D,k)\ge p^{2\lfloor k/p\rfloor}.
\]

## 分块矩阵

取上文的 \(B_{p,j}(x,U)\)，在 \(U=e^{-x}\) 上等于 \(x^j+O(x^p)\)，系数 \(p\) 整，次数至多 \(3\sqrt p\)。以 \(0\le n\le k\) 为行，以 \(0\le ip+j\le k,\ 0\le j<p\) 为列，作矩阵
\[
 A_{n,ip+j}=p^{2\lfloor n/p\rfloor}[x^n]\operatorname{Ein}(x)^i B_{p,j}(x,e^{-x}).
\]
它在 \(\mathbb Z_{(p)}\) 上可逆。

设 \(d=\lfloor n/p\rfloor\)。指数项系数所需的 \(p\) 分母次数至多 \(d+v_p(d!)\)，当 \(d>0\) 时严格小于 \(2d\)。对 \(\operatorname{Ein}\)，额外代价至多 \(1+v_p(d)\)（若 \(p\nmid n\) 则为零）。在 \(d\ge2\) 时 \(v_p(d!)+1+v_p(d)<d\)，因为 \(v_p(d!)\le(d-1)/(p-1)\) 且 \(v_p(d)\le(d-1)/(p-1)\)。因此正分块中只有第 \(p\) 项可以达到 \(2d\)，其乘以 \(p^2\) 后为 \(-1\bmod p\)。

在乘积中，分块号之和不超过总次数的分块号。要在模 \(p\) 后留下非零项，落在正分块的因子必须全是 \(\operatorname{Ein}\) 的第 \(p\) 项。于是当行分块号大于 \(i\) 时矩阵元为零。等于 \(i\) 时，所有 \(i\) 个因子均取第 \(p\) 项，余下的次数低于 \(p\)。故对角块为 \((-1)^i I\)，最后的不完整块亦如此。这证明可逆性。

令目标向量仅最后一项为 1。用此矩阵在 \(\mathbb Z_{(p)}\) 上解得的线性组合沿曲线消失恰好 \(k\) 阶，首系数为 \(p^{-2\lfloor k/p\rfloor}\)，次数至多 \(\lfloor k/p\rfloor+3\sqrt p\)。

## 对全部素数求和

取 \(L=\lceil4(k+1)/D\rceil\)。对 \(p>L,\ p\le k\) 采用上述估计，对 \(p>k\) 采用纯指数插值。对 \(p\le L\) 取[纯指数部分分式](gamma_ein_lowdegree_zh.md)中同一 \(W\)，将局部估计之和的上限由 \(A\) 换为 \(L\)。正贡献 \(k\log L+O(k)\) 与固定分母的代价 \(R\log((L-1)!)\) 抵消至 \(O(k)\)，余下代价也是 \(O(k)\)。因而
\[
 \sum_p\log J_p(D,k)\ge 2k\log(k/L)-O(k)
 =2k\log D-O(k).
\]

## 另一侧的估计

还可把上界降到 \(k\log k+k\log D+O(k)\)。对 \(p\le L\) 逐项估计任意次数至多 \(D\) 的整系数单项式。各次数 \(n_i\) 对应的阶乘分母总估值不超过 \(k/(p-1)\)，其余来自 \(\operatorname{Ein}\) 的分母给出的对数不超过
\[
 \sum_i\log(1+n_i)\le D\log(1+k/D).
\]
因而该段上界为 \(k\log L+O(k)\)，用了 \(\pi(L)=O(L/\log L)\)。对 \(p>L\) 则用 \(2v_p(k!)\) 即可。合并得所述上界。此估计对加入较高次数的尺度仍成立。
