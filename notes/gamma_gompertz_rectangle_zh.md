# 加宽 Hankel 矩阵后的全部不变量上界

沿用[方阵中的递推](gamma_gompertz_smith_zh.md)，取 \(n\ge2,\ m\ge0,\ x\in\mathbb Z\)。令 \(d=n-1,\ N=3d+1,\ L=\operatorname{lcm}(1,\ldots,m+6d+2)\)。考察 \(n\) 行 \(5d+3\) 列的整数矩阵
\[
 M_{ij}=L(p_{m+i+j}-xq_{m+i+j})\qquad (0\le i\le d,\ 0\le j\le5d+2).
\]
则全部 \(n\) 个 Smith 不变量都整除
\[
 K=2L(N(N+m+1)-2).
\]
特别地，当 \(m=O(n)\) 时，所有满阶子式的最大公因数的对数为 \(O(n^2)\)。

## 三次幂消除二阶微分带来的损失

定义 \(\ell(t^j)=L(p_{m+j}-xq_{m+j})\)。若整数多项式 \(P\) 次数至多 \(d\)，满足
\[
 \ell(Pt^j)\equiv0\pmod{p^b}\quad(0\le j\le5d+2)
\]
且系数不全被素数 \(p\) 整除，则 \(p^b\mid K\)。事实上令 \(\theta=t\,d/dt\)，用算子
\[
 \mathcal D=t^2-2t(m+2+\theta)+(m+1+\theta)^2 .
\]
由递推，对任意次数至多 \(6d\) 的多项式 \(U\)，
\[
 \ell(\mathcal DU)=L\left(2\int_0^1t^{m+1}U(t)\,dt-U(1)\right).
\]
取 \(U=P^3t^i,\ 0\le i<N\)。因最多求导两次，\(\mathcal DU\) 是 \(P\) 与某个次数至多 \(5d+2\) 的整系数多项式的乘积。故右端均为零模 \(p^b\)。把 \(P^3\) 的系数列记作 \(w\)，以上意味着
\[
 L(2C-\mathbf1\mathbf1^t)w\equiv0\pmod{p^b},\qquad C_{ij}=1/(m+2+i+j).
\]
由[逆矩阵公式](gamma_gompertz_smith_zh.md)，得到 \(Kw\equiv0\pmod{p^b}\)。多项式环 \(\mathbb F_p[t]\) 无零因子，故 \(w\) 存在单位坐标，有 \(p^b\mid K\)。

若矩阵行秩不足，取非零本原整数左核向量，以上推导对任意 \(b\) 成立，矛盾。因此行秩为 \(n\)。取 Smith 标准形最末一行的幺模行变换向量，便知最大不变量整除 \(K\)。

[整矩阵核验](verify_gamma_gompertz_smith.py)对 336 组矩形矩阵计算了最大 Smith 不变量，全部满足整除式。

