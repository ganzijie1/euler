# 零点展开的系数矩阵和阶乘正交基

沿用[幂次比较](gamma_cm_dickmanpairmixedcollision_zh.md)的 \(A_m\)，将其视为 q 的线性函数。写 \(j=r+ma,\ l=r+mb,\ 0\le r<m,\ a\ge0,\ b\ge-1\)。对不同余类系数为零。同余类有
\[
 [x^l]\big(A_m(x^j)-m x^j\log x\big)
 =\begin{cases}
 \displaystyle\frac{(-1)^{b-a}}{b-a}\frac{(a+1)!}{(b+1)!},& b\ne a,\\
 \gamma-H_{a+1},&b=a .
 \end{cases}
\]
因此不同幂次线性组合的每个系数都可直接列出，\(\gamma\) 只在对角线上。

事实上令 \(z=x^m,\ t=b-a\)。第一项 \(e^{-z}z^{-1}p_m\) 的贡献为
\[
 (-1)^{t+1}\sum_{h=\max(0,-1-t)}^a h!/(h+t+1)!.
\]
对 \(t\ne0\) 用 \(t h!/(h+t+1)!=h!/(h+t)!-(h+1)!/(h+t+1)!\) 求和，负阶乘倒数按零处理。对 \(t>0\)，下端项恰被 \(-x^j E_1(z)\) 的相应系数消去，得到公式。

## 正交基下的重合

对[矩正交基](gamma_cm_dickmanpairmixedmoment_zh.md)的 \(P_n\)，暂取 \(m=1\)，则
\[
 [x^b]\big(A_1(P_n)-P_n\log x\big)
 =
 \begin{cases}
 n!, & b=-1,\\
 \displaystyle\binom nb\frac{(n+1)!}{(b+1)!}
 (\gamma+H_{n-b}-H_b-H_{b+1}), &0\le b\le n,\\
 \displaystyle\frac{(-1)^{b+n}(n+1)!n!(b-n-1)!}{(b+1)!\,b!},& b>n .
 \end{cases}
\]
将上式在单项式基上求和，所需的部分分式是
\[
 \sum_{a=0}^n\frac{(-1)^a\binom na}{z-a}
 =\frac{(-1)^n n!}{z(z-1)\cdots(z-n)} .
\]
在节点处取常数项，其余处直接代入。由于 \(xP_n=n!V_{n+1}\)，到 n 次为止的部分恰为[差商余式](gamma_cm_dickmanpairmixedlag_zh.md)中 \(n!(A_{n+1}^{\rm Lag}+\gamma V_{n+1})/x\)。尾部从 \(n+1\) 次开始，有明确的交错符号。

## 与次数算子的交换子

限行列到 \(0,\ldots,N\)，记上述矩阵为 \(C_m\)，\(\Theta=\operatorname{diag}(0,1,\ldots,N)\)。每个同余块取
\[
 (K_m)_{r+mb,r+ma}=(-1)^{b-a}\frac{(a+1)!}{(b+1)!},
\]
其余项为零。每个块秩一。由系数直接得到
\[
 [\Theta,C_m]=m(K_m-I),\qquad
 [\Theta,eC_d-dC_e]=de(K_d-K_e).
\]
对角上的 \(\gamma\) 项不出现在这个等式中。把 \(C_m\) 逐块按对角 \((-1)^a(a+1)!\) 作相似变换，非对角项变为 \(1/(b-a)\)，为实反对称矩阵。单个块的实二次型因此只有 \(\gamma-H_{a+1}<0\) 的对角项。两个不同 m 的变换矩阵一般不同，不能直接把该符号性质用于它们的差。

