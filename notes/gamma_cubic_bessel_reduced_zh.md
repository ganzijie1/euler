# 只保留一个调和数组合的张量系统

对 [\(C(x)\) 的分母估计](gamma_cubic_bessel_tensor_zh.md)，可将下界加强至
\[
 \log\operatorname{den} C(x)\ge(2/3-o(1))x\log x .
\]
这里 \(x=2^\ell\)，\(C(x)=(\ell+1)R(x)-\ell R(2x)\)。与[二进相位界](gamma_cubic_bessel_phase_zh.md)合并，给出
\[
 \log\big(\operatorname{den} C(x)\,|C(x)-\gamma|\big)\ge(2/3-o(1))x\log x.
\]

## 一组导数的修正

取 \(K_i=s_i^3\)，\(A_i=A(K_i z),\ B_i=B(K_i z)\)，其中 \(A,B\) 为无截断的普通幂级数，\(\theta=z\,d/dz\)。写
\[
 U_{i,j}=\theta^j A_i,\qquad
 V_{i,j}=3\theta^j B_i-j\theta^{j-1} A_i\quad(0\le j\le2),
\]
第二项在 \(j=0\) 定为零。置
\[
 T_i=\begin{pmatrix}0&1&0\\0&0&1\\K_i z&0&0\end{pmatrix}.
\]
由 \(\theta^3B_i=K_i zB_i+\theta^2 A_i\) 逐行得
\[
 \theta U_i=T_i U_i,\qquad \theta V_i=T_i V_i+U_i .
\]

取整数 \(c_i\)，至少一项非零。令 \(U=\bigotimes U_i\)，\(V\) 为将这个张量第 \(i\) 因子换成 \(V_i\) 后乘 \(c_i\) 求和。记各位置作用 \(T_i\) 的算子之和为 \(T\)。有
\[
 \theta U=T U,\qquad \theta V=T V+(\sum c_i)U.
\]
常数矩阵幂零。由[代数独立性](gamma_ein_hp_tensor_sl3_zh.md)，这 \(2\cdot3^d\) 个坐标线性无关。事实上每个 \(V\) 坐标中选择同一个非零 \(c_i\) 所乘的 \(B_i\) 导数项，就得到只在这里出现的单项式。

## 两个尺度

取 \(s_1=1,s_2=2,\ c_1=\ell+1,c_2=-\ell\)，微分矩阵与 \(\ell\) 无关。初始系数绝对值估计只增加 \(O(\log(\ell+1))\) 的对数高度，故辅助行证明仍然成立。两个因子分别截至 \(4x,8x\) 后，全零下标的 \(V\) 坐标与 \(U\) 坐标之比为 \(3C(x)\)。若 \(C(x)=a/b\)，则系数 \(-3a,b\) 给出非零整数关系。取 \(k=18,\ N=4x\) 即证。

[有限域复核](verify_gamma_cubic_bessel_reduced.py)在模 \(1000000007\) 下对 \(1\le m\le9,\ \ell=m+2\) 核对微分方程。对次数至多 \(m\) 的行，消去前 \(18m\) 项的矩阵秩为 \(18m\)，再加上在 \(x^3\) 处的取值矩阵后秩恰增加 18。这个计算不能代替一般的函数独立性证明。

## 增长尺度数

同样对[多个尺度的估计](gamma_cubic_bessel_growing_zh.md)，若 \(\sum c_i=1\)，\(\log\max|c_i|=O(\log x)\)，可将 \(k\) 换为 \(2\cdot3^d\)。允许 \(\sum c_i\) 为其他绝对值至多 \(x^{O(1)}\) 的整数时，每次递推的对数代价仍为 \(O(\log x)\)，故行号总和估计保持有效。相应的分母下界为
\[
 \log\operatorname{den}\left(\sum_i c_i R(s_i x)\right)
 \ge(12-o(1))x\log x/k
\]
只要 \(k^3(d+\log S)=o(\log x)\)。这里 \(S\) 是最大伸缩，最小伸缩为一且所有伸缩互异。
