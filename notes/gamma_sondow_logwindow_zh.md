# 线性和近三次两种高度的分界

取 \(J=2^l\) 充分大。固定[一次窗口](gamma_sondow_linearwindow_zh.md)用到的绝对常数 \(c,C\)，考察 \(cJ\le j\le CJ\) 上的整数权重，要求
\[
 1\le |B|=\left|\sum b_j\right|\le J^2/l,\qquad
 \prod [j(j+1)]^{b_j}=2^t,\quad 1\le |t|\le l,\qquad
 \sum b_j(6H_j-1/(j(j+1)))\in\mathbb Z.
\]
记最大系数绝对值的最小值为 \(U_l\)。采用[曲线周期子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184)的 \(\log2\) 特例。

* 总有 \(U_l\le J^3 l^{-1+o(1)}\)。
* 若 \(\gamma\) 有理，则 \(U_l=J^3 l^{-1+o(1)}\)。
* 若 \(\gamma\) 无理，则无穷多个 \(l\) 上 \(U_l\ll J\)。

因此无穷多个 \(l\) 上的 \(U_l\le J^3/l^{1+\epsilon}\) 已足以推出无理性，任意固定 \(\epsilon>0\) 均可。

由[交替区间](gamma_sondow_masscapacity_zh.md)，若 \(d_l\) 为上述 \(B,t\) 中的最小 \(\|6B\gamma+3t\log2\|\)，则
\[
 J^3d_l\ll U_l\ll J+J^3d_l .
\]
子空间定理在无穷位取 \(X,3vX\log2-Y\)，不需要有限位。对固定非零整数 \(v\) 得 \(\min_{1\le t\le l}\|3vt\log2\|\ge l^{-1-o(1)}\)。若 \(6v\gamma\) 为整数，就得到第二条的下界。取 \(v=1\)，对 \(3\log2\) 的 Dirichlet 逼近给出分母 \(q\) 满足 \(l^{1-o(1)}\le q\le l\)，用这个网格逼近 \(-6\gamma\) 得第一条。

设 \(6\gamma\) 无理。取其收敛分母 \(q\)，令 \(l\) 为满足 \(2^{2l}/l\le q/2\) 的最大整数，则 \(J^2/l\asymp q\)。对 \(1\le |B|\le J^2/l\) 有 \(\|6B\gamma\|\ge 1/(2q)\gg l/J^2\)。比较
\[
 6b\gamma+3s\log2\bmod1,\qquad
 0\le b\le\lfloor J^2/l\rfloor,\quad 0\le s\le l .
\]
其中有两点圆周距离至多 \(J^{-2}\)，由两个一维下界得两坐标的差均非零。故 \(d_l\le J^{-2}\)，得证。这个推导使用无理假设来排除乘积指数为零的情形。
