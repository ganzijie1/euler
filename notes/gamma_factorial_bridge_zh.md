# 同一整数序列的两种导数

定义
\[
 E_\infty(x)=\int_0^\infty e^{-t}(1+t)^x\,dt,\qquad
 E_p(x)=\sum_{k\ge0} x(x-1)\cdots(x-k+1).
\]
局部级数首项为 1。对 \(x\in\mathbb Z_p\)，每项被 \(k!\) 整除，故一致收敛。在 \(x=a+py,\ a=0,\ldots,p-1\) 上，至少 \(\lfloor k/p\rfloor\) 个因子在整系数幂级数环中被 \(p\) 整除，故逐项求导也合法。两者在非负整数取相同的值
\[
 e_n=n!\sum_{j=0}^n 1/j!,
\]
且均满足 \(E(x)=1+xE(x-1)\)。前者用分部积分，后者用级数移位。

记 \(\delta_v=E_v(-1)\)，则 \(\delta_\infty\) 为 Gompertz 常数而 \(\delta_p=\sum_{j\ge0}(-1)^j j!\)。求导给出
\[
 E_v'(n)=n!\delta_v+D_n,\qquad D_0=0,\quad D_n=nD_{n-1}+e_{n-1}.
\]
因此每个 \(D_n\) 都是整数。由[混合积分](gamma_mixed_division_zh.md)有
\[
 A_n=E_\infty'(n)+(\gamma-H_n)e_n .
\]
可直接由两边在零的取值及 \(A_n=nA_{n-1}+\gamma-H_n\) 证明。

## 消去导数中的常数

若有理系数 \(c_n\) 只在有限个下标上非零，则 \(\sum c_n E_v'(n)=\sum c_n D_n+\delta_v\sum c_n n!\)。要使该量在无穷多个以上的意义下统一，更精确地说，若要求几乎所有 \(p\) 的值等于同一个有理数，则必有 \(\sum c_n n!=0\)。否则几乎所有 \(\delta_p\) 等于同一有理数，与[Ernvall-Hytönen、Matala-aho 和 Seppälä 的结果](https://arxiv.org/abs/1809.03859)在 \(\xi=-1\) 的情形矛盾。

这组系数的核由相邻差 \(E_v'(n)-nE_v'(n-1)=e_{n-1}\) 生成。对 \(A_n\) 取同样的差分得到 \(A_n-nA_{n-1}=\gamma-H_n\)。因此所有这些差分都包含在[混合除法的整格](gamma_mixed_lattice_zh.md)中。若 \(c_n\) 为整数，依次从最高下标减去对应的相邻差时始终保持整系数。
