# 大素数处的第二位与配对有理修正

取充分大的 \(n\) 和 \(n<p<2n\) 的素数，\(B=D_n=\operatorname{lcm}(1,\ldots,2n)\)。令 \(X_{n,p}(B)\) 为[对称 Gamma 乘积](gamma_fredholm_centered_window_zh.md)的模型对数。若 \(u\) 是正整数，\(p\nmid u\)，则
\[
 X_{n,p}(uB)-X_{n,p}(B)\equiv\log_p u\pmod{p^2}.
\]
对任意整数向量 \(c\)，将配对有理修正写成
\[
 A(B,c)=\prod_{j=1}^n\left(\frac{B+j}{B-j}\right)^{c_j}.
\]
若 \(u=1+p\)，则
\[
 \log_p A(uB,uc)-\log_p A(B,c)\equiv0\pmod{p^2}.
\]
因此在同一伸缩下，两组 \(P_n/A\) 的模型对数相差 \(p\bmod p^2\)，至少一组不是零模 \(p^2\)。

## 计算

写 \(c'_j=2jw_{n,j}\)。由[局部展开](gamma_fredholm_local_zh.md)，
\[
 X_{n,p}(B)=1+\log_p B-\sum c'_j\log_p j
 -\sum c'_j R(B/j),\quad
 R(z)=\sum_{r\ge1}\frac{B_{2r}}{2r(2r-1)}z^{2r}.
\]
这里 \(B_{2r}\) 是 Bernoulli 数。虽然 \(c'_j\) 可能有 \(p\) 分母，但
\[
 \sum c'_j j^{-2r}=[T^r]\prod_{j=1}^n(1-T/j^2)^{-1}
\]
由部分分式成立，右边为 \(p\) 进整数。故整个余项和被 \(p^2\) 整除，利用 \(v_p(B)=1\) 与 Bernoulli 数分母界即可。对 \(uB\) 同理。

对每个 \(j\)，有 \(\log_p((B+j)/(B-j))\equiv 2B/j\bmod p^2\)，因对数消去符号。改变分母和指数后，差为 \(2B(u^2-1)\sum c_j/j\bmod p^2\)，从而得证。

## 对实端有理假设的检验

若 \(0<\gamma=t=a/d<1\) 为既约分数，令 \(m=\max\{k:dD_k\mid B\}\)，取 \(c_j=tBw_{m,j}\) 对 \(j\le m\)，其余取零。对 \(V=B,(1+p)B\) 和相应的 \(c(V)=Vc/B\)，有
\[
 \left|\log \frac{P_n(V)}{A(V,c(V))}\right|
 \ll_t\frac{(m!)^2}{(2m+1)V^{2m}}.
\]
这由两组[实端余项](gamma_fredholm_centered_oddlog_zh.md)得到，且 \(m\gg_d n\)。即使不作有理假设，两组实端对数之差也满足同样量级的上界（用 \(V=B\)），因为其共同主项 \(\gamma-t\) 相消。因此仅依靠尺度间差异很小来传递模 \(p^2\) 关系会失败。若要利用有理假设，必须对各自的绝对取值另作比较。
