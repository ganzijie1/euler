# 指数积分联络的过收敛 Frobenius 与 Morita 导数

取奇素数 \(p\ge5,\ \pi_p^{p-1}=-p\)，简写 \(\varpi=\pi_p\)。在[指数积分连接矩阵](gamma_stokes_frame_zh.md)中作变量替换 \(x=\varpi t\)，把形式对数解按 \(-\log t\) 归一化。令 \(D=t\,d/dt\)，考虑
\[
 D Y=M(t)Y,\qquad M(t)=\begin{pmatrix}-\varpi t&0\\-1&0\end{pmatrix}.
\]
满足 \(D\Phi=M(t)\Phi-p\Phi M(t^p)\)、对角常数归一为 \(1,1/p\) 的下三角矩阵为
\[
 \Phi_b=\begin{pmatrix}A&0\\B_b&1/p\end{pmatrix},\quad
 A=\exp(\varpi(t^p-t)),\quad
 B_b=e^{\varpi t^p}\left(b+\operatorname{Ein}(\varpi t)-p^{-1}\operatorname{Ein}(\varpi t^p)\right).
\]
直接求导即得。其收敛半径大于 1 当且仅当 \(b=\Gamma'_p(0)\)。此时 \(\Phi_b(0)\) 的特征值 1 直线斜率为 \(p\Gamma'_p(0)/(p-1)\)。

## 递推

记 \(A=\sum a_jt^j,\ B_b=\sum b_jt^j\)。有
\[
 j b_j=p\varpi b_{j-p}-a_j\quad(j>0),\qquad
 b_{pm}=\frac{\varpi^m}{m!}
 \left(b-\frac1p\sum_{j=1}^m (j-1)!\,a_{pj}/\varpi^j\right).
\]

这里 \(a_j\) 的赋值下极限斜率为 \(\rho=(p-1)/p^2\)。由 Artin–Hasse 分解
\[
 A=E_p(-\varpi t)\prod_{i\ge2}\exp((\varpi t)^{p^i}/p^i)
\]
可知。\(E_p(X)=\exp(\sum X^{p^i}/p^i)\) 与其逆均整，因为其 Euler 乘积为
\(\prod_{p\nmid j}(1-X^j)^{-\mu(j)/j}\)，取对数验证即可。第 i 个指数因子的斜率为 \(1/(p-1)-(i+1/(p-1))/p^i\)，从 i 为 2 开始严格增加。故除去第二层后余下因子及其逆都在严格更大盘内收敛，得到精确值。

令
\[
 b_*=\frac1p\sum_{j\ge1}(j-1)!\,a_{pj}/\varpi^j .
\]
由 \(v_p(j!)=(j-s_p(j))/(p-1)\) 该和收敛。取 \(b=b_*\) 时，\(b_{pm}\) 用尾和表示，赋值至少为 \(\rho pm-O_p(\log(m+2))\)，这里用分解给出的 \(v_p(a_j)\ge\rho j\)。在其他剩余类中递推每步除以单位，传递项增加 \(1+1/(p-1)>p\rho\) 的赋值，也给出所需界。又 \(A=1+(p\varpi t^p-D)B_b\)，所以 B 的半径恰为 \(p^\rho\)。若 b 改变，在 \(m=p^k\) 上差值的赋值恒为 \(v_p(b-b_*)+1/(p-1)\)，半径随即降至 1。

## 识别常数

记 \((x)_j=x(x+1)\cdots(x+j-1)\)。在 \(\mathbb Z_p\) 上定义
\[
 H(x)=\sum_{j\ge0}a_{pj}\varpi^{-j}(x)_j .
\]
其系数赋值至少为 \(j((p-1)/p-1/(p-1))\)，所以可以在 0 处逐项求导，\(H'(0)=pb_*\)。展开 A 有
\[
 a_{pj}/\varpi^j=\sum_{k=0}^j p^k/((pk)!(j-k)!).
\]
对任意非负整数 n 代入 \(-n\)，交换有限求和，内和由二项式定理只留下 \(k=n\)，得
\[
 H(-n)=(-p)^n n!/(pn)!=1/\Gamma_p(pn).
\]
由[Morita 插值](gamma_dwork_classification_zh.md)和稠密性，\(H(x)=1/\Gamma_p(-px)\)。故 \(b_*=\Gamma'_p(0)\)。

在复端，沿正实 x 方向的快速衰减线在 \(-\log x\) 归一化下为斜率 \(-\gamma\) 的直线。p 端以上述 \(-\log t\) 归一化算出特征线。两种坐标之间的伸缩、对数分支及算术比较仍须单独处理。

[有限核验](check_gamma_ein_dworkdirect.py)通过系数递推和整数点阶乘公式分别计算 H，并与 Morita 差商比较。对 \(p=5,7,11,13,17,19\)，取 30 项得到 \(b_*\bmod p^3\) 依次为 \(120,128,978,2145,3718,473\)。每个素数也用 \(m=1,\ldots,30\) 检验了 \(b_{pm}\) 的赋值下界。

## 小素数

同样结果对 3 仍由原证明成立。对 \(p=2,\varpi=-2\)，Artin–Hasse 分解改为
\[
 A=E_2(2t)\exp(-4t^2)\prod_{i\ge2}\exp(-(2t)^{2^i}/2^i).
\]
额外因子斜率为 \(1/2\)，精确下极限仍为 \(1/4\)。H 中 \(a_{2j}/\varpi^j\) 的赋值仅有下界 \(-j/2\)。但对 \(x\in\mathbb Z_2\)，\((x)_j\) 的赋值至少为 \(v_2(j!)\)，而任意两点间的差商逐因子相减时，每个估计也有至少 \(v_2(j!)-\lfloor\log_2 j\rfloor\) 的赋值。这里对以零为一端的差商，可直接去掉 x 因子，余下的 j−1 项为连续二进整数，故在 0 处逐项求导成立。

直接展开得到 \(a_{2j}/\varpi^j=\sum_{k\le j}(-2)^k/((2k)!(j-k)!)\)。因此 \(H(-n)=2^n n!/(2n)!=1/\Gamma_2(2n)\)，仍给出 \(b_*=\Gamma'_2(0)\)。[核验程序](check_gamma_ein_dworkdirect.py)新增 \(p=2,3\)，得到 \(b_*\equiv1\bmod8,\ b_*\equiv3\bmod27\)，二进特征线斜率为 \(2\bmod16\)。
