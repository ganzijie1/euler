# 单条移位路径的格指数

沿用[移位公式](gamma_laplace_shift_zh.md)，这次只取路径上各点生成的模
\[
 A=\sum_{n=0}^N U_n P_m,\qquad B=\sum_{i=0}^m(e^{at}-1)^i A,\qquad a\in\mathbb Z\setminus\{0\}.
\]
这里 \(U_0=1\)。\(B\) 是使指数变换稳定的最小扩格。对 \(1\le N\le m\)，一致地有
\[
 \log[A:P_m]=m\log(N!)+O(m^2),\qquad
 \log[B:A]=\tfrac12m^2\log m+O_a(m^2).
\]
因此即使路径长为 \(m\)，指数变换的额外代价仍保留完整主项。

## 素数处的界

令 \(K=\lfloor N/p\rfloor,\ H=v_p(N!)\)。在 \(\mathbb Z_p[t]/(t^{m+1})\) 中，
\[
 U_{kp}(t)=U_k(t/p)\prod_{i\le kp,\ p\nmid i}(1+t/i).
\]
第二因子是单位，故 \(A_p\) 含全部 \(U_k(t/p)\)，\(k\le K\)。由于 \(U_k(x)=\binom{x+k}k\)，这些多项式的整数张成包含 \(1,x,\dots,x^K\)。事实上先用 Vandermonde 卷积得到与 \(\binom xk\) 之间的单位三角变换，再用第二类 Stirling 数展开单项式。因而
\[
 \bigoplus_{j=0}^m p^{-\min(j,K)}\mathbb Z_p t^j
 \ \subset A_p\subset p^{-H}(P_m)_p .
\]
两端相对 \(P_m\) 的指数赋值相差
\[
 E_p=(m+1)(H-K)+K(K+1)/2 .
\]
由 \(\sum_{p}\log p/(p(p-1))<\infty\)，有 \(\sum_p E_p\log p=O(m^2)\)。这证明第一式。

令 \(r_p(d)=\sum_{j=0}^d\lfloor j/p\rfloor\) 当 \(p\nmid a\)，且对 \(p\mid a\) 置零。由[指数变换格](gamma_laplace_single_zh.md)，\(B_p\subset p^{-H}R_m(a)_p\)，故
\[
 v_p([B:A])\le r_p(m)+E_p .
\]
另一方面对 \(j<K\) 保留 \(p^{-j}t^j\)，对从 \(K\) 到 \(m\) 的次数用 \(p^{-K}t^K R_{m-K}(a)_p\)。这两部分直和包含在 \(B_p\)，所以
\[
 v_p([B:A])\ge r_p(m-K)-E_p .
\]
由于 \(r_p(m)-r_p(m-K)\le Km/p\)，其乘 \(\log p\) 的总和为 \(O(m^2)\)。由单个变换的指数公式得到所述第二式。

## 大素数处的等式

若 \(p^2>m\)，则 \(A_p\) 等于第一组包含式的左端。因为 \(U_n\) 的次数 \(j\) 系数是 \(j\) 个不同倒数因子乘积之和，每一项最多有 \(\min(j,K)\) 个分母含 \(p\)，均只含一层。此时有
\[
 v_p([B:A])=r_p(m-K).
\]
事实上 \(R_m(a)_p\) 在 \(p\nmid a\) 时为各 \(t^j/p^{\lfloor j/p\rfloor}\) 的直和，由阶乘上界和指数相等可知。与 \(A_p\) 相乘时在次数 \(j\) 上可得的最大分母赋值为
\(\max_{0\le i\le j}\{\min(i,K)+\lfloor(j-i)/p\rfloor\}=\min(j,K)+\lfloor\max(0,j-K)/p\rfloor\)。
对 \(p\mid a\) 则扩格指数为 1。

这些结果计算有理性假设下的必要代价。尚缺从实际拉普拉斯比较推出额外代价小于此下界的估计。

