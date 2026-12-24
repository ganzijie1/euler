# 两个指数积分的统一线性逼近判据

令 \(U=\operatorname{Ein}(1),\ V=\operatorname{Ein}(-1)\)，
\[
 G_+=e(U-\gamma),\qquad G_-=e^{-1}(V-\gamma).
\]
前者是 [Gompertz 常数](gamma_laguerre_trace_three_zh.md)，后者是负的 \(\operatorname{Ei}(1)/e\)。记 \(\widehat\omega(x,y)\) 为如下指数的上确界。对任意充分大 \(H\)，存在非零整数三元组 \((a,b,c)\) 满足
\[
 \max(|a|,|b|,|c|)\le H,\qquad |a+bx+cy|\le H^{-\omega}.
\]
允许精确关系。则
\[
 \begin{aligned}
 \gamma\in\mathbb Q&\ \Longrightarrow\
 \widehat\omega(\gamma,G_+)=\widehat\omega(\gamma,G_-)=\infty,\\
 \gamma\notin\mathbb Q&\ \Longrightarrow\
 \min_{\pm}\widehat\omega(\gamma,G_\pm)\le11 .
 \end{aligned}
\]
有理方向取 \(c=0\) 即得。以下证明无理方向。

## 六个函数

以下函数在有理函数域上线性无关，且构成有理微分系统，唯一可能的有限极点为零。写 \(u=\operatorname{Ein}(z), v=\operatorname{Ein}(-z)\)，取
\[
 1,\ e^z,\ e^{-z},\ e^z u,\ e^{-z}v,\ u-v.
\]
微分封闭性由 \(zu'=1-e^{-z},\ zv'=1-e^z\) 得到。独立性可由[两条积分的平移](gamma_ein_value_orbit_zh.md)得到，亦可直接验证。若 \(u,v\) 模 \(\mathbb C(z,e^z)\) 有非平凡线性关系，先归一一个系数为一再求导，可知某个非零常系数组合属于该域。按 \(e^z\) 作形式 Laurent 展开，指数为 \(1,-1\) 的分量要求 \(r'\pm r=C/z\) 有有理解，其中至少一个 \(C\ne0\)，与极点阶矛盾。

所以由 [Fischler–Rivoal 所列 Shidlovskii 定理 A](https://arxiv.org/pdf/2301.01158#page=2)，这些函数在 1 的取值的非平凡整数线性式，系数绝对值至多 \(X\) 时，绝对值至少为 \(c_\epsilon X^{-5-\epsilon}\)。

## 同时消元

假设 \(\gamma\) 无理。取其收敛分数分母 \(q_k\)，令 \(H=q_k-1\)。则 \(0<|b|\le H\) 时 \(\|b\gamma\|\ge1/(q_k+q_{k-1})\)。若两个统一指数都超过 11，取小于二者的 \(w>11\)，对所有这些大 \(H\) 有
\[
 |a+b\gamma+cG_+|,\quad |d+f\gamma+gG_-|\le H^{-w}.
\]
六个系数绝对值均不超过 \(H\)，上述分母选择迫使 \(cg\ne0\)。第一式乘 \(f-g/e\)，第二式乘 \(b-ce\)，相减得
\[
 af-db+dc e-ag/e+cf e U-bg V/e-cg(U-V).
\]
其绝对值为 \(O(H^{1-w})\)，系数至多 \(2H^2\)，且末项系数非零。故绝对值还至少为 \(c'_\epsilon H^{-10-2\epsilon}\)，矛盾。

由此也可无条件断言，在两条式子都要求辅助系数 \(cg\ne0\) 的情形，即使不对 \(\gamma\) 作任何假设，二者中也至少一个不小于 \(c_\epsilon H^{-11-\epsilon}\)。但若 \(\gamma\) 有理，恰好可以在每层选取 \(c=g=0\) 的共同解。

## 同时逼近版本

记 \(\widehat\lambda(x,y)\) 为任意充分大 \(Q\) 存在 \(1\le q\le Q\) 且 \(\max(\|qx\|,\|qy\|)\le Q^{-\lambda}\) 的指数上确界。当 \(\gamma\) 无理，至少一个符号满足
\[
 \widehat\lambda(\gamma,G_\pm)\le 11/12 .
\]
下面只用初等换向。若该符号的线性指数不超过 11 而同时指数超过 \(11/12\)，取中间的 \(\lambda\)。依次记录使两误差的最大值严格创新低的分母 \(q_i\)，并将相应三元组记为 \(v_i=(q_i,p_i,r_i)\)。则第 \(i\) 次误差 \(\ll q_{i+1}^{-\lambda}\)，且相邻向量不成比例。叉积 \(v_i\times v_{i+1}\) 的高度至多 \(C q_{i+1}^{1-\lambda}\)，对 \((1,\gamma,G_\pm)\) 的内积绝对值至多 \(C q_{i+1}^{-\lambda}q_{i+2}^{-\lambda}\)。对每个充分大的 \(H\)，取最后一个满足 \(C q_{i+1}^{1-\lambda}\le H\) 的下标，即有线性指数至少 \(\lambda/(1-\lambda)>11\)，矛盾。若 \(\gamma\) 有理，固定其分母的倍数，用一维狄利克雷定理两个同时指数都至少为一。

## 加强到 \(10/11\)

取线性指数至多 11 的那个符号，此时 \(1,\gamma,G_\pm\) 线性无关。由 [Schmidt–Summerer 所列的转移不等式 (1.6)](https://www.impan.pl/shop/en/publication/transaction/download/product/91742#page=1)，
\(1\le(1-\widehat\lambda)\widehat\omega\)，所以同时指数至多 \(10/11\)。这两个指数的定义中，是否对常数项也要求高度至多 \(H\) 不影响结果，因为在固定点其绝对值至多常数倍的 \(H\)。
