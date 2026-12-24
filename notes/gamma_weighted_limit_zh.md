# 逆平方权重的精确极限

令 \(M=2^k,\ R=\lfloor\sqrt M/16\rfloor\)。给定整数 \(S,A\)，用 \(U(n)=H_n-1/(2n)\)，定义
\[
 B_M(S,A)=\min\sum_{R\le n\le2M+2}|w_n|/n^2
\]
其中 \(w_n\) 是整数，要求
\[
 \sum w_n=S,\quad\prod n^{w_n}=1,\quad\sum w_nU(n)=A .
\]
对于充分大的 \(M\)，同时对所有 \(S,A\) 有
\[
 12|S\gamma-A|\le B_M(S,A)
 \le (12+O(\log M/M))|S\gamma-A|
 +O(|S|\log M/M^2+1/\log M).
\]

## 逼近实数最优代价

由 [Binet 积分](gamma_pade_binet.md)，
\[
 V(n)=\gamma+\log n-U(n)=\frac1{12n^2}+O(n^{-4}),
 \qquad 0<V(n)<\frac1{12n^2}.
\]
因此每个可行向量都有下界。用 \(e_n\) 表示单位向量，取
\[
 b=S[k e_{M/2}-(k-1)e_M],\qquad
 v=e_{2^u}+(u-k)e_{M/2}-(1+u-k)e_M,
\]
其中 \(l=2^u\in[R,2R)\)。两者均消去对数，系数和分别为 \(S,0\)。记代价为 \(B(w)\)，记 \(V(w)=\sum_n w_n V(n)\)。有
\[
 B(b)\ll |S|\log M/M^2,\quad
 V(v)=1/(12l^2)+O(\log M/M^2),\quad
 B(v)=l^{-2}+O(\log M/M^2).
\]
故 \(B(v)/V(v)=12+O(\log M/M)\)。取最近整数
\[
 j=\operatorname{round}((S\gamma-A-V(b))/V(v)).
\]
此处被取整量实际是有理数，因为分子为 \(\sum b_n U(n)-A\)，分母为 \(-\sum v_nU(n)\)。令 \(w^*=b+jv\)，它的代价满足所需上界，投影还差 \(r=\sum w_n^*U(n)-A=O(1/M)\)。

## 消去剩余有理数

所得 \(r\) 的分母整除 \(2\operatorname{lcm}(1,\ldots,M)\)。由[加权取整](gamma_weighted_crt_zh.md)得到 \(\sum c_n/d_n=r\)，代价 \(O(1/\log M)\)。对每个 \(n\)，把
\[
 c_n(e_n-e_{n+1}-e_{2n}+e_{2n+2})
\]
加入 \(w^*\)。系数和、对数投影都不变，调和投影恰减少 \(c_n/d_n\)，且代价至多 \(4|c_n|/n^2\)。合并即得结论。

因此对固定整数对，\(B_M\) 趋于 \(12|S\gamma-A|\)。若有某个固定的 \(S\ne0,A\) 使代价趋零，则 \(\gamma=A/S\)。这也说明，当 \(S,A\) 允许变化时，单凭某些非零权重的总代价趋零不足以证明无理性，必须保证线性形式非零。
