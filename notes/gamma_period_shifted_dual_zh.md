# 小范数对偶函数的多项式限制

令 \(H_j\) 为调和数，\(e_j=t^j/j!,\ d\mu=e^{-t}dt\)。对各 \(N\) 考虑实函数 \(h=h_N\)，其本质上界为 \(\exp(o(N))\) 或更小。设所有 \(0\le j\le N\) 上
\[
 a_j=\int h e_j\,d\mu\in\mathbb Z,\qquad
 b_j=\int h e_j(\log t-H_j)d\mu\in\beta+\mathbb Z.
\]
以下推导待复核。存在次数 \(o(N)\) 的整数值多项式 \(P\)，使得在 \(N/2\le j\le 3N/4\) 上
\[
 a_j=P(j),\qquad b_j=P'(j)-\gamma P(j)+O(e^{-cN}).
\]
若固定 \(\beta\) 是有限无理性指数的无理数，则 \(P\) 必为常数。因此这类对偶构造会迫使某个整数 \(m\) 满足 \(|m|\le\exp(o(N)),\ \|m\gamma+\beta\|\le e^{-cN}\)。

## 整数矩形成短次数多项式

取整数 \(l=o(N)\) 使 \(\binom{\lfloor N/4\rfloor+l}l^{1/2}>\|h\|_\infty\)。这是可行的，例如取 \(l=\lceil\sqrt{N(1+\log^+\|h\|_\infty)}\rceil\)。由[整数基本块](gamma_laguerre_lattice_zh.md)估计，\(a_j\) 的 \(l\) 阶差分在 \(N/4\le j\le N-l\) 上绝对值小于一，故为零。牛顿插值得到整数值多项式 \(P\)，其次数小于 \(l\)。

存在实多项式 \(T(t)\)，次数小于 \(l\)，使 \(\int T e_jd\mu=P(j)\)。事实上 \(e_k\) 的像为 \(\binom{j+k}k\)。又 \(P\) 在 \([-l,0]\) 的整数点上绝对值至多 \(\exp(o(N))\)，用从 \(\lceil N/4\rceil\) 开始的牛顿展开，差分至多 \(2^l\|h\|_\infty\)，二项式系数至多 \(\binom{2N}l\)。由 \(\binom{j+k}k=(-1)^k\binom{-j-1}k\)，\(T\) 的阶乘基系数也至多 \(\exp(o(N))\)。因此在各 \(e_jd\mu\) 下 \(T\) 的平方均值根至多 \(\exp(o(N))\)，因为
\(\int e_k^2 e_jd\mu=\binom{j+2k}{2k}\binom{2k}k\)。

## 导数与剩余

对多项式 \(T\) 逐项求导有
\(\int T e_j(\log t-H_j)d\mu=P'(j)-\gamma P(j)\)。
而在指定中段，\(h-T\) 对 \(e_jd\mu\) 下次数至多 \(\lfloor N/4\rfloor\) 的多项式正交。[对数投影](gamma_period_log_lift_zh.md)与柯西不等式给出指数小余项。

若 \(P\) 不恒定，取中段不同取值的两个指标，交叉相乘消去 \(\gamma\)。由牛顿公式 \(D_lP'(j)\) 为整数，其中 \(D_l=\operatorname{lcm}(1,\ldots,l)\)，因为 \(\partial_x\binom{x}k\) 由 \((1+t)^x\log(1+t)\) 取系数得到。于是
\[
 \|D_l(P(i)-P(j))\beta\|\le e^{-cN+o(N)} .
\]
非零整数倍率为 \(\exp(o(N))\)，与有限无理性指数矛盾。
