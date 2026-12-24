# 在 r 与 N 同阶时恢复阶梯核

令符号 \(c_b\)、\(P,L,D,Y_N\) 如[对数矩](gamma_cm_dickmanbesseldiscrete_zh.md)，对连续紧支撑函数 \(\phi\)（支撑在正半轴内部）定义
\[
 \nu_N(Y)(\phi)=\frac1{\log N}\sum_r\log r\,\delta_r Y_N\,\phi(r/N).
\]
由[修正后的导数](gamma_cm_dickmandiscretejet_zh.md)及素数定理，
\[
 \lim_N\nu_N(Y)(\phi)=\frac1{PL}\int_0^\infty D(t)\phi(t)\,\frac{dt}t .
\]
事实上在 \(r/N\) 落于固定正紧区间时，只有一次幂贡献。固定素数方向不存在，端点项即使在 \(r\mid N\) 时也只贡献 \(O((\log N)/N)\) 的量级。带 \(\Delta F\) 的项贡献 \(O(1/\log N)\)。在剩余项中 \(\log r/\log N\to1\) 一致，且 D 在紧区间中只有有限多个跳跃，故得上述极限。

该极限测度的对数矩为 \(\gamma+(P+L)/2\)。这里先取测度极限，再算对数矩。不能把无界的 \(\log t\) 直接当作测试函数。

## 匹配更细分布的零序列

取
\[
 U_N=\sum_b c_b\sum_{j\le bN}\frac{\log j}{j}.
\]
由和与积分比较，
\(U_N=PL+O((1+\log N)/N)\)，且
\[
 \delta_r U_N=\sum_{h\ge1}r^{-h}D(r^h/N).
\]
取有理数 \(a_N\) 使 \(|a_N-(\log N)/(PL)|\le1/N\)，例如向最近的 \(1/N\) 格点舍入。仍以 \(A_N=\log(N!)/N\) 记，令
\[
 W_N=a_N U_N-A_N-1 .
\]
则 \(W_N=O((1+\log N)^2/N)\)。其素数梯度在每个 \(\ell^s,\ s>1\) 内趋于 \(-w\)。确实，\(D(t)=O(\min(t,1))\)，从而对 \(r\le plN\)，\(\delta_r U_N=O((1+\log N)/N)\)，更大素数时为零。这给出 \(a_N\nabla U_N\to0\) 的范数估计。

在 \(r\asymp N\) 上，\(\delta_r U_N=D(r/N)/r\)，而 \(\delta_r A_N=O(1/N)\)。故同一素数定理论证给出
\(\nu_N(W)(\phi)-\nu_N(Y)(\phi)\to0\)。
这一零序列只使用有理系数和素数对数的一次式。它也有[粗尺度](gamma_cm_dickmanprimeprofile_zh.md)下相同的极限，因为 \(a_N\nabla U_N\) 对粗尺度的贡献集中在 1，总质量趋于 1。集中性可由 \(r^h\le plN\) 按一次幂与高次幂分开验证，一次幂用 \(D(r/N)=O(r/N)\)，高次幂用 \(\sum_r\sum_{h\ge2}\log r/r^h<\infty\) 及支配收敛。
