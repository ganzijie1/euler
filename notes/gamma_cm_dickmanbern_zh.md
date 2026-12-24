# 正 Bernstein 系数证书的临界误差

沿用[整系数舍入](gamma_cm_dickmanround_zh.md)的 A、B 和 \(\mathcal L\)。要求 U 为次数至多 n 的整系数多项式，\(A(U)=a,\ B(U)=b\) 均为整数，且 \(\mathcal LU\) 在 \(n+1\) 次 Bernstein 基下的系数全部严格为正。记 \(\delta=a-b\gamma\)。

* 必有 \(\delta\ge(\log n-O(1))/n\)。
* 对任意固定 D，当 \(|b|\le n^D\)，且 \((\log n+C)/n\le\delta\le1\) 时，对充分大 n 存在这样的证书。C 可取充分大的绝对常数。

第一条来自 \((\mathcal LU)(1)\) 为正整数，故 \(\mathcal LU\ge t^{n+1}\)。由正积分的矩递推
\[
 (n+1)\int t^{n+1}w=H_n-\gamma+\int t^n w .
\]

## 舍入对 Bernstein 系数的误差

写 \(U=\sum c_j t^j(1-t)^{n-j}\)，令 \(u_j=c_j/\binom nj\)，越界时按 0 处理。则 \(\mathcal LU\) 的第 i 个归一化系数是
\[
 v_i=\frac{i(i-1)}{n+1}(u_{i-1}-u_{i-2})-\frac{n+1-i}{n+1}u_i .
\]
用上文 \(E_j\) 舍入后 \(c_i\) 的误差至多 \((n+1)/2\)，首末两端还有改进。\(c_0,c_{n-1},c_n\) 无误差，\(c_1,c_{n-2}\) 误差至多 1。故归一化后 \(u_1,u_2\) 误差为 \(O(1/n)\)，其余全为 \(O(1/n^2)\)。代入公式，所有 \(v_i\) 的误差均为 \(O(1/n)\)。

## 实系数构造

取 \(U_*=e^{1-1/t}/t\)。对任意固定 L，存在次数至多 \(d=\lfloor n^{1/5}\rfloor\) 的多项式 W，使
\[
 W(0)=0,\quad W(1)=1,\quad W'(1)=0,\quad A(W)=\gamma,
 \qquad \|W-U_*\|_{C^1}=O_L(n^{-L}).
\]
确实，\(U_*((1+\cos\theta)/2)\) 光滑且偶，反复分部积分知其余弦系数快于任意负幂衰减。截断后用 Chebyshev 导数界控制一阶误差，再用四个固定多项式修正四个线性条件。

\(\mathcal LW\) 的 \(n+1\) 次归一化 Bernstein 系数也为 \(O_L(n^{-L})\)。因为 Bernstein 算子 \(\mathcal B_{n+1}\) 保持次数至多 \(d+1\) 的子空间，在该空间上
\[
 \|\mathcal B_{n+1}P-P\|_\infty\le\|P''\|_\infty/(8(n+1))
 \ll (d+1)^4\|P\|_\infty/n .
\]
这是二阶 Taylor 公式、二项分布方差和 Markov 不等式的结果。故逆算子一致有界，原多项式的归一化系数就是逆像在网格上的取值。

在上文严格正函数中将 \(U_*\) 换成 W，取 \(L>D+3\)。此时 \(\mathcal L(t-1)\) 的归一化系数至少 \(1/3\)，\(\mathcal L(-(1-t)^n)\) 的系数非负，\(\mathcal L(t^n/n)\) 的最小系数为 \(-1/(n(n+1))\)。故只要 \(\alpha\) 至少是充分大的常数乘 \(1/n\)，舍入后所有系数仍严格为正。由 \(s_n=(1+H_n-\gamma)/n\) 得第二条。

[整数检查程序](verify_gamma_cm_dickmanround.py) 用浮点数选择目标，最终对得到的整数系数只用有理运算验证。七组测试给出 \(4/7<\gamma<11/19\) 等界。程序使用简单采样选取 W，定量证明中则用光滑逼近。
