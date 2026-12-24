# 临界插值矩阵的素数分块

设 \(n=2m+2+\eta,\ \eta\in\{0,1\}\)，\(R=2m+1,\ N=3m+2+\eta\)。[插值矩阵](gamma_hp_three_zh.md)从右向左编号为
\[
 T_{ii}=H_{R-i}-H_i+2H_{i+\eta}-H_{N-i}-c,\qquad
 T_{ik}=1/(k-i)\quad(k\ne i),\qquad 0\le i,k\le R .
\]
设 \(c\) 为固定有理数。对每个充分大的 \(m\)，所有满足
\[
 m+3<p\le N/2
\]
的素数都有 \(v_p(\det T)=-(R+1)\)。

## 证明

取 \(p\) 不整除 \(c\) 的分母且 \(p^2>N\)。由 \(pH_j\equiv H_{\lfloor j/p\rfloor}\pmod p\)，考虑 \(pT\) 模 \(p\) 后按下标模 \(p\) 分块。置 \(r=R-p,\ a=N-2p\)，于是 \(0\le a<r<p-1\)。每个 \(0\le i\le r\) 与 \(i+p\) 配对。若 \(0\le i\le a\)，其块为
\[
 \begin{pmatrix}-1/2&1\\-1&0\end{pmatrix}.
\]
事实上左上角为 \(H_1-H_2\)，右下角为 \(-H_1+2H_1-H_1=0\)。
若 \(a<i\le r\)，其块为
\[
 \begin{pmatrix}0&1\\-1&1\end{pmatrix}.
\]
这两个块的行列式均为 1。剩下 \(r<i<p\) 的单点块对角为 \(-1\)，唯一例外是 \(\eta=1,\ i=p-1\) 时为 1。故整个矩阵模 \(p\) 可逆，得证。

## 结论

由素数定理，这一段素数给出的既约分母对数至少为
\[
 (2m+2)\sum_{m+3<p\le N/2}\log p=(1+o(1))m^2 .
\]
反方向，矩阵各项的分母都整除 \(\operatorname{den}(c)\operatorname{lcm}(1,\ldots,N)\)，故分母对数为 \(O_c(m^2)\)。因此该行列式既约分母的对数为 \(\Theta(m^2)\)。

取 \(m=\lfloor n/2\rfloor-1\)，这证明对每个固定有理 \(c\)，[恒等关系基](gamma_hp_critical_zh.md)的两次数最终均为 \(\lfloor n/2\rfloor,\lceil n/2\rceil\) 中相应的一个。这个办法对有理参数省去了实数范围限制。行列式自身有大分母，逆矩阵解方程时这些素数可能消去。特别地 \(T^{-1}=p(pT)^{-1}\) 的元素反而都有至少 1 的 \(p\) 进赋值。
