# 整系数差分误差的首项

令
\[
 C_d=\max\{|P(1)|:P\in\mathbb R[t],\deg P\le d,\ P(0)=0,\ \|\Delta P\|_E\le1\}.
\]
由[整数矩条件](gamma_cm_dickmanrecipdual_zh.md)和反向求和，\(C_d\asymp d^3\)。则对整数 \(1\le b\le2^d\) 一致有
\[
 \left|C_d D_d(b)-\|b\gamma\|_{\mathbb R/\mathbb Z}\right|\ll d^{-3}.
\]

## 证明

取 \(F(1/n)=H_n-\log n-\gamma,\ F(0)=0\)。对 \(bF\) 在 0 和前 d 个非零节点作次数 d 插值，记为 Q。由[导数余项估计](gamma_cm_dickmanrecipgrowing_zh.md)，误差 \(\epsilon\le C b4^{-d}\)，因为其余节点的插值乘积至多 \(1/((d+1)d!)\)。特别有 \(Q(1)=b(1-\gamma)\)。

对任意允许的整系数 P，直接用定义得
\(\|b\gamma\|\le |Q(1)-P(1)|\le C_d(\|\Delta(bF-P)\|_E+2\epsilon)\)。
反过来，取达到 \(C_d\) 的实多项式 R，令 \(R(1)=C_d\)。在 Q 上加一个 R 的实倍数，把 1 处改到最近整数，所付差分范数精确为 \(\|b\gamma\|/C_d\)。再按[局部修正](gamma_cm_dickmanrecipdiff_zh.md)对第 1 至 5 阶依次舍入，第 6 阶起用 \(t^j(1-t)^{d-j}\)。末项自动为整数。舍入损失仅为 \(O(d^{-6})\)，与被舍入系数的大小无关。合并两边即得结论。

特别地 \(C_dD_d(1)\to1-\gamma\)。若某个固定 b 使 \(C_dD_d(b)\to0\)，则 \(\gamma\) 为分母整除 b 的有理数。此式把整数逼近难点分离为一个只用实多项式的归一化常数和一个到整数的距离。
