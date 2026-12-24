# 七个插值系数恢复欧拉常数和六个素数的对数

对 \(m=1,\ldots,7\)，写 \(n=m+1\)。令 \(c_1,\ldots,c_7\) 为下列三角系统的唯一解
\[
 \gamma+\log n-f_n=\sum_{k=1}^m c_kL_k(n).
\]
这里用[负平方插值](gamma_bernoulli_newtonlog_zh.md)的中心差分，\(L_m(m+1)\ne0\)。系数取自精确等式，包含了原来的余项。令 \(P=(2,3,5,7,11,13)\)，则
\[
 \mathbb Q(c_1,\ldots,c_7)=\mathbb Q(\gamma,\log p:p\in P).
\]
再添第八式也成立，右边同时添加 \(\log17\)。

## 恢复矩阵

记 \(V_{mp}=v_p(n)\)，\(W_{mkp}=\sum_{j=-k}^k(-1)^j\binom{2k}{k+j}v_p(n+j)\)，取 \(k\le m\)，其余为零。记 \(R(c)_{mp}=V_{mp}-\sum_k c_kW_{mkp}\)。则
\[
 [\mathbf1,R(c)](\gamma,\log2,\ldots,\log13)^t=(f_2,\ldots,f_8)^t.
\]
[区间证书](verify_gamma_bernoulli_recover.py)在 512 位精度下验证行列式落在 \((-0.112,-0.111)\) 内，八元情形行列式在 \((-0.00071,-0.00070)\) 内。由 Cramer 法则即得域相等。

## 有理性假设下的代数独立性

以下使用 Schanuel 对素数对数的推论，即六个对数代数独立。若 \(\gamma\) 代数，则任取六个 \(c_i\) 都代数独立。证明时将 \(\gamma\) 固定，把六个对数改成变量 \(z\)。三角系统定义六变量上的七个有理函数。令 \(J_{mk}=\sum_p W_{mkp}z_p\)。对系统求导，得到
\[
 \partial c/\partial z=J^{-1}R(c).
\]
在实际点，[同一证书](verify_gamma_bernoulli_recover.py)验证删去任意一行的六阶子式都不为零，故这些有理函数中任意六个在 \(\overline{\mathbb Q}\) 上代数独立。代入代数独立的 \(z_p=\log p\) 保持该结论。

在更强的假设 \(\gamma\in\mathbb Q\) 下，另有一个有理系数关系
\[
 \det[f-\gamma\mathbf1,R(c)]=0.
\]
因而 Schanuel 提供的六个自由变量与有理性假设相容。要用此方法证明无理性，还需排除上述有理参数的行列式关系，或找到任意六个系数间独立来源的代数关系。系数的定义已用到 \(\gamma\)，域恢复本身没有增加超越次数。
