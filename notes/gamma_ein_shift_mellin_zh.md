# 矩阵幂在复端给出的倒 Gamma 函数逼近

沿用[移位正积分](gamma_ein_shift_log_zh.md)，以二项式基记
\[
 B_n(z)=\prod_{j=1}^n(1-z/j)\,(P_n^z)_{00},\qquad B_n'(0)=-A_n.
\]
对任意固定复紧集有一致展开
\[
 B_n(z)=\frac1{\Gamma(1-z)}-
 (2/27)^n\frac{\sin(\pi z)(3/2)^z}{\Gamma(1-z)}
 \left(\sqrt{5/3}+o(1)\right).
\]
因此对于固定有理数 z，各阶段都是代数数。误差公式在整数点理解为带有精确零因子的表达式。

## Mellin 积分

对于 \(-1<\Re z<0\)，
\[
 (P_n^z)_{00}=-\frac{\sin\pi z}{\pi}
 \int_0^\infty t^z((tI+P_n)^{-1})_{00}\,dt.
\]
这是对每个特征值的 Beta 积分做解析延拓。对前文 \(f_t(n)\) 的相同变换得到
\[
 -\frac{\sin\pi z}{\pi}\Gamma(1+z)
 \int_0^1 y^n(1-y)^{-z-1}dy
 =\frac{\Gamma(n+1)}{\Gamma(n+1-z)} .
\]
所以两者之差恰是原正积分插入 \(t^z\) 后乘 \(-\sin(\pi z)/\pi\)。该误差积分在 \(-n<\Re z<n+1\) 绝对收敛，因而结论延拓至此条带。代入 \(t=n\tau\)，原鞍点处新增振幅 \((3n/2)^z\)。固定紧集上可用正负固定整数幂作控制函数，保留足够多次的相位指数作端点估计。由 \(\prod_{j=1}^n(1-z/j)=n^{-z}(1+O(1/n))/\Gamma(1-z)\) 得公式。
