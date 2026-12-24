# 有限和与商何时能消去 Anderson 一次项的分母

写 \(K=\operatorname{Frac} W(\overline{\mathbb F}_p)\)，令 \(A_R\) 为在开圆盘 \(|t|_p<R\) 上收敛的 \(K\) 系数幂级数环，\(M_R=\operatorname{Frac} A_R\)，其中 \(0<R\le1\)。所有的等式先在 \(K((t))\) 中解释。取 \(\theta-\phi\theta=1\)，记
\[
 Y_\lambda=(1+t)^{\theta\lambda},\qquad
 \rho(\lambda)=p^{-1/(p^{v_p(\lambda)}(p-1))},\qquad \lambda\in\mathbb Z_p\setminus\{0\},
\]
并令 \(\rho(0)=1\)。

## 线性无关

当 \(\rho(\lambda)<R\) 时 \(Y_\lambda\notin M_R\)。为说明这点，令 \(D=(1+t)d/dt\)。任何在该盘上的亚纯解 \(Df=\theta\lambda f\) 在盘内都没有极点，因为任一极点求导后阶数增加一，且 \(1+t\) 在盘内可逆。于是 \(f\) 在开盘解析。具体地，在每个较小的闭盘上扩域后对分母用 Weierstrass 预备定理，所有零点因子均可约去。其在零点的展开半径至少为 \(R\)，与[精确半径](gamma_anderson_radius_zh.md)矛盾。

设 \(\Lambda_R=\{\lambda\in\mathbb Z_p:\rho(\lambda)\ge R\}\)，这是加法子群。不同模 \(\Lambda_R\) 陪集的 \(Y_\lambda\) 在 \(M_R\) 上线性无关。否则取最短关系，除以其中一项得到
\[
 1+\sum_i f_i Y_{\lambda_i-\lambda_0}=0,\qquad 0\ne f_i\in M_R.
\]
应用 \(D\) 后关系变短，所以每个 \(f_i Y_{\lambda_i-\lambda_0}\) 都是常数。这与前段矛盾。

## 精确半径及有理运算

若 \(\lambda_i\) 两两不同且 \(0\ne h_i\in A_1\)，则
\[
 \min\left(1,\operatorname{rad}\left(\sum_i h_iY_{\lambda_i}\right)\right)=\min_i\rho(\lambda_i).
\]
下界直接成立。若半径更大，选取介于两者之间且不超过 1 的 \(R\)，按模 \(\Lambda_R\) 合并各项。每个非空组的和非零，因为上段在 \(R=1\) 已给出不同参数在 \(M_1\) 上的线性无关。又至少有一组在非零陪集上，故总和不属于 \(M_R\)。

取 \(\mathbb Q\) 线性无关的 \(\lambda_1,\ldots,\lambda_s\in\mathbb Z_p\)。则对应的 \(Y_{\lambda_i}\) 在 \(M_1\) 上代数无关，因为不同单项式给出不同参数。故用这些量作有理运算若结果属于 \(M_1\)，分子和分母作为形式多项式已经成比例。一般有限组参数可取其生成的自由阿贝尔群的一组基后再应用。

## 对权一项的含义

对于有限个 \(\sigma_i\) 及任意 \(r_i\in\mathbb Z_p\)，换掉一次系数的级数可写成 \(h_iY_{-\kappa_p(\sigma_i)}\)，其中 \(h_i\) 为整单位。即便允许系数取在整个 \(M_1\) 中，也只能在相同总 Kummer 参数内发生抵消。若多个 \(\sigma_i\) 的参数存在整数关系，结论允许保留这一关系对应的乘积。特别是不能从此断言任意组合都消去了复端的 \(\gamma\)。还需了解不同 \(\sigma_i\) 和复端的对应方式。
