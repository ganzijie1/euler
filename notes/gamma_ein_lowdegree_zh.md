# 低次数下的算术代价

考察曲线 \((x,U=e^{-x},Y=\operatorname{Ein}(x))\)，也可添入更高次的 \(e^{-x^m},\operatorname{Ein}(x^m)\)。令 \(J_p(D,k)\) 为所有次数至多 \(D\)、系数在 \(\mathbb Z_{(p)}\)、沿曲线在原点消失至少 \(k\) 阶的多项式的第 \(k\) 项系数的最大 \(p\) 进模长。设 \(\sqrt k\ll D\le k\)，下界的隐常数取充分大。则
\[
 3k\log D-k\log k-O(k)
 \le \sum_p\log J_p(D,k)
 \le 2k\log k+O(k).
\]
特别地，\(D=\lceil k/\log k\rceil\) 时主项仍为 \(2k\log k\)。上界见[原点的阶乘指标](gamma_ein_herblot_zh.md)。

## 纯指数坐标提供的基准

取 \(L=\lceil 4(k+1)/D\rceil\)，给节点 \(0,-1,\ldots,-L+1\) 分配尽可能相等的重数 \(r_j\)，和为 \(k+1\)，记 \(R=\max r_j\)。把
\[
 \prod_{j=0}^{L-1}(z+j)^{-r_j}
 =\sum_{j,h} c_{jh}(z+j)^{-h}
\]
作部分分式分解。则
\[
 W(x,U)=\sum_{j,h} c_{jh}x^{h-1} U^j/(h-1)!
\]
沿曲线首项为 \(x^k/k!\)，这是比较无穷远处 \(z^{-l-1}\) 项得到的。次数至多 \(L+R\le D\)。

对 \(p\ge L\)，\(c_{jh}\) 为 \(p\) 整，但 \((h-1)!\) 可能含有 \(p\)。统一估计如下。局部展开 \(\prod_{i\ne j}(i-j+t)^{-r_i}\) 至 \(t^{r_j-1}\) 阶。各项的分母估值含固定部分至多 \(R v_p((L-1)!)\)，附加部分至多 \((r_j-h)\lfloor\log_p(L-1)\rfloor\)。还需计入 \(v_p((h-1)!)\)。

记 \(A=(100L)^2\)，取 \(D\ge 2000\sqrt{k}\) 使 \(A<k\)。对 \(p\le A\) 将上面三项估值上界相加，乘对应的 \(p\) 次幂清除 \(W\) 的局部分母。于是
\[
 \sum_{p\le A}\log J_p(D,k)
 \ge\sum_{p\le A}v_p(k!)\log p
 -R\log((L-1)!)-R\sum_{p\le L}\lfloor\log_p L\rfloor\log p
 -R\sum_{p\le A}\frac{\log p}{p-1}.
\]
由 \(RL=k+O(L)\)，右边为
\(k\log A-k\log L-O(k)\)。这里第二个扣除项为 \(O(RL)\)，最后一个为 \(O(R\log L)\)，而 \(A\le k\) 使第一项为 \(k\log A+O(k)\)。

## 用较大素数插值

对 \(A<p\le k\)，取 \(l=\lceil\sqrt p\rceil\)，给 \(0,-1,\ldots,-l+1\) 分配总和 \(p\) 的平衡重数 \(r_i\)。函数 \(x^j e^{-ix}\)（\(0\le j<r_i\)，这里 \(i\) 为整数下标）前 \(p\) 个 Taylor 系数构成的矩阵在 \(\mathbb Z_{(p)}\) 上可逆。乘每行以对应阶乘后，其转置即次数小于 \(p\) 的多项式到各点导数的 Hermite 插值矩阵。节点模 \(p\) 相异，重数至多 \(p\)，所需阶乘都是单位。

从而存在 \(p\) 整多项式 \(Q_p(x,U)\) 及 \(B_{p,j}(x,U)\)，次数至多 \(3\sqrt p\)，使
\[
 Q_p(x,e^{-x})\equiv\operatorname{Ein}(x)\pmod{x^p},\quad
 B_{p,j}(x,e^{-x})\equiv x^j\pmod{x^p},\quad 0\le j<p.
\]
此处按 \(x\) 的次数精确相等，未将低次项仅约化到有限域。在第 \(p\) 项 \(Q_p\) 最多有一个 \(p\) 作分母，\(\operatorname{Ein}\) 则有两个。因此令 \(k=ap+j\)，多项式
\[
 (Y-Q_p)^a B_{p,j}
\]
沿曲线消失恰好 \(k\) 阶且首项 \(p\) 进模长为 \(p^{2a}\)。次数至多 \(6k/\sqrt p\le D\)。故
\[
 \sum_{A<p\le k}\log J_p(D,k)\ge 2k\log(k/A)-O(k).
\]
对 \(p>k\) 用 \(W\) 即可保证所计对数非负。合并得到
\(2k\log k-3k\log L-O(k)\)，即开头的估计。
