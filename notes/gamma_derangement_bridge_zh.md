# 从三条辅助关系到二项式加权的欧拉常数逼近

对整数 \(n,k\ge0\) 令
\[
 w_j=\binom nj^2j!\binom{k+j}j,\quad
 c_j=2H_{n-j}+H_{k+j}-2H_j,\quad
 B_{n,k}=\sum_{j=0}^n w_j,\quad A_{n,k}=\sum_{j=0}^n w_jc_j.
\]
记 \(U_n=A_{n,0}-\gamma B_{n,0}\)。取[显式辅助行](gamma_derangement_explicit_zh.md)在 1 处的值 \((h,u,v)\)，未经清分母。设 \(n=a+m,\ k=2m+s-1\)，则
\[
 \boxed{uU_a-a^2v U_{a-1}-h-v
 =\frac{(-1)^{m+k}(a!)^2k!}{(n!)^2m!}(A_{n,k}-\gamma B_{n,k}).}
\]
等号两边关于 \(\gamma\) 的两个系数分别相同。[精确分数核验](verify_gamma_derangement_bridge.py)通过 315 组。

## 证明

置 \(M_a(x)=(a!)^2\Gamma(x-a)^2/\Gamma(x+1)\)。记 \(p_i,q_i\) 为辅助行第二、三分量的系数。把基展开中的变量换成 \(-x\)，由 Gamma 递推即得
\[
 \sum_{i=0}^m(p_i-(x+i)q_i)M_a(x+i)
 =\frac{(-1)^{m+k}(a!)^2 k!}{(n!)^2m!}M_n(x+m)\binom{x+m+k}k.
\]
在 \(x=-m,\ldots,a\) 取留数求和，右边由[多项式留数公式](gamma_ein_hp_mellin_zh.md)得所求。左边令 \(y=x+i\)，当 \(0\le y\le a\)，\(M_a\) 留数和为 \(U_a\)。由
\(y M_a(y)=a^2 M_{a-1}(y-1)\)
可知 \(yM_a\) 的留数和为 \(a^2U_{a-1}+1\)，其中 1 来自 \(y=0\)。余下的 \(y=-r<0\) 贡献
\[
 \sum_{i+r\le m,\ r\ge1}(p_i+r q_i)
 \frac{(-1)^{r-1}(r-1)!(a!)^2}{((a+r)!)^2}=-h
\]
正是截断定义。整个等式只涉及有限个留数。

## 误差规模

固定 \(C>0\)，在 \(0\le k\le Cn\) 一致有
\[
 \log(A_{n,k}/B_{n,k}-\gamma)=-4n/\sqrt{n+k}+O_C(\log n).
\]
这里对充分大的 \(n\) 取实对数。令 \(D=n!\binom{n+k}k,\ d=n/\sqrt{n+k}\)。把 \(j=n-l\) 代入，得
\[
 B_{n,k}/D=\sum_{l=0}^n\frac{(n^{\underline l})^2}{(n+k)^{\underline l}(l!)^2}.
\]
下降阶乘之比至多 \(d^{2l}\)，求和至多 \(e^{2d}\)。单取 \(l=\lfloor d\rfloor\)，用 Stirling 公式得下界 \(e^{2d-O_C(\log n)}\)。

按上升阶乘展开二项式，[实积分公式](gamma_ein_hp_mellin_zh.md)给出 \((A_{n,k}-\gamma B_{n,k})/D\) 的积分部分
\[
 \int_1^\infty e^{-x}(1-1/x)^n
 \sum_{l=0}^k\frac{k^{\underline l}}{(n+k)^{\underline l}}\frac{x^l}{l!}\frac{dx}x .
\]
负整数留数除以 \(D\) 后的绝对值和至多 \(D^{-1}\sum_{r\ge1}2^r/r!\)，因 \(|\binom{k-r}k|\le2^r\)。写 \(\rho=k/(n+k)\)。和式至多 \(e^{\rho x}\)，由 \((1-\rho)x+n/x\ge2d\) 在 \(x\le n^2\) 得上界，余尾指数小。下界只取 \(x\in[\sqrt{n+k},\sqrt{n+k}+1]\) 和 \(l=\lfloor\rho x\rfloor\) 一项。此时 \(l^2/k=O_C(1)\)（\(k=0\) 直接取常数项），故该项至少 \(e^{\rho x-O_C(\log n)}\)，且 \(n\log(1-1/x)=-n/x+O_C(1)\)。积分对数为 \(-2d+O_C(\log n)\)，合并即得。
