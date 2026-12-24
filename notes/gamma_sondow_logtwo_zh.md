# 任意指定的对数系数与指数小的严格正积分

存在 \(c,\alpha>0\)，使每个充分大的 \(N\) 和每个整数 \(|q|\le e^{\alpha N}\)，都有整系数分子 \(G\)，两变量次数各至多 \(N\)，开单位正方形内严格正，质量为零，且
\[
 0<I(G)=q\log2-A,\qquad D_N A\in\mathbb Z,\qquad I(G)\le e^{-cN}.
\]
可以指定 \(q=2^a\)。这给出一个适用于二进处估计的辅助积分。这里有理项的分母仍要单独处理。

## 对数多项式

取 \(m=\lfloor N/5\rfloor,\ k=m,\ h=\lfloor m/10\rfloor\)，记 \(v=1-t\)，置
\[
 P(t)=t^m\sum_{j=0}^{h-1}\binom{m+j-1}{j}v^j,\qquad
 Z(t)=\frac{P(t)-P(t^2)}{t^m}.
\]
有 \(P(t)\equiv1\bmod v^h\)，故 \(Z\in v^h\mathbb Z[t]\)。直接求导得 \(P'(t)=m\binom{m+h-1}{h-1}t^{m-1}v^{h-1}>0\)，所以 \(0<Z(t)\le\binom{m+h-1}{h-1}=B\) 于开区间。将 \(t^j\) 映到 \(\log j\)，多项式 \(t^mZ\) 恰好映到 \(-\log2\)，因为 \(P(1)=1\)。

## 在纤维上取整

用[正端点分子](gamma_sondow_positivecorner_zh.md)的 \(F_k=P_k(v)-x+\mathcal D U_k\)。先设 \(q\ne0\)。若 \(q<0\)，令 \(Y=-qZF_k\)。若 \(q>0\)，令 \(Y=qZ(2v^k-F_k)\)。在开正方形内
\[
 0<Y\le 2|q|B v^k.
\]
两种情形都有 \(Y=qZx+T(v)+\mathcal D U\)，其中 \(T\) 被 \(v^h\) 整除，\(U=-qZU_k\) 的各齐次部分在 \(u=0,v\) 两端消失，总次数至少 \(h+1\)。按[双阶舍入](gamma_sondow_optimalorder_zh.md)把 \(T,U\) 取整得 \(T_*,U_*\)。令 \(E=4N^3\)，置
\[
 G=t^{m-1}(qZx+T_*+\mathcal D U_*+E v^h).
\]
总次数按 \(u,v\) 计至多 \(m-1+(m+2h-2)+k\le N\)，因此换回 \(x,y\) 后双次数符合要求。纤维导数不产生对数，纯对角修正在一处消失，故质量为零，对数多项式为 \(-q t^m Z\)。于是
\[
 0<I(G)\le 2|q| B\operatorname{Beta}(m,k)+2E\operatorname{Beta}(m,h).
\]
当 \(q=0\) 时直接用 \(t^{m-1}v^h\)。由 Stirling 公式，\(\log B=(0.33510\ldots+o(1))m\)，两个 Beta 积分的负对数分别为 \((\log4+o(1))m\) 和 \((0.33510\ldots+o(1))m\)。故例如 \(\alpha=0.1,\ c=0.05\) 成立。

[验证程序](verify_gamma_sondow_logtwo.py)对 \(N=200,400,800,1600\) 以及 \(q=\pm2^{N/8}\) 检查了对数多项式、对角舍入、积分区间和分母整除。\(N=1600\) 时，两种符号下积分均约为 \(2.05375\cdot10^{-37}\)，有理项最简分母均有 1468 个二进制位。

## 与欧拉常数的组合

将其加入[最优阶正积分](gamma_sondow_optimalorder_zh.md)，能无条件得到指定 \(q\) 的 \(B_h\gamma+q\log2-A'\) 型严格正积分，误差仍为 \(e^{-\Omega(N\log\log N/\log N)}\)。这里 \(B_h\) 的下标按双阶构造另取。若 \(q\) 为 2 的幂且 \(\log q\asymp N\)，误差的负对数只有 \(o(\log q)\)，不能提供固定幂次节省。可改用 \(\log q\asymp N\log\log N/\log N\)，此时仍需控制 \(A'\) 的分母。
