# 稀疏下标上的最小代价与连分数空隙

令 \(X=2^k,\ T=X^2\)，取[整段检验](gamma_harmonic_packet_zh.md)的对数多个下标 \(j\)，底数 \(p=2,3\)。定义
\[
 C_k=\max_{p,j}\ \min_{\substack{b,c\in\mathbb Z\\X\le y=b+cg\le3X}}
 \max\{1,|c|/T,T|a_py-1/y-j|\}.
\]
令 \(D_T(\xi)\) 为在 \(\xi\) 的全部收敛分母 \(q\) 中取 \(\max(q/T,T/q)\) 的最小值。以下结论引用前文用到的曲线周期定理。
\[
 C_k\asymp D_T(g)\asymp D_T(\gamma).
\]

取实现 \(D_T(g)\) 的分母 \(q\)，用前文的网格舍入，在 \(0\le c<q\) 时可将 \(y\) 调至距离目标正根 \(O(1/q)\) 以内。因 \(a_p-\log p=O(X^{-8})\)，得上界。

反之若沿子列 \(C_k=o(D_T(g))\)，取 \(T\) 两侧相邻收敛分母 \(q,Q\)，允许 \(Q=\infty\)。则 \(q=o(T)\)，\(Q/T\to\infty\)，且
\[
 \|q r_p(j)\|\ll C_k(q/T+T/Q)+qX^{-7}=o(1)
\]
对所有选定下标成立。由前文二阶差分加倍及两个倒数对数的同时逼近下界，得矛盾。

对任意实数 \(\xi\)，令
\[
 \lambda_T(\xi)=\min_{b\ge1,\ b\in\mathbb Z}\max(b/T,T\|b\xi\|).
\]
若 \(q\le T<Q\)，用 \(b=q\) 给出 \(\lambda_T\le1/D_T\)。对 \(b<q\)，最佳逼近性质给出 \(\|b\xi\|\ge1/(2q)\)。对 \(q\le b<Q\)，有 \(\|b\xi\|\ge1/(2Q)\) 以及 \(b/T\ge q/T\)。对 \(b\ge Q\) 用 \(b/T\ge1\)。故 \(\lambda_T\ge1/(2D_T)\)。又
\[
 \lambda_T(\xi')\le(1+T^2|\xi'-\xi|)\lambda_T(\xi).
\]
双向代入 \(g,\gamma\) 即得所述比较。

## 连续尺度

若 \(\gamma=a/b\) 既约，则 \(C_k\asymp 4^k/b\) 最终成立。若 \(\gamma\) 无理，记其收敛分母为 \(q_i\)，则
\[
 \log_4 C_k=\min_i|k-\log_4 q_i|+O(1).
\]
因此在两个相邻分母的对数之间，代价对数以斜率 1 上升再以斜率 \(-1\) 下降，误差有界。记无理性指数为 \(\mu\)，则
\[
 \liminf_k \frac{\log C_k}{k\log4}=0,\qquad
 \limsup_k \frac{\log C_k}{k\log4}=1-2/\mu .
\]
最大相对高度在两相邻对数的中点达到，整数取整损失有界。再用 \(\mu=1+\limsup_i\log q_{i+1}/\log q_i\) 即得。即便 \(\mu=\infty\)，下极限仍能区分有理和无理情形。
