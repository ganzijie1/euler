# 二次幂下标调和数的有理逼近限制

以 [OpenAI 曲线周期整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 为前提，记实系数域为 \(K\)。若 \(\gamma\in K\)，则对每组固定 \(A,\delta>0\)，所有充分大的 \(M=2^m\) 及 \(1\le d\le M^A\) 都有
\[
 d\|dH_M\|>M^{-\delta}.
\]
特别是一个固定的 \(A,\delta\) 下无穷多次例外，就能推出 \(\gamma\notin K\)，从而推出无理性。若用 \(H_{2M}-H_M\) 代替 \(H_M\)，结论无需假设 \(\gamma\in K\)。

## 多项式因子

证明以下一般结论。设
\[
 F_M=a m+b+\sum_{i=1}^J c_i M^{-i}+O_J(M^{-J-1})
\]
对所有固定 \(J\) 成立，\(a,b,c_i\in K\)，且 \(a,b\) 至少一个无理。若 \(a=0\)，只需 \(b\) 无理。则上述结论适用于 \(F_M\)。

反设无穷多组 \(m,d,v\in\mathbb Z\) 满足 \(d|dF_M-v|\le M^{-\delta}\)。固定 \(J>2A+1\)，取 \(L>J\)，使用整数向量
\[
 d m^i M^j\quad(0\le i\le L+1,\ 0\le j\le L),\qquad
 v m^i M^j\quad(0\le i,j\le L).
\]
在 2 处取坐标形式。实端仅替换第二组中 \(j\ge J\) 的坐标，用
\[
 m^iM^j(v-d(am+b+\sum_{r=1}^J c_r M^{-r})).
\]
因第一组多了一行 \(i=L+1\)，每个替换都是固定的三角行变换。成对计算各处乘积后，\(j\ge J\) 的每对贡献至多 \(M^{-\min(1,\delta)+o(1)}\)，\(j<J\) 的每对至多 \(M^{2A+o(1)}\)，额外一行每项至多 \(M^{A+o(1)}\)。取充分大的固定 \(L\)，总乘积小于 \(M^{-1}\)，高度至多 \(M^{A+L+o(1)}\)。

故存在固定有理多项式 \(P,Q\)，不同时为零，使无穷多次有 \(dP(m,M)+vQ(m,M)=0\)。非零多项式在 \(M=2^m\) 上最终非零，故 \(Q\ne0\)。按 \(M\) 次数比较，\(v/d=am+b+o(1)\) 迫使两个多项式的 \(M\) 次数相同。两个首系数之比为 \(m\) 的有理函数，它在无穷远的多项式部分只有有理系数，不能等于 \(am+b\)。矛盾。

对 \(H_M\) 使用 Euler–Maclaurin 公式，取 \(a=\log2,b=\gamma\)。对 \(H_{2M}-H_M\) 取 \(a=0,b=\log2\)。

## 相隔较近的两层

固定 \(A,\delta>0\)，存在 \(c>0\)，使所有充分大的 \(m\)、\(1\le h\le cm\)、\(1\le d\le M^A\) 满足
\[
 d\|d(H_{2^{m+h}}-H_M)\|>M^{-\delta}.
\]
同样以整数子空间定理为前提，无需 \(\gamma\in K\)。

若不然可取反例子列 \(h=o(m)\)。有界的 \(h\) 可先取定，其后用前节论证。若 \(h\to\infty\)，写 \(R=2^h=M^{o(1)}\)。此时
\[
 F=H_{MR}-H_M=h\log2+\sum_{r=1}^J c_r(R^{-r}-1)M^{-r}+O_J(M^{-J-1}).
\]
取与前节同样的 \(J\)，向量由下列坐标组成。
\[
 d h^i R^a M^j\quad(0\le i\le L+1,\ 0\le a,j\le L),
 \qquad v h^i R^a M^j\quad(0\le i,a,j\le L).
\]
当 \(a,j\ge J\)，将第二类在无穷位替换为
\(h^i R^a M^j(v-d F_J)\)，其中 \(F_J\) 是上述有限和。高阶部分有 \((L+1)(L-J+1)^2\) 对，每对贡献至多 \(M^{-\min(1,\delta)+o(1)}\)。其余 \(O_J(L^2)\) 项在计入 2 处后每项至多 \(M^{2A+o(1)}\)。故充分大的固定 \(L\) 再次迫使 \(v/d\) 等于 \(h,R,M\) 的固定有理函数。不同单项式按 \(M,R,h\) 的次数依次比较，任意非零多项式渐近于唯一的最高单项式，因为 \(h\to\infty,\ h=o(m)\)。故 \(v/(dh)\) 若有非零有限极限，必为有理数，与极限 \(\log2\) 矛盾。

## 单层例外有多稀疏

对固定 \(A>0,\ \delta>2A\)，使
\[
 \exists\,1\le d\le2^{mA},\qquad d\|dH_{2^m}\|\le2^{-m\delta}
\]
的层数 \(m\le X\) 至多 \(O_{A,\delta}(\log X)\)，同样无需 \(\gamma\in K\)。若有两例外 \(m,m+h\)，且 \(h=o(m)\)，令分母分别为 \(d,e\)，可取公共分母 \(de\le M^{2A+o(1)}\)。于是
\[
 de\|de(H_{MR}-H_M)\|\le (e^2+d^2) M^{-\delta}
 \le M^{2A-\delta+o(1)}.
\]
与前节矛盾，故相邻例外层数至少按固定大于 1 的比率增长。
