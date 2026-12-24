# 展开平方后再提升

取[二进提升](gamma_cm_divisorlift_zh.md)中的参数及记号。令 \(r=2m,\ R=2^{\lceil 2 L\log_2 L\rceil}\)。将 \(\prod_{i=1}^m(1-X/X_i)^2\) 展开，直接将各系数向上取整到 \(1/(R(2j)!^2)\) 的网格。常数项保持为一。

写 \(a_j=T^d S_j/(Ca(2j)!^2)\)，此时 \(a_j\) 为整数且每一项都奇。证明与[矩阵奇偶计算](gamma_cm_divisorlift_zh.md)取 \(i=0\) 相同。用 \(u_j\) 表示网格分子，令 \(J=\lfloor\log_2((2r)!^2)\rfloor\)。将 \(u_r\) 增加一个小于 \(2^{J+1}\) 的非负整数，使
\[
 \sum a_j u_j\equiv 2^J\bmod 2^{J+1}.
\]
最高项改动不超过 \(2/R\)，全部改动同号，故在每个正实点上保持非负，并逐项增大对偶和。以 \(W\) 表示所得有理上界，则
\[
 -\log(W-\gamma)=2L\log L+O(L\sqrt{\log L}),\qquad
 \log\operatorname{den}(W)=10L\log L+O(L\sqrt{\log L}).
\]
第一式用 \(\sum_{j=1}^r\mu_j\le\exp(O(L))\) 估计新增误差，再用原平方的下界。第二式由二进分母指数
\((k+1)d+\log_2 R-J-v_2(Ca)+1\)
得到，因为 \(J\log 2=4L\log L+O(L)\)，且奇分母部分只来自调和数。

[整数核对](verify_gamma_cm_divisorlinear.py)在 \(L=17,B=16384\) 时直接指定 \(J=235\)，所得最简分母有 1995 位，实误差约 \(2^{-266}\)。
