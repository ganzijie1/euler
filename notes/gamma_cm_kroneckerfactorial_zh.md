# 全部分圆域上的极限

取 \(q=m!\)，在模 \(q\) 奇特征群上定义
\[
 W_q(h)=-\frac{2}{\varphi(q)}\sum_{\chi(-1)=-1}\bar\chi(h)V_{\chi^*},
 \qquad 1\le h<q/2,\quad(h,q)=1 .
\]
将其作奇延拓。由特征正交性，这些系数在自然投影下相容。以下实端估计不需要超越性假设。

用正代表上的计数二范数，则
\[
 W_q(h)=\gamma\mathbf1_{h=1}+
 \mathbf1_{h\ {\rm prime}}\frac{\log h}{h}+E_m(h),
 \qquad \|E_m\|_2=O(m^{-1/2}).
\]
因此
\[
 \|W_q-\gamma\delta_1\|_2^2\sim\log m/m .
\]

事实上若用模 \(q\) 的非原始 \(L\) 函数的对数导数，由[分圆塔的估计](gamma_cm_kroneckertower_zh.md)得到单项误差 \(O(q^{-3/4})\)，主项为 \(\Lambda(h)/h\)。高次素数幂的平方和至多 \(O(\log^2m/m^3)\)，因为底数须大于 \(m\)。

换回原始 \(L\) 函数时，对每个 \(\ell^e\Vert q\)，仅在特征于这一局部分量平凡时修正，对数导数修正量至多 \(\log\ell/(\ell-1)\)。由 Parseval，此项的二范数至多
\[
 \frac{\sqrt2\log\ell}{(\ell-1)\sqrt{\varphi(\ell^e)}} .
\]
对 \(\ell>\sqrt m\) 且 \(\ell\le m/2\) 有 \(e\ge2\)，由素数定理其和为 \(O(1/\sqrt m)\)。对 \(\ell>m/2\) 用 \(e\ge1\) 得同一界。更小素数由 \(e\ge\lfloor\sqrt m\rfloor\) 可忽略。最后 \(\sum_{\ell>m}(\log\ell/\ell)^2\sim\log m/m\) 由分部求和得到。

## 唯一留下的点

对任意 \(u\in\widehat{\mathbb Z}^\times\)，\(W_{m!}(u)\) 的极限是 \(\gamma(\mathbf1_{u=1}-\mathbf1_{u=-1})\)，且每一层除正负 1 外的最大绝对值趋于零。这说的是逐点和计数二范数的极限，不主张对应的分布有界变差。

在[指定指数导子条件](gamma_cm_dirichlet_zh.md)下，\(\partial_u W_q(1)=1-I_1(u)\)。对 \(u\ne\pm1\) 最终恒为 1。由此若能在这一条序列上交换极限和任一这样的导子，即可推出无理性。
