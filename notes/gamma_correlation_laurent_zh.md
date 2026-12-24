# 斐波那契下标的调和数与周期域上的洛朗多项式

以 [OpenAI 整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 为前提。设 \(K\) 为实曲线周期域，\(\phi=(1+\sqrt5)/2,\ z=\phi^n\)。若 \(\gamma\in K\)，则对每个固定非负整数 \(k\) 和任意固定 \(A,\epsilon>0\)，充分大时
\[
 \min_{1\le d\le F_n^A}d\|d F_n^k H_{F_n}\|>F_n^{-\epsilon}.
\]
无须关于 \(\gamma\) 的假设，将 \(H_{F_n}\) 换成 \(H_{F_{2n}}-H_{F_n}\) 时也有同一结论。

## 逼近引理

固定 \(n\) 的奇偶性。在这条子列上，设实数 \(X_n\) 在每个固定精度 \(J>0\) 下有展开
\[
 X_n=P_J(n,z)+O(z^{-J}),\quad P_J\in K[n,z,z^{-1}].
\]
若对某 \(A,\epsilon>0\) 有无穷多层满足 \(d\|dX_n\|\le z^{-\epsilon},\ 1\le d\le z^A\)，则在无穷子列上，最近整数 \(a\) 除以 \(d\) 必为一个固定的 \(\mathbb Q(\sqrt5)(n,z)\) 中的有理函数。

取 \(J>2A+\epsilon+1\)，取整数 \(b\ge1\) 使 \(P_J\) 的 \(n\) 次数和 \(z\) 指数的绝对值都至多 \(b\)。令
\[
 E_M=(n^i z^j)_{0\le i\le M,\ -M\le j\le M},\quad D_M=(M+1)(2M+1).
\]
整数向量 \(I_M\) 由每个 \(n^i\) 乘 \(1,F_{jn},L_{jn}\ (1\le j\le M)\) 组成，\(L\) 为卢卡斯数。由 Binet 公式和固定奇偶性，\(E_M\) 与 \(I_M\) 之间有固定可逆的 \(\mathbb Q(\sqrt5)\) 线性变换。对整数向量 \((dI_{M+b},a I_M)\) 取线性型组
\[
 dE_{M+b},\qquad (a-dP_J)E_M .
\]
第二组的乘积项均在第一组覆盖范围内，故变换可逆。每个 \(E_M\) 全部坐标的乘积为 \(n^{O_M(1)}\)，因为正负 \(z\) 次数配对抵消。全部线性型绝对值的乘积因此至多为常数乘
\[
 n^{O_{M,b}(1)} z^{A(D_{M+b}-D_M)-\epsilon D_M}.
\]
取充分大的固定 \(M\)，指数为负。整数向量高度至多为 \(z\) 的固定幂，故子空间定理给出无穷子列上的固定有理关系。变回原坐标得到 \(dU(n,z)+aV(n,z)=0\)，其中 \(U,V\) 是 \(\mathbb Q(\sqrt5)\) 系数的洛朗多项式，不全为零。任一非零此类多项式沿 \(z=\phi^n\) 最终不为零，只需取最大 \(z\) 次数的首项。因此 \(V\ne0\)，引理得证。

## 首项比较

由 \(F_n=(z-(-1)^nz^{-1})/\sqrt5\)，用调和数 Euler–Maclaurin 展开和 \(\log(1-(-1)^nz^{-2})\) 的泰勒展开得到所需任意阶精度。对 \(X_n=F_n^kH_{F_n}\)，当 \(\gamma\in K\) 时所有系数在 \(K\)，且
\[
 X_n/(nz^k)\longrightarrow5^{-k/2}\log\phi.
\]
对 \(X_n=F_n^k(H_{F_{2n}}-H_{F_n})\)，常数 \(\gamma\) 直接抵消，极限相同。若引理适用，有理函数 \(-U/V\) 除以 \(nz^k\) 后存在相同的非零有限极限，按首项该极限必在 \(\mathbb Q(\sqrt5)\)。但 \(\log\phi\) 超越，矛盾。\(F_n\) 与 \(z\) 仅差常数倍，可将 \(\epsilon\) 适当缩小来吸收常数。

因此若第一组调和数能无穷多次实现固定幂次节省，可进一步排除 \(\gamma\in K\)。现有证明没有给出这类节省。
