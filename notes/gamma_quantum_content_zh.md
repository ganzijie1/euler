# 直接乘一个整数后保留的公因数

固定有理数 c。用[单项判据](gamma_quantum_single_zh.md)的三维列 \(X_i=(a_i,b_i,d_i)^\top\)。对区间 \(j\le i\le j+5\)，取同一个整数 T，令
\[
 Q_i=(a_i+Tb_i+cd_i)b_i,\qquad
 L_i=M_i/\operatorname{den}(C_i-c),\qquad
 C_i=2\mathcal H_i+\mathcal H_{h(i)}.
\]
对充分大的 j，所有 \(L_i\) 都为整数。若 \(T\equiv T_i\bmod M_i\) 对六项均成立，如取 \(T=T_{j+5}\)，则
\[
 \gcd_i L_i\mid \gcd_i Q_i,\qquad
 1\le\frac{\gcd_i Q_i}{\gcd_i L_i}\le j^{O(1)} .
\]
上界甚至不需要 T 的同余条件。

## 整数二次型

在[整格](gamma_quantum_stableplane_zh.md)中，令
\[
 (x,y,z)=(M_i u-T_i v-C_i M_i w,v,M_i w).
\]
则
\[
 (x+Ty+cz)y=M_i uv+(T-T_i)v^2+(c-C_i)M_i wv.
\]
其各项系数的公因数在给定同余下恰为 \(L_i\)。这给出下界。

反向用[六个平方恢复矩阵](gamma_quantum_singlesquare_zh.md)。在 \(H_j\) 坐标下表示上述同一个二次型，六个取值就是 \(Q_i\)。因恢复矩阵分母至多为 \(j^{O(1)}\)，六个值的最大公因数整除 \(j^{O(1)}\) 大小的某一正整数乘该型的系数公因数。把坐标改为整格的 \(u,v,w\) 仅需整数可逆变换。取 \(uv,wv\) 的系数可见这个公因数整除 \(L_j\)，与 T 的选择无关。最后 \(M_i/M_j\) 及 \(C_i-C_j\) 的分母和分子为多项式大小，所以 \(L_j/\gcd_i L_i\) 也是多项式大小。这一步由 \(\operatorname{den}(C_i-c)\mid\operatorname{den}(C_j-c)\operatorname{den}(C_i-C_j)\) 及交换 i、j 得到。

## 应用

若 \(\gamma=c\) 有理，取 \(z_i=-a_i-cd_i\) 为一次逼近的最近整数。提升到平方模数若有任何一组相容余数，则取 T 为这六个模数最小公倍数上的代表，\(Q_i=(Tb_i-z_i)b_i\) 都被 \(M_i^2\) 整除。六个平方模数的最大公因数至少为 \(M_j^2/j^{O(1)}\)，与上界冲突。因此直接乘 \(b_i\) 后，相容性在每个充分大的六项窗口都失败。这排除了这种提升方法。

[有限复算](verify_gamma_quantum_content.py)用 \(c=0,2/3,11/19\)，从 30 至 380 共 351 个起点，检查 1053 组下界整除。在起点 380，三个 c 对应的下界均为 2816 位二进制整数，公因数均为下界的 9 倍。
