# 对数权的正交多项式微分系统与局部极限

取 \(w(x)=e^{-x}\psi(x),\ \psi(x)=\log x/(x-1)\)，在 1 连续补值。记 \(p_n\) 为首项系数正的标准正交多项式，写
\[
 xp_j=b_{j+1}p_{j+1}+a_jp_j+b_jp_{j-1},\qquad b_0=0.
\]
令 \(\alpha=x\psi'/\psi\)，有 \(-1\le\alpha\le0\)，可由 \(\psi=\int_0^1(1+s(x-1))^{-1}ds\) 得到。记
\[
 I_{ij}(x)=\int\frac{\alpha(t)-\alpha(x)}{x-t}p_i(t)p_j(t)w(t)dt,\qquad
 A_j=1+I_{jj}.
\]

## 微分方程

写 \(D=x\partial_x,\ Y_n=(p_n,p_{n-1})^\top\)。则 \(DY_n=M_nY_n\)，其中
\[
 M_n=\begin{pmatrix}
 n-b_n I_{n,n-1} & b_n A_n\\
 -b_n A_{n-1}&x-\alpha-n+b_n I_{n,n-1}
 \end{pmatrix}.
\]
事实上分部积分给 \(a_n=2n+1+\langle\alpha p_n,p_n\rangle\) 和
\[
 Dp_n=np_n+b_np_{n-1}-\sum_{j<n}\langle\alpha p_n,p_j\rangle p_j .
\]
求和中减去常数 \(\alpha(x)\)，按 Christoffel–Darboux 公式即得第一行。对 \(p_{n-1}\) 同样展开，先把和扩到 \(j<n\)，再用三项递推，得到第二行。比较 \(p_n\) 的次高项还得到
\[
 b_n(b_n-\langle \alpha p_n,p_{n-1}\rangle)=\sum_{j<n}a_j ,
\]
故 \(b_n=n+O(1)\)。

## 行列式

有 \(\det M_n=x\sum_{j<n} A_j\)。令
\[
 U=\begin{pmatrix}(x-a_n)/b_{n+1}&-b_n/b_{n+1}\\1&0\end{pmatrix}.
\]
则 \(M_{n+1}=UM_nU^{-1}+(DU)U^{-1}\)。验证时后一行第二项用
\[
 b_{n+1}I_{n+1,n}+b_n I_{n,n-1}
 =(x-a_n)I_{nn}-\langle\alpha p_n,p_n\rangle+\alpha(x).
\]
该式直接将三项递推代入积分。后一行第一项为 \(-b_{n+1}A_n\)，迹相同，余下一项由矩阵作用于 \(Y_{n+1}\) 相同确定。附加矩阵只有右上角为 \(x/b_{n+1}\)，故行列式增加 \(x A_n\)。初始 \(n=1\) 时，由 \(Dp_0=0\) 得第二行第二列为 \((x-a_0)A_0\)，第一行作用于 \(Y_1\) 得 \(\det M_1=xA_0\)。

## 局部估计

将 \(p_j^2w\,dx\) 在变量 \(x/j\) 下推前，其弱极限是 \(2+2\cos\theta\) 的分布，\(\theta\) 在 \([0,\pi]\) 均匀。逐个固定阶矩用三项递推，有限步所见的系数除以 \(j\) 后对角趋于 2、非对角趋于 1，极限为对应 Laurent 多项式幂的常数项。紧支撑极限矩确定分布，且高阶矩有界保证一致可积。因此 \(\int p_j^2w/(1+x)=o(1)\)。在 1 附近差商核及其前两阶 \(x\) 导数均为 \(O(1/(1+t))\)，故 \(I_{nn}, I_{n,n-1}=o(1)\) 在 \(C^2\) 中成立。

还可得
\[
 \int\frac{(p_n+p_{n-1})^2}{1+x}w(x)\,dx=O(1/n).
\]
事实上对任意有限组合 \(f=\sum c_jp_j\)，
\(\sum_{j\ge1}j(c_j+c_{j-1})^2\le C\int(1+x)f^2 w\)，因为左端与乘 \(x\) 的二次型只差系数有界的三对角矩阵。对其中第 \(n\) 项用对偶性即得，所需多项式稠密性由指数矩保证。故 \(I_{nn}+I_{n,n-1}=o(n^{-1/2})\) 在 \(C^2\) 中成立。

## 常数变基

从 \(M_n\) 中减去半迹，写结果为 \(\bigl(\begin{smallmatrix}a&b\\c&-a\end{smallmatrix}\bigr)\)。这只会将解向量乘非零标量函数。令 \(r=a(1)/b(1)\)，换向量为 \((p_n,\sqrt n(p_{n-1}+r p_n))^\top\)，同样忽略公共标量。新系统对 \(\partial_x\) 的矩阵除以 \(\sqrt n\) 后为
\[
 E_n(x)=\frac1x\begin{pmatrix}
 (a-r b)/\sqrt n& b/n\\
 c+2ra-r^2 b &-(a-rb)/\sqrt n
 \end{pmatrix}.
\]
其中 \(b/n\to1,\ a-b=o(\sqrt n)\)，在 \(C^2\) 中成立，故对角元趋于零。由行列式恒等式，\(\det E_n\to1/x\) 在 \(C^2\) 中成立，遂得
\[
 E_n(x)\longrightarrow
 \begin{pmatrix}0&1/x\\-1&0\end{pmatrix}\quad(C^2).
\]
