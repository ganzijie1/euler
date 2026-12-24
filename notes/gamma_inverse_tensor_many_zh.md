# 近线性个有向矩可同时归零

给定 \(0<\epsilon<1\)，取 \(s=\lfloor d^{1-\epsilon}\rfloor\)。存在非零整数权重，支撑在 \([d,C_\epsilon d]\)，总变差至多 \(d^de^{O_\epsilon(d)}\)，满足
\[
 \sum_i w_i i^h=0\quad(-d\le h\le s),\qquad
 \sum_i w_i i^h\log i=\sum_i w_i i^h h_i=0\quad(0\le h\le s).
\]

## 足够多的光滑数

记 \(\delta=\epsilon/2\)，选固定整数 \(k>2/\delta\)。取 \(0<\alpha<\beta<\delta\)，使
\(1-\delta/2<k\alpha<k\beta<1-\delta/4\)。对充分大 \(X\)，在 \(X^\alpha\) 与 \(X^\beta\) 间任取 \(k\) 个有序素数，允许重复，乘积记为 \(P\)。把 \(P\) 乘上 \(X/P\) 与 \(2X/P\) 间的任意整数。该整数小于 \(X^\delta\)，所得 \(i\) 全部素因子不超过 \(X^\delta\)。由于 \(i\) 大于等于 \(X^\alpha\) 的素因子计重数至多 \(2/\alpha\)，每个结果的重数有固定上界。利用素数倒数和
\(\sum_{X^\alpha<p\le X^\beta}1/p\to\log(\beta/\alpha)>0\)，得到至少 \(c_\epsilon X\) 个不同结果。

取 \(X=C d\)，固定足够大的 \(C=C(\epsilon)\)，使所得集合 \(I\) 含至少 \(5d\) 个点。以下限定 \(i\in I\)。

## 计数

令 \(w_i=i^d b_i\)，先允许 \(b_i\) 在 \(0,\ldots,\lfloor e^{Bd}\rfloor\) 中变化，\(B\) 是稍后选定的常数。记录三组整数。

* 记录 \(\sum b_i\binom ij\)，其中 \(0\le j\le d+s\)。每项取值个数的对数至多 \((B+2C\log2)d+O_\epsilon(\log d)\)。这些信息决定所有指定幂矩。
* 对 \(p\le X^\delta,\ 0\le h\le s\)，记录 \(\sum b_i i^{d+h}v_p(i)\)。这些记录决定全部对数矩。记录总个数为 \(O_\epsilon(d^{1-\epsilon/2})\)，每项取值个数的对数为 \(O_{\epsilon,B}(d\log d)\)。
* 对 \(0\le h\le s\)，记录 \(\sum b_i i^{d+h}h_i\) 乘上 \(2\operatorname{lcm}(1,\ldots,\lfloor2X\rfloor)\)。每项取值个数的对数同样为 \(O_{\epsilon,B}(d\log d)\)。

后两组可能取值总数的对数为 \(o(d^2)\)。第一组至多为 \((B+2C\log2+o(1))d^2\)。取 \(B>2C\log2\)，两组不同的输入必有相同记录。相减后乘上 \(i^d\) 即得结论。

## 积分

按[多矩公式](gamma_inverse_tensor_multi_zh.md)，前 \(\lfloor s/2\rfloor+1\) 个偶次有向积分全为零。核不恒为零，因为每个非零权重对应独立的极点。若正半轴上变号次数少于上述个数，用各变号点的平方作根构造 \(y^2\) 的多项式，乘核后得到同号且不恒为零的函数，与积分消失矛盾。故至少有 \(\lfloor s/2\rfloor+1\) 次变号。

另一方面，由[线性区间权重下界](gamma_inverse_tensor_lower_zh.md)和[局部绝对积分下界](gamma_inverse_tensor_local_zh.md)，核的绝对积分至少为 \(d^de^{-O_\epsilon(d)}\)。这个构造的质量为零，不能直接作为欧拉常数的有理逼近。
