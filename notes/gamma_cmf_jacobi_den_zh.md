# Jacobi 组合后的既约分母

取[参数归约](gamma_cmf_jacobi_reduction_zh.md)中的 \(n,x,d,s\)，令 \(k=n-d\)。假设
\[
 k\asymp n,\quad n\le x=O(n),\quad s=o(n),\quad
 \log\max_m|w_m|=o(n\log n).
\]
对于满足双重消失条件的任意整数权重，若组合后的第一坐标非零，则其第二坐标与第一坐标之比的有理高度对数为
\[
 (1+o(1))k\log k .
\]
若比值趋于 \(\gamma\)，则这是既约分母的对数。

事实上，约去 \((-1)^d d!\binom nd^2\) 后得到
\(\sum_{i=0}^s b_i Z(k,x+d+i)\)。取 \(m_*=x+d+s\)，对参数 \((k,k,m_*)\) 作[下降转移](gamma_cmf_smith_zh.md)。若 \(B_i\) 为到 \((k,k,x+d+i)\) 的矩阵，则对已加入调和数项的两列，\(B_i\) 同时给出转移，标量为 \(m_*!/(x+d+i)!\)。故组合比值等于在最大参数处取投影行
\[
 \sum_{i=0}^s b_i\frac{(x+d+i)!}{(x+d)!}e_1^tB_i .
\]
每步矩阵元素大小为 \(O(n^3)\)。由[归约分母](gamma_cmf_jacobi_index_zh.md)，清分母后该行的对数高度至多
\[
 \log\max_m|w_m|+O(n+s\log n)=o(k\log k).
\]
于是可用[三阶既约高度主项](gamma_cmf_three_full_zh.md)。特别地，在 \(k\asymp n\) 的范围内，额外延长 \(o(n)\) 项仍不能只靠分母约分把分母对数降至线性量级。该论证不对组合误差给出下界。
