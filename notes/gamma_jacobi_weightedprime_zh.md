# 按次数加权后的调和投影与有限域满秩

沿用[素数阶相邻组合](gamma_jacobi_primeframe_zh.md)，令 \(D=x\,d/dx,\ Q_s=DW_s/p\)，\(J=p+1-s,\ h=\lfloor p/5\rfloor\)。单项系数都是整数，因为 \(W_s\) 的所有系数被 \(p\) 整除。则
\[
 S(Q_s)=(p-1)J+p+1\equiv s,\qquad
 A(Q_s)\equiv s H_{s-1}+1/J\bmod p.
\]
新对数行的公因子分别取 \(1,p,p^2\)，对应 \(\ell\le p-h,\ p-h<\ell<p,\ \ell=p\)。除后模 \(p\) 的公式是
\[
 \ell\le p-h:\ s v_\ell(s),\qquad
 \ell>p-h:\ u_\ell/(\ell-s),\quad u_\ell=\begin{cases}\ell&\ell<p,\\1&\ell=p.\end{cases}
\]
事实上在旧的节点 \(n\) 上乘以 \((n-1)/p\)，模 \(p\) 只有 \(n=s\) 对单项系数有贡献。调和行还要计入 \(n=p+1\) 处的分母 \(p\)，这给出 \(1/J\)。质量公式来自 \(P_j'(1)=p(j+1)\)。

## 加入总和后仍独立

对充分大素数，除过的对数行和 \(1,S(Q_s),A(Q_s)\) 模 \(p\) 全体独立。若有关系，按小素数的系数定义完全加性函数 \(f\)，则在 \(h+1\le s\le p-h\) 有
\[
 f(s)=b H_{s-1}+R(s),\qquad
 R(s)=a+c/s+b/(s(1-s))+\sum_{\ell>p-h}\frac{c_\ell}{s(\ell-s)} .
\]
取 \(s,2s,s+1,2s+2\) 同在区间的点，令 \(V(X)=R(2X)-R(X)\)。由 \(f(2s)-f(s)=f(2)\) 得
\[
 V(X+1)-V(X)=\frac b{2X(2X+1)}.
\]
清分母后次数为 \(O(\pi(p))\)，故恒等式成立。在 \(\mathbb F_p\) 取从 \(-\lfloor p/4\rfloor\) 到 \(\lfloor p/4\rfloor\) 的连续点，对两边在这些点的留数求和。左侧望远镜相消，因 \(V\) 的极点都在有符号代表绝对值至多 \(h\) 或至少 \((p-h)/2\) 的区域，边界两项均零。右侧只计入原点，给出 \(b/2\)，故 \(b=0\)。

此时 \(R(2X)-R(X)=f(2)\)，同样由点数得恒等式。由一阶证明中的翻倍论证得 \(R\) 为常数，所有极点系数均为零。以二的幂及小素数的二的幂倍数取值，得其余系数全消失。

## 高度问题

由单项展开或二项求和，
\[
 DP_j=(p-j)P_j+(p+1)\sum_{i<j}P_i.
\]
故当 \(\sum z_s=0\) 时，\(\sum z_sQ_s\) 的低于 \(h\) 的阶全相消，所有 Jacobi 系数绝对值至多 \(O(p^2\max|z_s|)\)。若精确消去对数，则
\[
 |S\gamma-A|\ll p\max|z_s|/\binom ph .
\]
模满秩推出可用整数 \(z_s\) 同时达到 \(\sum z_s=0,\ L=0,\ A\in\mathbb Z,\ p\mid S,\ p\nmid A\)，方法是先解局部有理方程再清与 \(p\) 互素的分母。若无穷多次还能令 \(\max|z_s|\le e^{0.49p}\)，则 \(\gamma\) 无理。这里仍未控制清分母后的高度。[精确检验](verify_gamma_jacobi_weightedprime.py)核对 \(31\le p<200\) 全部素数的系数与秩。

## 合并加权与原列的精确格

改以 \(J\) 标记列。把 \(W_J=(p+1-J)e_J+(J-1)e_{J-1}\) 临时延伸至 \(1\le J\le p-h\)。直接代入 \(DP_j\) 得
\[
 Q_J=(1-J/p)W_J+\sum_{i<J}W_i.
\]
只用 \(I=[h+1,p-h]\) 内的 \(Q_J\)，并令其整数系数 \(t_J\) 的和为零，所有 \(i\le h\) 的尾项即消失。再加 \(I\) 内 \(W_J\) 的任意整数线性组合。所得格恰为
\[
 \left\{\frac1p\sum_{J\in I} v_J W_J:
 v\in\mathbb Z^I,\quad \sum_{J\in I} v_J/J\equiv0\bmod p\right\}.
\]
确实，\(v_J\equiv-Jt_J\bmod p\)。反过来取 \(t_J\equiv-v_J/J\)，先在 \([0,p-1]\) 中取代表，再把总和除以 \(p\) 所得的整数个位置分别减 \(p\)。于是和为零，\(|t_J|\le p\)，余下各 \(W_J\) 系数绝对值至多 \(\|v\|_\infty/p+p^2+p\)。

所以若 \(v\) 已在消对数且调和投影为整数的原格中，新格内的 \(p\mid S,\ p\nmid A\) 等价于
\[
 \sum v_J\equiv0\bmod p,\qquad A(v)\in p\mathbb Z\setminus p^2\mathbb Z .
\]
这把检验延伸到模 \(p^2\)。若所有低于某高度的原格向量都满足 \(p\mid A(v)\)，仍可在同一高度内测试这个条件。若附加的和为零同余使 \(A(v)\) 也全部被 \(p^2\) 整除，便不能用此步得出结论。
