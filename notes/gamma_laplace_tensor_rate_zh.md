# 用张量积消除高阶 Gamma 系数时的绝对误差

取[移位对偶](gamma_laplace_dual_zh.md)中的 \(Q_{jk}\)。令 \(P\) 为下列乘积的有限实线性组合
\[
 \prod_{i=1}^r Q_{j_i k_i}(t_i),\qquad 0\le j_i\le N,\quad 0\le k_i\le m .
\]
把每个 \(Q_{jk}\) 形式地换为
\[
 [z^k]\exp\left(u z+\sum_{\ell=2}^m v_\ell z^\ell\right),
\]
得到多项式 \(\Phi_P(u,v_2,\ldots,v_m)\)。实际积分对应 \(u=-\gamma,\ v_\ell=(-1)^\ell\zeta(\ell)/\ell\)。可以预先把偶指标系数固定为实际值。假定形式化简后对所有剩余变量恒有 \(\Phi_P=A+Su\)。不需假设奇数点 ζ 值的代数独立性。

令 \(d\nu=\prod_i e^{-t_i}dt_i\)。则
\[
 \int |P|\,d\nu\ge |S|\,r^{-1}e^{-CN\sqrt m}.
\]
证明用[有界扰动](gamma_laplace_dual_sharp_zh.md)中的 \(h\)，令 \(H(t_1,\ldots,t_r)=\sum_i h(t_i)\)。对任意 \(j,k\) 有
\[
 \int h(t)Q_{jk}(t)e^{-t}dt
 =[z^k]G(z)\frac{\sin(2\pi z)}{2\pi}.
\]
因此 \(\int PH\,d\nu\) 恰等于在实际参数处沿着
\[
 uz+\sum v_\ell z^\ell\longmapsto uz+\sum v_\ell z^\ell
 +\epsilon\,\sin(2\pi z)/(2\pi)
\]
的一阶导数。偶指标未变，\(u\) 增加 \(\epsilon\)，所以结果是 \(S\)。用 \(\|H\|_\infty\le r e^{CN\sqrt m}\) 即得结论。

## 最佳尺度

固定 \(S=1\)，允许 \(A\) 自由，取所有这些表达式的最小绝对积分的下确界 \(d^{(r)}\)。单变量公式可只使用第一个变量，给出
\[
 r^{-1} e^{-CN\sqrt m}\le d^{(r)}\le e^{-cN\sqrt m}.
\]
上界的系数可用有理数逼近，因为单变量空间由明确的有理函数差生成，形式约束在取有理数组合时仍成立。只要 \(\log r=O(N\sqrt m)\)，负对数的数量级就保持不变。若要求 \(A\) 的分母也小，则有理数逼近的这一步不再免费。本下界不限制依赖正负抵消的真实积分，也未处理假设额外代数关系后才成立的消元。

## 固定符号时去掉对张量个数的依赖

当被积式不变号时，上述 \(r^{-1}\) 可以完全删去。令 \(L=4(N+1)\sqrt{m+1}\)，取 \(\delta=\exp(-C_1 L)\)。在[半圆盘插值](gamma_laplace_dual_sharp_zh.md)中将正弦因子改为
\[
 \exp\big(\pm\delta\sin(2\pi z)/(2\pi)\big)-1 .
\]
当 \(C_1>2\pi+1\) 时，边界上的新因子绝对值至多 \(2\delta |\sin(2\pi z)/(2\pi)|\)。故插值所得两个函数 \(h_\pm\) 的范数至多 \(\delta e^{C_2 L}\)，其中 \(C_2\) 与 \(C_1\) 无关。取 \(C_1\) 足够大，范数不超过 \(1/2\)。这给出正概率测度 \(d\mu_\pm=(1+h_\pm)e^{-t}dt\)，它们对于任意张量次数都满足
\[
 \int P\,d\mu_\pm^{\otimes r}= A+S(-\gamma\pm\delta).
\]
对处处非负的 \(P\)，立即得到 \(\int P\,d\nu\ge |S|\delta\)，与 \(r\) 无关。

对于可变号的 \(P\)，密度的上界为 \((1+\|h_\pm\|_\infty)^r\)，因此以上去掉 \(r^{-1}\) 的结论限于非负或非正的 \(P\)。正测度证明也适用于非线性形式恒等式 \(\Phi_P=F(u)\)。若 \(P\ge0\)，则 \(F\) 必须在整个 \([-\gamma-\delta,-\gamma+\delta]\) 上非负。

