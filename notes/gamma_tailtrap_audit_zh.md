# 关于一个声称已形式化的尾项论证

检查了 [AEjonanonymous 的 Lean 源文件](https://github.com/AEjonanonymous/Euler-Mascheroni/blob/main/Proof_Of_Euler-Mascheroni_Constant_Irrationality.lean)。以下是对命题的直接检查，无需判断文件能否编译。

若把 partial_sum 的分子和分母写作 \(A,B\)，则 is_rational_gamma 对所有 \(n>1,N\) 要求
\[
 \frac{Aq}{Bq}<\frac pq<\frac{Aq+1}{Bq}.
\]
因此定义本身给出 \(0<pB-Aq<1\)。特别取 \(n=2,N=0\)，有 \(A=0,B=1\)，只剩下 \(0<p<1\)。此处未用到任何关于欧拉常数的性质。get_trap 的上界分母 \((N+1)n^{N+1}\) 没有出现在这个上界中。

即便展开到无穷，固定 \(n\) 的和也是 \(1/n-\log(1+1/n)\)。还需对 \(n\) 求和才能得到欧拉常数。因而该命题不能提供从 \(\gamma=p/q\) 到上述不等式的推导。
