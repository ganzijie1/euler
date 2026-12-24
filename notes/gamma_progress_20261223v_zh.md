# 欧拉常数研究进展｜整数权重与两个分母向量

目前还没有证明欧拉常数无理。下面三项是本轮推导，尚未独立审稿，也未核定原创性。

## 可以直接验算的整数输出

设 \(h_j=H_j-1/(2j)\)。给定任意固定 \(\epsilon>0\)，取有限支撑的整数权重，满足
\[
 J\le j\le J^{4+\epsilon},\quad
 \#\{j:w_j\ne0\}\le J^{1+\epsilon},\quad |w_j|\le1200,\quad
 \prod j^{w_j}=1.
\]
把 \(\sum w_j=b\in[1,J],\ \sum w_jh_j=c\in\mathbb Z\) 作为一行。充分大时总能得到一行互素输出。若能在无穷多个起点取得两行线性无关的输出，即推出 \(\gamma\) 无理。逆命题也成立，且可指定行列式绝对值为 1。

推导依次见[显式恒等式与整数修正](gamma_harmonic_sharp_zh.md)、[傅里叶分析缩短窗口](gamma_harmonic_fourier_zh.md)、[两行判据](gamma_harmonic_basis_zh.md)。[完整回代](check_gamma_harmonic_weights.py)已验证若干不限制最大下标的例子，含 \(J=45\) 的两行 \((26,15),(45,26)\)。单独完成修正需要已知近似关系，因此证明第二行存在仍是主要困难。

## 只用分母做检验

计算有理数 \(y_r=2h_J-h_{J^2}+r(h_{2J}-h_J)\)，\(r=1,2\)。分别取分母上限 \(K_r\) 内夹住 \(y_r\) 的 Farey 相邻分数，按左右顺序记其分母向量为 \(B_r\)。定义
\[
 T_J=\max_{J\le K_1,K_2\le 2J}
 \min_{\substack{q\ge1,\ N\in\mathrm{Mat}_2(\mathbb Z)\\
 B_2N=qB_1,\ \det N=2q^2}}\max_{i,j}|N_{ij}|.
\]
[矩阵表达式](gamma_harmonic_transfer_zh.md)与[调节上限的证明](gamma_harmonic_caps_zh.md)给出无条件分界。若 \(\gamma\) 有理，\(T_J/J\to0\)。若 \(\gamma\) 无理，无穷多个二次幂 \(J\) 有 \(T_J/J\ge1/20\)。外部周期定理不参与这两个方向。

[穷举程序](check_gamma_harmonic_caps.py)得到 \(T_{1024}=997\)。此前的[大整数证书](gamma_fourteen_half_million_bound_zh.md)还推出 \(J_0=2^{48168057}\) 至 \(20J_0\) 的整个区间上 \(T_J\ge J/20\)。目前缺少能证明这种下界在任意远处再次出现的机制。

## OpenAI 思路具体用在哪里

[三个平移的结论](gamma_harmonic_shifts_zh.md)使用整数子空间定理对 \(\log2\) 的推论，将无穷多个尺度上的结果扩展到所有充分大的尺度，系数界允许多一个任意小的幂次。它仍允许零平移是例外。[维数估计](gamma_mixed_dimension_zh.md)借助同一外部定理处理了多节点 Binet 余项的实数抵消。[二进分支](gamma_mixed_padic_branch_zh.md)另给出固定多项式权重下的跨尺度分母约束。两者都没有从 \(\gamma\) 有理导出矛盾。

原始周期轨道路线的范围限制仍见[欧拉动机与普通周期](gamma_openai_period_scope_zh.md)。目前的整数判据没有建立指数动机的轨道定理。
