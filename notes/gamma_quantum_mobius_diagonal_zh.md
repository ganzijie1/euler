# 以欧拉常数为实极限、以阶乘级数比为有限处极限

取奇整数 \(m>1\)。令 \(l\) 是离 \(m/2\) 最近的奇整数，\(z=1+m,\ x=1/(2z)\)。对奇整数 \(q=2h+1\) 令
\[
 X(q,z)= H_h-\frac{\sum_{i=0}^h H_i(x/2)^{2i}/i!^2}
 {\sum_{i=0}^h(x/2)^{2i}/i!^2},\qquad
 R_m=2X(m,z)-X(ml,z).
\]
则 \(R_m\) 为有理数且 \(R_m=\gamma+O(1/m)\)。同时对每个固定奇素数 \(p\)，当 \(v_p(m)\to\infty\) 时，
\[
 R_m\longrightarrow U_1(1)/U(1)\quad\text{于 }\mathbb Q_p
 \qquad\text{若 }U(1)\ne0 .
\]
对任意非零有理多项式 \(P\)，无穷多个奇素数满足 \(U(1)\ne0\) 且 \(P(U_1(1)/U(1))\ne0\)。

## 同一个有理式

用[参数导数](gamma_quantum_mobius_firstjet_zh.md)的 \(G_q\)。奇正整数 \(q=2h+1\) 时，\(G_q\) 和它的一阶参数导数均在 \(j=h\) 之后终止，因为后续各项含二重零因子。在第 \(j\le h\) 项，其对数导数为
\[
 2\sum_{s=0}^{j-1}\frac1{q-1-2s}=H_h-H_{h-j}.
\]
将和倒序，得
\[
 X(q,z)=\frac{\partial_q G_q(z)}{G_q(z)} .
\]
在实端，\(S_h(x)/I_h(x)=O(m^{-2})\) 一致成立，而 \(H_{(q-1)/2}=\log(q/2)+\gamma+O(q^{-2})\)。故
\[
 R_m=\gamma+\log\frac m{2l}+O(m^{-2}).
\]
在有限处，对全部 \(p\) 整 \(q,z\) 和奇素数 \(p\)，\(G_q\) 的第 \(j\) 项至少有赋值 \(2\lfloor j/p\rfloor\)，参数导数损失至多一层这个计数中的重因子，即下界可取 \(2\lfloor j/p\rfloor-1\)。两级数一致收敛且连续。因 \(m,ml\to0,\ z\to1\)，得有限处极限。可取 \(m\) 为 \(k!\) 的奇数部分，使所有奇素数方向共用同一序列。

## 与有理假设的关系

最后的非零性由[四个级数的独立性](gamma_quantum_mobius_firstjet_zh.md)与 [Bertrand、Chirskii、Yebbou](https://www.numdam.org/item/AFST_2004_6_13_2_241_0.pdf#page=6) 的全局关系定理，应用于 \(U^{1+\deg P}P(U_1/U)\) 即得。若 \(\gamma\) 有理，则无穷多个素数上该列的有限处极限存在且不同于 \(\gamma\)。这仍与有理数列的实极限相容，缺少能迫使二者相同的独立算术约束。
