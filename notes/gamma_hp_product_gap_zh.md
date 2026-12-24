# 将同时逼近乘积代回欧拉常数

用[乘积下界](gamma_hp_product_zh.md)中的符号。对固定有理数 \(0\le c\le1\) 取 \((b,a)\) 为 \((q_n,s_n)\) 除以两者最大公因数。因第一行是 \(\Lambda_n\) 的一个基向量，这个方向在格中的最小倍数恰好是 \((q_n,s_n)\)。于是 \(b F^2/C_n(a,b)=q_n\)。对应的归一化乘积为
\[
 Z_n(c)=\left(\frac{bF}{C_n}\right)^2|X_c-a/b|
       =\frac{q_n^2}{F^2}|X_c-s_n/q_n|.
\]
由 \(G=e(\operatorname{Ein}(1)-\gamma)\)、[相邻尾项公式](gamma_ein_hp_gap_zh.md)及[渐近式](gamma_hp_bracket_zh.md)，
\[
 Z_n(c)\sim
 \begin{cases}
  1/(2\sqrt n),& c=\gamma,\\
  |c-\gamma|e^{4\sqrt n}/(4\pi\sqrt n),& c\ne\gamma .
 \end{cases}
\]
事实上 \(q_n G-s_n=e(p_n-\gamma q_n+T_n(1))\)，且 \(T_n(1)=O(n^{-2})\)。所以 \(G-s_n/q_n\sim 2\pi e\, e^{-4\sqrt n}\)。

推导出的统一下界为 \(F^{-o(1)}\)。有理假设下的 \(1/(2\sqrt n)\) 仍符合这个下界。对每个固定有理候选，若能沿无穷多个下标证明 \(Z_n(c)\ge(1/2+\epsilon)/\sqrt n\)（允许 \(\epsilon>0\) 依赖候选），就足以排除该候选。这个条件只用该方向，尚未证明。
## 阈值的下一项

还可得到
\[
 Z_n(\gamma)=\frac{1}{2\sqrt n}\left(1-\frac{11}{32n}+O(n^{-2})\right).
\]
记 \(Q_n=q_n/n!,\ I_n=(q_nG-s_n)/n!\)，取 \(R_n^+=Q_{n+1}/Q_n,\ R_n^-=I_{n+1}/I_n\)。由正系数多项式和[积分表示](gamma_hp_square_moments_zh.md)，\(R_n^+>1,\ 0<R_n^-<1\)。两者都满足
\[
 R_n=2-\frac{n}{(n+1)R_{n-1}},\qquad
 Z_n(\gamma)=Q_n I_n=\frac1{(n+1)(R_n^+-R_n^-)}.
\]
第二式由相邻行列式为 \(F^2\) 得出。

令 \(p(t)=1+t+t^2/4-21t^3/32-21t^4/64\)。直接展开
\[
 (p(t)-2)(1+t^2)p(t/\sqrt{1-t^2})+1=O(t^6).
\]
故 \(p(\pm1/\sqrt n)\) 的递推残差为 \(O(n^{-3})\)。正号向前递推，与真实解作差时，误差乘数至多 \(1-c/\sqrt n\)，因为两个分母因子分别大于 1 和 \(1+c'/\sqrt n\)。从 \(\lfloor n/2\rfloor\) 起累加，得 \(R_n^+=p(1/\sqrt n)+O(n^{-5/2})\)。负号从 \(2n\) 向后使用 \(R_{j-1}=j/((j+1)(2-R_j))\)，以相同估计得 \(R_n^-=p(-1/\sqrt n)+O(n^{-5/2})\)。相减即得公式。

故仅要求 \(2\sqrt n\,Z_n(c)\ge1\) 在每个固定有理 \(c\in[0,1]\) 上无穷多次成立，就与欧拉常数无理等价。
