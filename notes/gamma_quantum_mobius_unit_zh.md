# 路径差的阶乘样本与局部单位

记 \(F(q)=J_q(1/2)/J_0(1/2)=\Gamma(1-q/2)^2/\Gamma(1-q)^2\)，见[路径差公式](gamma_quantum_mobius_jump_zh.md)。对奇素数 \(p\) 及非负整数 \(n\)，记 \(U_p(m)=\prod_{j\le m,\ p\nmid j,\ j>0} j\)。则
\[
 R_p(q)=p^{-q}\frac{F(pq)}{F(q)},\quad
 R_p(-2n)=p^{2n}\left(\frac{(pn)!(2n)!}{(2pn)!n!}\right)^2
 =\left(\frac{U_p(pn)}{U_p(2pn)}\right)^2.
\]
这是把 \((pk)!\) 写成 \(p^k k! U_p(pk)\) 的直接结果。用精确有理数核验了 \(p=3,5,7,11,13\) 和 \(0\le n\le30\) 的全部 155 例。

这些样本在 \(\mathbb Z_p\) 上稠密。由 Morita 函数在正整数的定义及平方消号，唯一连续插值为
\[
 R_{p,\mathrm{loc}}(q)=\frac{\Gamma_p(1-pq/2)^2}{\Gamma_p(1-pq)^2}.
\]
以 \(g_p=-(\log_p\Gamma_p)'(0)\) 记 Morita 对数导数的负值，沿用[多素数比较](gamma_dwork_branch_zh.md)的单位平均归一化 \(\gamma_p=p g_p/(p-1)\)。事实上 \(\log_p U_p(p^{k+1})/p^{k+1}\to-g_p\)。由 \(\Gamma_p(1+t)=-\Gamma_p(t)\) 对 \(t\in p\mathbb Z_p\) 成立，在原点得到
\[
 R_p'(0)=-(p-1)\gamma-\log p,\qquad
 R_{p,\mathrm{loc}}'(0)=-p g_p=-(p-1)\gamma_p .
\]
若在实端额外乘 \(a^{(p-1)q}\)，其中 \(p\nmid a\) 且 \(a\) 为正整数，则局部端乘以 \((a^{p-1})^q\)，两导数分别增加 \((p-1)\log a\) 和 \((p-1)\log_p a\)。这保留了 \(a=1,2,4\) 之间的线性关系。

## 高阶信息

反射公式给出
\[
 F(q)F(-q)=\cos^2(\pi q/2),\qquad
 R_p(q)R_p(-q)=\frac{\cos^2(\pi pq/2)}{\cos^2(\pi q/2)}.
\]
在局部端 \(\Gamma_p(1+t)\Gamma_p(1-t)=1\) 对 \(t\in p\mathbb Z_p\) 成立。也可在 \(t=pk\) 从递推正反两个方向相乘，再用连续性。因此局部乘积恒为 1。实端乘积的对数二次系数为 \(-(p^2-1)\pi^2/4\)，局部端对应系数为零。

## 一阶比较还需要什么

若实端假设 \(\gamma=b\in\mathbb Q\)，只要求将导数的右式写成同形的局部等式，则可指定
\[
 \log_p^{*}(p)=p g_p-(p-1)b=(p-1)(\gamma_p-b) .
\]
这在 \(\mathbb Q_p^\times\) 上给出合法的对数分支，且不改变单位的对数。每一个 \(b\) 均能如此处理。要推出矛盾，仍需能独立限制分支或给出更强的比较定理。此计算将路径差的局部样本与[原有分支障碍](gamma_dwork_branch_zh.md)联系起来。
