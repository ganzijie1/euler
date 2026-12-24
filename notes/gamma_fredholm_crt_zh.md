# 同一列整数指数在全部固定素数处的极限

这里允许改变采样分母，保留[中心差分](gamma_fredholm_center_zh.md)的全部原始求导矩。给每个 \(p\ge5\) 任意指定 \(\xi_p\in\mathbb Z_p\)。存在同一列有理点 Gamma 对数的整数线性组合 \(X_{m,v}\)，满足
\[
 (-1)^{m-1}(X_{m,\infty}-\gamma)=\exp(-8m^2+o(m^2)),\qquad
 X_{m,p}\equiv \xi_p\pmod {p^{\lfloor\log_p(2m)\rfloor}}\quad(5\le p\le2m).
\]
这里局部值使用前文的 \(G_p\)，取 \(\log_p p=0\)。节点分母和指数绝对值和均为 \(\exp(O(m))\)。组合可同时在全部列出的素数上取值，不涉及假设 \(\gamma\) 有理。

## 构造

令 \(D=\operatorname{lcm}(1,\ldots,2m),\ C=\binom{2m}m\)。Legendre 公式给 \(C\mid D\)。记
\[
 T_v(Q)=Q\sum_{j=1}^m c_j\big(F_v(1-j/Q)-F_v(1+j/Q)\big),
 \quad U_v=\frac{T_v((1+D)D^3)-T_v(D^3)}{D}.
\]
取 \(X_{m,v}=T_v(D^2)+n U_v/C\)，其中 \(0\le n<CD\)。由 \(D c_j\in\mathbb Z\) 和 \(C\mid D\) 知所有指数已为整数。每个 \(T\) 都对次数至多 \(2m\) 的多项式给出同一个负导数泛函，故修正项对这些矩全为零。

## 实端

在 \(Q=D^2\) 时由[插值积分](gamma_fredholm_odd_zh.md)，误差绝对值在
\[
 (m!)^2 Q^{-2m}/(2m+1)
 \quad\text{与}\quad
 \zeta(2m)(m!)^2 Q^{-2m}\prod_{j=1}^m(1-j^2/Q^2)^{-1}
\]
之间。用 \(\log D=2m+o(m)\) 得到主项。另两个尺度的误差同号，绝对值分别至多为原误差的 \(D^{-2m}\) 倍。因 \(n/(CD)<1\)，保留原符号与主项。

## 同时选择整数

固定 \(5\le p\le2m\)，记 \(e=v_p(D)\ge1,\ f=v_p(C)\le e\)。用局部展开
\[
 T_p(Q)=1+\log_p Q+
 2\sum_{j=1}^m A(j)\big(\log_p j+R(Q/j)\big),\qquad
 A(j)=-jc_j .
\]
因 \(CA(j)\) 为整数，\(CT_p(D^2)\) 在 \(p\) 处整。另两个尺度中 \(Q/j\) 至少被 \(p^{2e}\) 整除，因此
\[
 U_p\equiv\log_p(1+D)/D\equiv1\pmod {p^e}.
\]
第一步余项的赋值至少为 \(4e-f-e\ge2e\)。于是可以解出
\[
 nU_p\equiv C(\xi_p-T_p(D^2))\pmod{p^{e+f}}.
\]
对所有列出的素数应用中国剩余定理，模数之积整除 \(CD\)。由此得到所需的同一个 \(n\)。

## 局限

任意固定素数处的精度都趋向无穷，而同一个实极限可以伴随任意这些局部极限。因而仅依赖节点分母和指数的上述增长界、各阶求导精度以及两端收敛，无法证明实端有理关系必然传递。这个例子并没有给出一族带有指定比较同构的几何对象。
