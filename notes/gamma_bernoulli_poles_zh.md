# 固定素数下逆级数的主项

固定 \(h\) 和奇素数 \(p\nmid h\)。设 \(d=(p-1)/2,\ \lambda=1/d\)。沿用[三角形权重](gamma_bernoulli_triangle_zh.md)的 \(Y,W_h,Y_p\)，记 \(b_k=(-1)^ka_{h,k}\)。令 \(\zeta\) 为本原 \(p\) 次单位根，\(\theta_j=\zeta^j+\zeta^{-j}-2,\ 1\le j\le d\)。存在非零常数 \(c_j\in\mathbb Q(\zeta)\) 使
\[
 b_k=\sum_{j=1}^d c_j\theta_j^{-k}+e_k,\qquad v_p(e_k)\ge-\lambda k/p-O_{p,h}(1).
\]
这里将赋值延拓到圆分域并取 \(v_p(p)=1\)，有 \(v_p(\theta_j)=\lambda\)，因为 \(\theta_j=(1-\zeta^j)^2/\zeta^j\)，而各 \(1-\zeta^j\) 赋值相同且乘积为 \(p\)。

## 精确分离

记 \(B(Y)=1/g(x)\)，\(U_p(Y)=\sinh(px)/\sinh x\)。由加倍公式
\[
 W_h(Y)B(Y)=\frac{pW_h(Y)U_p(Y)}{W_p(Y)}
 +pW_h(Y)U_p(Y)Y\,\frac{B(Y_p)-1}{Y_p}.
\]
因为 \(Y_p=YW_p\)，这是形式幂级数恒等式。第一项在每个 \(\theta_j\) 处有且仅有一阶极点。事实上，在 \(z=e^{-x}\) 坐标，\(W_p\) 在非平凡 \(p\) 次单位根处有二重零点，\(U_p\) 为单零点，\(W_h\) 不为零，且 \(dY/dz\ne0\)。这些点已经计尽 \(W_p\) 的根。部分分式展开给出所需常数，有限多项式部分并入 \(e_k\)。

第二项的局部估计来自 \(Y_p\) 的每个单项式 \(aY^i\) 满足 \(v_p(a)+i\lambda/p\ge\lambda\)，以及 \(v_p([Y^r]B)\ge-r\lambda\)。展开 \((B(Y_p)-1)/Y_p\) 后，加权赋值至少为 \(-\lambda\)。这证明余项估计。
