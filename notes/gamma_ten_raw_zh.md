# 保持十项模值的整数修正

令 \(p>7\) 为素数，\(u\) 为[十项模解](gamma_positive_ten_zh.md)中的整数表，固定任意整数 \(k,A\) 满足 \(6A\equiv1\bmod p\)。有支撑在 \([p,4p]\) 的整数系数 \(c_n\) 满足
\[
 c_n\equiv pu_n\pmod {p^2},\quad \sum c_n\log n=0,\quad
 \sum c_n=p^2 k,\qquad \sum c_nH_{n-1}=A,
\]
且 \(\max |c_n|\ll p^4(1+|k|\log^2 p+|A|/p^2)\)。

取 \(2^r\in(p,2p)\)。由 \(pu\) 出发，在 \(2^r,2^{r+1}\) 分别加 \(p^2 k(r+1),-p^2kr\)。系数和与对数条件已满足，记当前调和投影为 \(R\)。因 \(4p<p^2\)，全部调和数在 \(p\) 处至多有一阶分母，故 \(6R\equiv1\bmod p\)。令 \(D=\operatorname{lcm}(1,\ldots,4p-1)\)，则 \(v_p(D)=1\)，从而
\[
 \delta=(A-R)/p^2\in D^{-1}\mathbb Z .
\]
取[二倍差分](gamma_tensor_binary_optimal_zh.md)中 \(N=2p\)，把 \(\delta\) 写成 \(\sum_{p\le j<2p}a_j/(2j(2j+1))\)。先模各分母取最小绝对代表，剩余整数的绝对值至多 \(p+|\delta|\)，平均分到 \(p\) 个位置，故 \(\max|a_j|\ll p^2(1+|\delta|)\)。各差分乘 \(p^2a_j\) 即为所求修正。由调和数的对数上界得系数估计。

这组系数保留原始同余，未强制 \(D(n)\mid c_n\) 或全部有理矩消失。固定 \(k\) 后，容许的整数投影恰为 \(1/6\bmod p\) 这一等差数列。所能达到的最小真实误差就是 \(p^2 k\gamma\) 到这列整数的距离。若 \(\gamma=a/b\) 且 \(p\nmid b\)，则 \(b(p^2 k\gamma-A)\) 是非零整数且模 \(p\) 等于 \(-b/6\)。因此对 \(p>7|b|\) 还有下界 \(|p^2 k\gamma-A|\ge(p-|b|)/(6|b|)\)，这里要求 \(b\) 不被 6 整除。若 \(6\mid b\)，同一推理只给出常数量级的下界。
