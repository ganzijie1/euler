# 正矩有理部分的分母增量

在[严格正矩](gamma_bt_binetmom_zh.md)中，记 \(B(z)=\sum_{j\ge0} b_j z^{2j+1}\)，\(D=(1-z^2)d/dz\)，\(q_j=[z^{2j}]z/\operatorname{arctanh}z\)。则
\[
 (D^2-16)B=z+1/z-1/\operatorname{arctanh}z.
\]
这可由前篇递推逐项验证，使用 \(16\mu_j=\mathbf1_{j=0}-(2j+1)q_{j+1}\)。若 \(L_j\) 为 \(b_0,\ldots,b_j\) 的最小公分母，则
\[
 \log L_j=2j\log j+O(j),\qquad
 \frac{L_j}{L_{j-1}}\ \bigg|\ 2j(2j+1)\prod_{\substack{p>2\\p-1\mid2j}} p
 \quad(j\ge1).
\]
因而每一步的增长倍数对任意固定 \(\epsilon>0\) 至多为 \(\exp(O_\epsilon(j^\epsilon))\)。

## 反双曲正切的系数

对奇素数 \(p\)，\(q_0,\ldots,q_j\) 的公分母中 \(p\) 的指数恰为 \(a_j=\lfloor2j/(p-1)\rfloor\)。事实上展开
\[
 (1+\sum_{l\ge1}z^{2l}/(2l+1))^{-1}
\]
时，每个因子损失 \(v_p(2l+1)\le2l/(p-1)\)，等号仅在 \(2l+1=p\) 成立。在次数 \(a_j(p-1)\) 处全部取这个因子的项唯一达到上界。所有分母都是奇数。

## 传回正矩

比较 \(z^{2j-1}\) 的系数可知，\(q_j\) 是整数与 \(b_{j-2},b_{j-1},b_j\) 的整线性组合，\(b_j\) 的系数为 \(-2j(2j+1)\)。故奇素数的下界成立，并直接得到增量整除式。增长上界用到 \(2j\) 的约数个数为 \(j^{o(1)}\)。

更准确地，由递推归纳，奇素数的指数至多
\[
 v_p((2j+1)!)+\max_{1\le l\le j}\big(a_l-v_p((2l-1)!)\big).
\]
利用阶乘的数位和公式，后项为 \(O(\log(2j+1)/\log p)\)。2 的指数至多 \(1+v_2((2j+1)!)\)。于是上界的对数至多 \(\log((2j+1)!)+O(j)\)。下界用 \(\lfloor 2j/(p-1)\rfloor\ge v_p((2j)!)\)，对奇素数求和即得。

[精确程序](verify_gamma_bt_binetmom.py)前 129 项将递推结果与伯努利矩的直接积分逐项比较。
