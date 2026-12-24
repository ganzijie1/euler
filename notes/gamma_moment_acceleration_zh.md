# 按对数阶数修正二次型中心可得幂次精度

沿用[中心偏移](gamma_moment_bias_zh.md)，令 \(h=g/w\)，
\[
 U_m(t)=e^{-mt}\sum_{j=0}^{m-1}[z^j](e^{mz}h(z))\,t^j,\qquad
 A_{n,m}=a_n+\int_0^\infty P_n(t) U_m(t)w(t)\,dt.
\]
这些都是有理系数计算，积分只涉及 \(j!/(m+2)^{j+1}\)。存在绝对常数 \(\eta,\delta>0\)，令 \(m=\lfloor\eta\log n\rfloor\)，则
\[
 |A_{n,m}-\gamma|=O(n^{-\delta}).
\]
分母尚未获得相称的上界。

[有限阶计算](verify_gamma_moment_acceleration.py)显示，\(n=32,m=8\) 时，绝对误差约为 \(0.00652\)，最简分母有 2217 个二进制位。这个样本未指定渐近证明中的 \(\eta\)，仅用于观察精度和分母。

## 证明

取前文的分解 \(h=V+B\)，其中 \(V\) 为双曲余弦积分。置 \(B_m=B-U_m\)，则 \(B_m(0)=-V(0)\)，且前 \(m-1\) 阶内的奇数阶导数在零点均为零。我们有
\[
 \|B_m\|_{L^2(dt)}\le C^m,\qquad
 \|B_m^{(m)}\|_{L^1(dt)}\le (Cm)^m \quad(m\ge2).
\]
具体地 \(h\) 在 \(|z|\le1/2\) 解析，故截断多项式各系数为 \(O(C^m)\)。在半轴的固定小复邻域内 \(|U_m(z)|\le C_1^m e^{-m\Re z/2}\)，由 Cauchy 估计即得其两界。\(B\) 在原点附近同样解析。在 \(t\ge1\) 用前文两个 Laplace 积分，求导 \(m\) 次后再对 \(t\) 取绝对值积分，上界为常数乘 \(\int_0^\infty y^{m-1} e^{-y}dy\)。高斯项用固定小半径的 Cauchy 估计得到 \(C^m m!\) 界。

余弦变换在高频有 \(|\widehat B_m(\xi)|\le (Cm/\xi)^m\)，由连续分部积分得到。令 \(T=\log n,\ R=T/(2\pi)\)。与前文同样估计 \(\langle K_n,B_m\rangle-B_m(0)\)。低频贡献至多
\(C^m O(T)e^{-c\sqrt n}\)，高频分别用 \(L^1,L^2\) 尾界得
\(O(T)(Cm/R)^m\)。令 \(\eta\) 足够小使 \(Cm/R<1/2\)。双曲余弦项贡献仍为 \(O(\sqrt{T/n})\)。因 \(B_m(0)+V(0)=0\)，合并乘 \(\lambda_n\) 得所述误差。
