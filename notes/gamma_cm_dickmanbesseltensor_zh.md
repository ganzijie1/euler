# 两个尺度的十二维系统

沿用[贝塞尔级数](gamma_cm_dickmanharmonicrec_zh.md)，记 \(\theta=z\,d/dz\)。对 \(a=1,4\) 设
\[
 U_a=\binom{I(az)}{\theta I(az)},\qquad
 V_a=\binom{S(az)}{\theta S(az)-I(az)/2},\qquad
 B_a=\begin{pmatrix}0&1\\az&0\end{pmatrix}.
\]
则
\[
 \theta U_a=B_a U_a,\qquad
 \theta V_a=B_a V_a+U_a/2 .
\]
把 \(U_1\otimes U_4,V_1\otimes U_4,U_1\otimes V_4\) 依次叠为列 Y。其方程 \(\theta Y=A(z)Y\) 的矩阵次数至多 1，\(A(0)\) 幂零。以下论证十二个坐标在 \(\mathbb C(z)\) 上线性独立。

## 两个齐次系统的群

在 \(t=\sqrt z\) 上，令 \(\ell=\log t\)，则 \(W_a=V_a-\ell U_a\) 是齐次解，且 \(\det(U_a,W_a)=-1/2\)，由零点处的极限和迹零可知。方程为零阶修正贝塞尔方程，经自变量乘非零常数化为普通零阶贝塞尔方程。由 [Singer 的微分 Galois 理论讲义 §1.4](https://ksda.ccny.cuny.edu/PostedPapers/intro.pdf#page=12) 中贝塞尔方程的分类，标准形的群为 \(\mathrm{SL}_2\)。标准形所需的代数规范变换保持单位连通分支，本系统行列式为常数，故其群也是 \(\mathrm{SL}_2\)。

两个齐次系统的联合群为直积。事实上其李代数投影到两因子均满，若非直和，则由 \(\mathfrak{sl}_2\) 单性必为自同构的图像。此自同构为内自同构，故两标准表示在单位分支上同构。由 Picard–Vessiot 对应，两基本矩阵中间插入一个可逆常矩阵后相除，给出代数函数系数的规范同构。

用 \((y,dy/dt)\) 作坐标，系统矩阵为 \(\left(\begin{smallmatrix}0&1\\4a&-1/t\end{smallmatrix}\right)\)。若有上述代数矩阵 T，在无穷远取 Puiseux 展开的最高幂，导数降低次数，故该幂系数必须交织两个常数首项矩阵。它们的谱分别为 \(\{\pm2\}\) 与 \(\{\pm4\}\)，互不相交，故该系数为零，矛盾。

加入 \(\ell\) 后群再直乘加法群，因为对数的群为加法群，而两个简单李代数的直和无非零交换商。

## 分离三组坐标

令 \(C_a=(U_a,W_a)\)。上述直积群给出右乘独立的行列式一常矩阵及独立平移 \(\ell\) 的全部作用。对任一假定的线性关系应用这些作用。对每个 a，矩阵 \(C_a g_a\) 的四个矩阵元作为 \(g_a\in\mathrm{SL}_2\) 的函数线性独立，这是因为 \(\mathrm{SL}_2\) 线性张成全部二阶矩阵且 \(C_a\) 可逆。因此两个尺度矩阵元的十六种交叉乘积线性独立，系数可以在包含原基本矩阵的函数域中。把 \(V_a=W_a+\ell U_a\) 代回，可先比较含第二列的两组，再比较第一列组。原十二个系数全为零。
