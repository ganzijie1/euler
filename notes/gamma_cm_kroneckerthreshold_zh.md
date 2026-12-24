# 按不同素因子个数计量的分界

沿全部模数按整除取极限，用前文[相容系数](gamma_cm_kroneckerall_zh.md)的记号。考察
\[
 X_q=\sum c_q(h)W_q(h),\qquad B(q)=\sum |c_q(h)|,
\]
系数为整数，求和均取正代表。若 \(X_q\to y\) 且 \(B(q)=o(\omega(q))\)，则 \(y\in\gamma\mathbb Z\)。若还要求指数导子均值趋于 \(k\)，在[指定条件](gamma_cm_dirichlet_zh.md)下必有 \(y=k\gamma\)，且导子在每个有限 \(L^r\) 中趋于 \(k\)。

事实上，沿 \(q=m!\)，由[阶乘塔公式](gamma_cm_kroneckerfactorial_zh.md)的逐项估计，有
\[
 \sup_h |W_q(h)-\gamma\mathbf1_{h=1}|=O(\log m/m).
\]
原始特征修正的逐点界来自
\(\sum_{\ell\le m}\log\ell/((\ell-1)\varphi(\ell^{v_\ell(m!)}))=O(1/m)\)，按 \(\sqrt m,m/2\) 分段即可。因 \(\omega(m!)\sim m/\log m\)，有 \(X_{m!}=c_{m!}(1)\gamma+o(1)\)。整数系数故最终固定。导子均值为 \(c_q(1)\)，其余部分的 \(L^r\) 范数至多 \(B(q)(2/\varphi(q))^{1/r}\)。

相反，允许 \(B(q)=O(\omega(q))\) 时，由[二叉树构造](gamma_cm_kroneckerall_zh.md)，联合极限集合为 \(\mathbb R\times\mathbb Z\)。只要取有限个构造之和或差，再加 \(k W_q(1)\) 即可。前一档的联合极限集合恰为 \(\{(k\gamma,k):k\in\mathbb Z\}\)。特别地在前一档若能证明任何极限对 \((b,k)\) 满足 \(b\in\mathbb Z\Rightarrow k=0\)，就和 \(\gamma\) 无理性等价。
