# 局部对数分支如何影响斜率比较

固定奇素数 \(p\)，考虑全部有理正数 \(c\)，其中 \(h=p^k,\ k\ge1,\ s=(h-1)/(p-1),\ u=p^s c\) 满足 \(u\equiv\pm1\bmod p\)。取[匹配公式](gamma_quantum_scale_matching_zh.md)的两种斜率
\[
 b_{h,c}=z+\frac{2\log c}{h-1},\qquad
 B_{h,c}=a_p+\frac{2\log_p u}{h-1},
 \qquad z=-2\gamma .
\]
对 \(L\in\mathbb Q_p\)，记 \(\ell_L(v)=\log_p(vp^{-v_p(v)})+v_p(v)L\)，即 \(\ell_L(p)=L\)。

假设 \(z\in\mathbb Q\)。使得全部等式
\[
 z+\frac{2\ell_L(c)}{h-1}=B_{h,c}
\]
成立的分支恰为
\[
 L=(p-1)(z-a_p)/2 .
\]
这是代入 \(v_p(c)=-s\) 直接得到的。因此允许自由选择各处对数分支时，任何有理候选 \(z\) 都可匹配全部上述斜率。若使用[对数代数独立性](gamma_quantum_slope_rank_zh.md)，这个赋值甚至给出了实数环
\(\mathbb Q[\log r:r\in\mathbb Q_{>0}]\)
到 \(\mathbb Q_p\) 的环同态，因为该环在素数的对数上为多项式环。这里没有断言此映射在整个实数域上存在，亦未断言保留解析极限。

然而对固定 \(z\ne0\) 的全部充分大奇素数，\(a_p\in p\mathbb Z_p\) 且 \(z\in\mathbb Z_p^\times\)，故这个唯一分支满足
\(L\equiv-z/2\bmod p\)。
若能从实端有理性独立推出在无穷多个奇素数处存在上述比较且 \(L\in p\mathbb Z_p\)，就足以排除有理性。仅由对数单位群上的局部解析性无法推出这一模 \(p\) 条件，因为所有 \(\ell_L\) 在单位群上的限制相同。

[OpenAI 的周期比较论文](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)在导言说明其张量算术几何估计如何用于带极化的整变差及滤过。上述 Bessel 方程在无穷远有不规则奇点。要用该文机制，还需要说明为什么快速衰减路径给出的标记要求这个局部整性条件。
