# 半周期差分和稀疏 Fourier 矩阵

沿用[半周期差](gamma_half_period_zh.md)的记号。这里证明在 \(\mathcal O_E\) 行张成意义下，[局部对数](gamma_galois_characters_zh.md)的行向量
\[
 (\log_2\chi_u(\mathrm{rec}_v(\exp_2(4x))))_u
\]
生成的模包含 \(2^{4+\mu}\mathcal O_E^{\,r}\)，其中 \(r\) 是列数。此估计与伸缩中的 \(j\) 无关。

## 保留单位根而非提取基系数

在局部公式中取 \(x=\zeta^t y\)，\(t\) 遍历奇数，\(y\) 遍历非分歧部分的整数基。用迹对偶只保留奇分母上的恒等嵌入，故得到行
\[
 4\sum_{v\bmod Q,\ v\ {\rm odd}}\zeta^{t v^\epsilon}D_{v,u},
 \qquad \epsilon=1\ \text{或}\ -1 .
\]
这里单位根的选取与基本嵌入一致，\(D_{v,u}\) 暗含奇分量为 1。任选一个 2 上素位和相容嵌入即可。配对 \(v,v+Q/2\) 得到半周期差，再配对相反下标，行变成
\[
 4\sum_{a=0}^{g-1} Z(t5^{a\epsilon})\sum_b c_{b,u}f(5^a b),
 \qquad Z(y)=\zeta^y-\zeta^{-y},\quad g=Q/8 .
\]
这里 \(b\) 遍历各列的奇数下标 \(un,kun\)，\(c_{b,u}\) 是相应的 \(a_x,Ca_x\)，其他列在该下标的系数为零。

两个函数 \(Z,f\) 在乘以 \(-1\) 或 \(5^g\) 时都变号。对每个 \(b\) 以 \(5^a b\) 重标，所得内核为 \(\sum_a f(5^a) Z(tb^{-\epsilon}5^{a\epsilon})\)。在 \(t\) 上用前文的反周期卷积逆，由 \(2\in(F)\) 得到所有行
\[
 8\sum_b c_{b,u}Z(tb^{-\epsilon}).
\]

## 稀疏 Vandermonde 反演

令 \(S\) 包含全部 \(\pm b^{-\epsilon}\bmod Q\)，\(M=|S|\le4C^{1/3}D\)。对任意不同 \(a,a'\in S\)，
\[
 2^{v_2(a-a')}\le 2C^{4/3}D.
\]
因为同取逆不改变差的赋值，而乘 \(C\) 后下标同余于 \(\pm Cun,\pm un\bmod T\)，这些小整数互异。取 \(t=2i+1,\ 0\le i<M\)。矩阵 \((\zeta^{ta})_{i,a}\) 为单位对角缩放后的 Vandermonde 矩阵，节点为 \(\zeta^{2a}\)。每个插值基函数的分母赋值至多
\[
 \sum_{a'\ne a}\frac{4\cdot2^{v_2(a-a')}}Q
 \le 8M C^{4/3}D/Q<1.
\]
这里用 \(T\ge C^5,\ C>D^3\)。所以将逆矩阵乘 2 即为整数矩阵。逐下标提取后得到 \(16c_{b,u}\) 乘单坐标行，取第一组中赋值为 \(\mu\) 的项即得结论。

此处只使用对数行。把它们变回群作用行时，先前统一消去有限阶因子的步骤仍需重新估计。
