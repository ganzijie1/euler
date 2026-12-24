# 同一分圆塔中两列趋向欧拉常数的和

固定奇素数 \(p\)，令 \(q=p^m,\ d=\varphi(q)/2\)。对 \(1\le h<q/2,\ p\nmid h\)，置
\[
 Z(q,h)=d^{-1}\sum_{\chi\bmod q,\ \chi(-1)=-1}\overline{\chi(h)}V_{\chi^*}.
\]
这里 \(\chi^*\) 为原始特征，导子是正次 \(p\) 幂，所以没有附加的 Euler 因子。\(V\) 可用[对数 Gamma 展开](gamma_cm_dirichlet_zh.md)直接给出。置 \(x=\lfloor\sqrt q\rfloor\)，
\[
 A_m=-Z(q,1),\qquad
 B_m=\log x-\frac{\log p}{p-1}+
 \sum_{\substack{2\le h\le x\\p\nmid h}}Z(q,h).
\]
两列均趋于 \(\gamma\)，且各自与极限的差绝对可求和。在[指数导子的假设](gamma_cm_dirichlet_zh.md)下，导数却分别在 Haar 几乎处处和任意有限 \(L^r\) 中趋于 1 和 0。

## 实端

由正交性及对数导数展开，
\[
 Z(q,h)=-\gamma\mathbf1_{h=1}-
 \sum_{n\ge1}\frac{\Lambda(n)}n
 \left(\mathbf1_{n\equiv h\bmod q}-\mathbf1_{n\equiv-h\bmod q}\right).
\]
取 \(Y=\exp(q^{1/8})\)。由 [Siegel–Walfisz 估计](https://www.imsc.res.in/~anupdixit/Ihara-final-revised.pdf#page=3)取指数 8 并分部求和，\(Y\) 以上的尾和为 \(O(e^{-c q^{1/16}})\)。至 \(Y\) 除去 \(n=h\) 后绝对值和至多 \(O(q^{-1}\log^2Y)=O(q^{-3/4})\)。故 \(A_m=\gamma+O(q^{-3/4})\)。而
\[
 B_m=\log x-\frac{\log p}{p-1}
 -\sum_{2\le h\le x,\ p\nmid h}\frac{\Lambda(h)}h+O(q^{-1/4}).
\]
普通素数定理的同类误差和分部求和给出 \(\sum_{h\le x}\Lambda(h)/h=\log x-\gamma+O(e^{-c\sqrt{\log x}})\)。常数项由 \(-\zeta'(1+s)/\zeta(1+s)=1/s-\gamma+O(s)\) 确定。去掉的 \(p\) 幂贡献 \(\log p/(p-1)+O_p(x^{-1})\)。所得误差沿 \(m\) 可求和。

## 导子端

令 \(I_h(u)=\mathbf1_{u\equiv h\bmod q}-\mathbf1_{u\equiv-h\bmod q}\)。则
\[
 \partial_u A_m=1-I_1(u),\qquad
 \partial_u B_m=\sum_{2\le h\le x,\,p\nmid h} I_h(u).
\]
两式的非常数部分均有界于 1，支撑概率分别为 \(O_p(q^{-1})\) 和 \(O_p(q^{-1/2})\)。于是由求和及 Borel–Cantelli 得所述收敛。甚至在每个固定的有限 \(L^r\) 范数下，误差范数之和也收敛。

因此只要求实值和导数在同一塔内都有可求和误差，仍不能把导子与极限交换。若要由 \(A_m\) 识别 \(\partial_u\gamma\)，还必须指出一个排除 \(B_m\) 的额外相容条件。
## 去掉所有显式对数项

第二列可以完全改用系数 \(\pm1\) 的有限和。写
\(M_q(y)=-\sum_{2\le h\le y,\ p\nmid h} Z(q,h)\)，取 \(v=q^{1/4}\) 和 \(w=v^2 p^{-1/(p-1)}\)，令
\[
 C_m=M_q(w)-2M_q(v).
\]
重叠区间的系数合并后绝对值为 1。由上式
\(M_q(y)=\log y-\gamma-\log p/(p-1)+O_p(e^{-c\sqrt{\log y}}+yq^{-3/4})\)，故 \(C_m\to\gamma\)，导子仍几乎处处及在所有有限 \(L^r\) 中趋零，误差范数可求和。

更强地，取 \(v=q^{1/8}\) 以及 \(v^2\) 与 \(v^3\) 形成的两段，可使下标全部趋于无穷。例如
\[
 [M_q(v^3)-M_q(v^2)]-[M_q(v^2)-M_q(v)]\to0.
\]
把最上端 \(v^3\) 改为 \(e^\lambda v^3\) 就得到任意指定的实极限 \(\lambda\)，保持整数系数和导子极限。此最后一个版本的截断位置用到了目标值，前面的 \(C_m\) 没有。
