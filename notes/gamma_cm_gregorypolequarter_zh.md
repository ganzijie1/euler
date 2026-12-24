# 固定 Gregory 分子的密度一分母下界

对任意固定非零整数多项式 C，在自然密度一的长度上有
\[
 \log\operatorname{den}(S_{n+1})\ge (1/4-o(1))n\log n .
\]
以下给出适用于分块改变分子的更一般估计。

令 \(X\le n\le2X,\ K=\lfloor\sqrt X\rfloor,\ Y=X^{1/4}/\log^2 X\)。把区间分成长度 K 的块，每块使用同一个整数多项式 C，允许块间改变。记 \(H_C=\max(2,\sum|c_j|)\)。对每个 \(p\le Y\) 满足 \(C(\zeta_p)\ne0\) 及 \(\log H_C\le X\log p/(3(p-1))\)，每块除至多 \(4p(p-1)\) 个 n 外都有
\[
 -v_p(S_{n+1})\log p
 \ge \frac{n\log p}{p-1}-O(pK\log X)-\log H_C .
\]

事实上沿用[例外长度的矩阵](gamma_cm_gregorypoledensity_zh.md)，取 \(q=p,\ d=p-1\)。[一致非零定理](gamma_cm_gregorypoleuniform_zh.md)对这些素数全部适用。逆矩阵的 p 进损失乘 \(\log p\) 至多为 \(O(pK\log X)\)。为免多算一次域次数，将原矩阵乘 \(p^K\prod_{l=1}^K(n+l)\)，得到代数整数矩阵。其行列式的平方是非零有理整数，因为伽罗瓦作用只置换列。每个复嵌入下各项的绝对值至多 \(\exp(O(K\log X))\)，故该平方的对数至多 \(O(pK\log X)\)。由伴随矩阵得逆矩阵估计。又 \(v_p(C(\zeta_p))\log p\le\log H_C\)，由 p 全分歧及域范数得出。分层公式的下一层误差在负赋值乘 \(\log p\) 的尺度至多为 \(n\log p/(p(p-1))+O(\log X)\)。

上述论证在 \(\log H_C\le n\log p/(3(p-1))\) 时直接给出所需矛盾，故以下只对满足这一限制的素数使用估计。若 \(\log H_C\) 接近主项，不能直接忽略下一层误差。

假设各块有 \(\log H_C=O(\sqrt X)\)，且各块被 \(C(\zeta_p)=0\) 排除的素数满足
\(\sum_{p\le Y,\ C(\zeta_p)=0}\log p/(p-1)=o(\log X)\)，均一致成立。则求和后的解析损失为 \(O(KY^2\log X+Y\sqrt X)=o(X)\)。各块因异常 n 损失的主项权重平均至多
\[
 O\left(K^{-1}\sum_{p\le Y}p\log p\right)=o(1).
\]
由 Markov 不等式和 \(\sum_{p\le Y}\log p/(p-1)=\log Y+O(1)\)，得到所述密度一结论。固定 C 时两项假设都成立。此结论不能直接应用到每一个长度都独立选择新分子的搜索。
