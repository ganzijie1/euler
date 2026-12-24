# 任意固定指数多项式倍数

取非零 \(A\in\mathbb Z[x,U]\)，定义 \(C_A(D,k)\) 为使
\[
 C A(x,e^{-x})\operatorname{Ein}(x)+B(x,e^{-x})=O(x^k)
\]
可由某个总次数至多 \(D\) 的整系数 \(B\) 实现的最小正整数 \(C\)。若 \(200\sqrt{k}\le D\le k\)，则
\[
 \log C_A(D,k)=k\log(k/D)+O_A(k).
\]

上界只需对[常数倍](gamma_ein_scalar_cost_zh.md)采用次数 \(D-\deg A\)，将所得近似乘以 \(A\)。

## 投影到单个指数

记 \(A=\sum_{j\in I} a_j(x)U^j\)，\(r_j=\deg a_j\)，选 \(h\in I\)，令
\[
 P(\partial)= (\partial+h)^{r_h}\prod_{j\ne h}(\partial+j)^{r_j+1},
 \quad R=\deg P,\qquad \partial=d/dx.
\]
则 \(P(\partial)A=c U^h\)，其中
\[
 c=r_h!\,[x^{r_h}]a_h\prod_{j\ne h}(j-h)^{r_j+1}\ne0 .
\]
设 \(Y=\operatorname{Ein}(x)\)。因 \(Y'=(1-U)/x\)，对每个 \(1\le j\le R\)，\(x^R Y^{(j)}\) 都是 \(x,U\) 的整系数多项式。对原式作用 \(x^R P(\partial)\) 得
\[
 C c x^R U^hY+B_1(x,U)=O(x^k),\qquad \deg B_1\le D+R+1
\]
对充分大 \(k\) 成立。再乘 \(U^{-h}\) 只会把 \(B_1\) 的节点平移到另一组整数，允许负整数。

## 保留 \(x^R\) 的积分检验

置 \(D'=D+R+1\)。对于 \(p\le(k-1-R)/D'\)，令
\[
 a=\lfloor(k-1-R)/p\rfloor,\qquad f(t)=t^R(t^p-t)^a.
\]
多项式次数小于 \(k\)。按[常数倍的系数对偶](gamma_ein_scalar_cost_zh.md)，\(B_1 U^{-h}\) 部分的贡献被 \(p^{a-D'}\) 整除。另一项除去符号及 \(Cc\) 后为
\[
 \int_0^1\frac{f^{(R)}(t)}t\,dt
 =R!\int_0^1\frac{(t^p-t)^a}t\,dt .
\]
分部积分时端点项全为零，因为 0 处消失阶为 \(R+a\)，1 处消失阶为 \(a>R\)。右边除去 \(R!\) 后估值至多为零，见前文的 Beta 积分。因此
\[
 v_p(C)\ge a-D'-v_p(cR!).
\]
最后一项的加权和至多 \(\log|cR!|\)，与 \(D,k\) 无关，求和即得结论。
