# 用固定的两组齐次多项式统一处理有理投影

取 \(X=e,\ Y=e\operatorname{Ein}(1)\)。对任意 \(\epsilon>0\)，存在 \(C_\epsilon>0\)，使得所有整数 \(u,v\) 不同时为零、\(H=\max(|u|,|v|)\)，以及 \(p\in\mathbb Z,\ q\in\mathbb Z_{>0}\) 都满足
\[
 \left|uY+vX-\frac pq\right|
 \ge C_\epsilon^{-1} H^{-C_\epsilon} q^{-2-\epsilon}.
\]
这里需证明的是关于方向高度的多项式依赖。仅对每个固定方向分别指定无理性指数不能直接给出这个结论。

## 引用的满秩结果

使用 [Fischler 与 Rivoal 的引理 2、式 (4.5) 和命题 3](https://arxiv.org/pdf/2312.12043#page=15)。原文引理 4 单列了第一坐标，下文从递推推出任意投影所需的估计。取固定的有理系数 \(E\) 函数
\[
 f_1(z)=e^z\operatorname{Ein}(z),\qquad f_2(z)=e^z .
\]
它们连同 1 在 \(\mathbb C(z)\) 上线性独立。否则有 \(f_1=A+B f_2\) 且 \(A,B\) 有理，代入 \(f_1'=f_1+(f_2-1)/z\) 得 \(B'=1/z\)，与留数矛盾。\(f_2'=f_2\)。系统只有原点可能为有限奇点，且为正则奇点。也可直接从 \(f_1\) 的前一阶导数恢复 \(f_2\)。以下所有参数和多项式都对这组固定函数选取。

固定充分大的正整数 \(r\) 作为论文的齐次次数参数，取 \(\eta>0\) 足够小使论文 (4.2) 及命题 3 的限制成立。令 \(M\) 充分大，\(K=\lfloor(2r+1-\eta)M/(r+1)\rfloor\)。将原文的多项式按 \(|\kappa|=r,r-1\) 分别打包为
\[
 A_k(z;\xi)=\sum_{|\kappa|=r}P_\kappa^{[k]}(z)\xi^\kappa,\quad
 B_k(z;\xi)=\sum_{|\kappa|=r-1}P_\kappa^{[k]}(z)\xi^\kappa .
\]
初始 \(k=1\) 的各 \(P\) 次数小于 \(M\)，第 \(j\) 项系数乘 \(j!\) 是 \(\exp(O_{r,\eta}(M))\) 以内的整数。余项 \(R_1=A_1+(\xi_1f_1+\xi_2 f_2)B_1\) 的每个 \(\xi\) 系数在原点消失至少 \(K\) 阶。命题 3 保证所有 \(1\le k\le\lfloor\eta M\rfloor+C_4\) 的 \((A_k(1;\cdot),B_k(1;\cdot))\) 张成两层齐次多项式的直和。

## 递推与任意方向的余项

令 \(\mathcal L=z\partial_z-z(\xi_1\partial_{\xi_1}+\xi_2\partial_{\xi_2})-\xi_1\partial_{\xi_2}\)。由式 (4.5) 逐项求和，
\[
 A_{k+1}=\mathcal L A_k-\xi_1 B_k,\qquad B_{k+1}=\mathcal L B_k.
\]
因为 \(\mathcal L(\xi_1 f_1+\xi_2 f_2)=-\xi_1\)，故 \(R_{k+1}=\mathcal L R_k\)。特别地，消失阶不降低。

在 \(z^j/j!\) 基底下递推一次，每个系数由本级和前一级的有界项数组成，绝对值放大至多 \(O_r(j+1)\) 倍。故 \(A_k,B_k\) 在该基底仍为整系数，次数至多 \(M+k-2\)。余项的初始系数至多 \(\exp(O_{r,\eta}(M))4^j\)，这是由二项式卷积和 \(H_j\) 的增长得到的。递推后第 \(j\) 项至多
\(\exp(O_{r,\eta}(M))4^j(C_r(j+1))^{k-1}\)。在 1 取值时从 \(j=K\) 开始除以 \(j!\) 求和，后续上界之比至多 \(4e^{k/(j+1)}/(j+1)\)，故由首项控制。

置 \(L=\lceil M+\eta M+C_4\rceil\)，在 \(\xi=(u,v)\) 代入。记 \(p_k=-L! A_k(1;\xi),\ q_k=L! B_k(1;\xi)\)，均为整数。由前述估计和 Stirling 公式，对固定 \(r,\eta\)，所有充分大的 \(M\) 同时满足
\[
 |q_k|\le H^r M^{(1+3\eta)M},\qquad
 |q_k(uY+vX)-p_k|\le H^r M^{-(1-1/(r+1)-4\eta)M}.
\]
投影在每层都是非零泛函。因为两层直和满秩，投影后的整数对张成二维。可以取某个 \(k\) 使 \(q p_k-p q_k\ne0\)。

令 \(\alpha=1+3\eta,\ \beta=1-1/(r+1)-4\eta>0\)。取足够大的最小 \(M\) 使 \(M^{\beta M}\ge2qH^r\)，则
\[
 |q_k|\,|q(uY+vX)-p|\ge1/2 .
\]
对任意固定小 \(\tau>0\)，由最小性有 \(M^{\alpha M}\ll_{r,\eta,\tau}(qH^r)^{\alpha/\beta+\tau}\)。先增大 \(r\)，再减小 \(\eta,\tau\)，使 \(\alpha/\beta+\tau<1+\epsilon\)，得到开头的不等式。

## 回到变化中的候选

对 \(c=a/b\)，取 \((u,v)=(b,-a)\) 及投影的有理近似 \(b f_N/d_N\)，其中 \(f_N,d_N\) 见[区间证明](gamma_ein_hp_window_zh.md)。若 \(\log b=o(N\log N)\)，投影高度代价为 \((N!)^{o(1)}\)，故
\[
 |Y-cX-f_N/d_N|\ge (N!)^{-3-o(1)} .
\]
由此[变化候选的两项区间结论](gamma_ein_hp_window_zh.md)中的 \(\lambda>9\) 都可改为 \(\lambda>6\)。不加距离条件时所得指数常数可以任意接近 \(4\sqrt6\)，仍未达到排除有理性所需的严格小于 4 的常数。

## 按实际下标取对数

避免把 \(\sqrt n\) 统一放大到末端的 \(\sqrt{\lambda N}\)。取固定 \(\lambda>6\)，令
\[
 T_N(c)=\min_{N\le n\le\lambda N}\frac{-\log K_n(c)}{\sqrt n}.
\]
对 \(0\le c\le1,\ \log b=o(N\log N)\)，上面的证明在某个实际下标 \(n\) 给出
\(K_n(c)\ge n^{-O(1)}e^{-4\sqrt n}\)，故
\[
 T_N(c)\le 4+O(\log N/\sqrt N).
\]
若 \(c=\gamma\) 且它是有理数，正方形上界同时给 \(T_N(c)\ge4-O(1/\sqrt N)\)。对任意固定有理 \(c\ne\gamma\)，则 \(T_N(c)\to0\)，由有距离条件时的区间下界和统一有界的 \(K_n(c)\) 得出。

因此仅仅精确达到 4 并不足以证明无理性。若要由此排除某个固定候选，须证明 \(T_N(c)\) 沿无穷子列有严格小于 4 的上界，或对次项作足够精确的控制。[有理系数验证](verify_gamma_ein_hp_projection.py)检查了齐次次数 2 至 5 的递推、消失阶及每组四个投影方向的秩。
