# 四变量系数比的局部误差

沿用[四变量构造](gamma_quantum_5735_zh.md)的记号。以下计算给出
\[
 v_5(R_{5^h}-\beta_5)=3h+4\quad(h\ge3),\qquad
 v_7(R_{7^h}-\beta_7)=3h+2\quad(h\ge2).
\]

## 靠近素数幂左侧的卷积

令 \(H=h-1,\ n=p^h,\ 1\le j\le n,\ a=\lceil j/p\rceil,\ d=p^H-a,\ r=pa-j\)。记 \(V(m)=\langle D_0\rangle_m\)。有
\[
 v_p(V(n-j))\ge H-\lfloor\log_p(2a-1)\rfloor.
\]
当 \(j=q=35/p\) 时等号成立。

事实上剥离阶乘中 \(p\) 的倍数后，去掉单位因子，\(V(n-j)\) 是
\[
 \sum_{i=0}^d\binom di^2 F(i),\quad
 F(X)=\exp(f(X)-2X\log_p u)\prod_{b=1}^r(pX+b)^{-2},
\]
其中 \(f\) 见[精确半径证明](gamma_quantum_exactradius_zh.md)。展开成下降阶乘，\(F(X)=\sum_{t\ge0}c_t(X)_t\)，由第二类 Stirling 数为整数及该文 (3)，\(c_0\) 为单位，\(v_p(c_t)\ge\lceil wt+1/(p-1)\rceil\)，这里暂记 \(w=(p-2-1/(p-1))/p\)。Vandermonde 恒等式给出
\[
 \sum_i\binom di^2(i)_t=(d)_t\binom{2d-t}d.
\]
在 \(0\le t\le d\) 时，右边赋值至少为 \(H-\lfloor\log_p(2a+t-1)\rfloor\)。因为对 \(2a+t-1<p^s,\ s\le H\)，将 \(d,d-t\) 模 \(p^s\) 相加必进位。若 \(2a-1\) 恰为 \(p^s\) 的倍数，这一保守估计仍成立。

对 \(t\ge1\)，有
\[
 \lfloor\log_p(2a+t-1)\rfloor-\lfloor\log_p(2a-1)\rfloor
 \le\lceil\log_p(1+t)\rceil\le v_p(c_t).
\]
最后一步由 \(p\ge5,w\ge 11/20\) 得。若 \(j=q\)，则 \(a=2\) 或 1，\(t=0\) 的二项式系数赋值正好为 \(H\)，每一位均进位，最高位以上不再进位。对 \(t\ge1\)，有 \(\lfloor\log_p(2a+t-1)\rfloor<\lceil wt+1/(p-1)\rceil\)（\(t=1,2\) 直接检查，随后线性项增长更快）。故首项唯一达到最低赋值。

## 余项中唯一的最低项

写 \(j=qt,\ t=k+pl,\ k,l\ge0\)，对应 \(Z,w\) 的取项下标。令 \(\nu_5=-2,\nu_7=2\)，\(F_p(m)=v_p(m!)\)，\(L_p(m)=\lfloor\log_p m\rfloor\)，\(L_p(0)=-\infty\)。由 \(K=I(Z)S(w)-pS(Z)I(w)\) 得第 \(k,l\) 项的归一化赋值下界
\[
 b(k,l)=2(F_p(qt)-F_p(k)-F_p(l)+k+\nu_p l)
 +\min(-L_p(l),1-L_p(k)).
\]
乘二项式系数平方及 \(V(n-j)\)，赋值至少为
\[
 3h-1+b(k,l)-2v_p(t)-L_p(2\lceil qt/p\rceil-1).
\]
对 \(t=1\) 此式取等号，最后三项的和在 \(p=5,7\) 时分别为 5 和 3。对 \(2\le t\le11\)，逐个 \(t\) 取 \(0\le l\le t/p\) 的最小值依次为
\[
\begin{array}{c|rrrrrrrrrr}
 p=5&8&14&20&9&15&19&27&30&20&28\\
 p=7&7&11&13&16&20&11&15&19&25&27
\end{array}
\]
对 \(t\ge12\)，用 \(F_p(qt)\ge qt/p-1,\ F_p(k)+F_p(l)\le t/(p-1),\ L_p(t)\le t/(p-1)\)，以及 \(k+\nu_p l\ge \nu_p t/p\)，得 \(b(k,l)\ge 1.4t-2\)。扣除 \(2\log_5 t+\log_5(4t)\) 后仍大于 5。因此 \(D_0K\) 的最低项唯一。

还需排除 \(GD_1\) 的贡献。前文的 \(G\) 估计给出 \(v_p(\langle G\rangle_m)\ge m/6\)。对 \(m=pd+r,\ d=0\) 用赋值为整数且至少 1，对 \(d\ge1\) 代入直接检验。\(D_1\) 的相应下界也为 \(m/6\)。事实上 \(Z\) 的第 \(k\) 项由 \(F_p(qk)\ge F_p(k)\) 得赋值至少 \(2k\)。对 \(w\) 的第 \(l\) 项，用 \(F_p(35l)\ge ql\) 得赋值至少 \(2(q+\nu_p-1/(p-1))l\ge7l\)。故 \(GD_1\) 的归一化赋值至少 \(p^h/6\)，在所列范围内严格超过 \(3h+4\) 或 \(3h+2\)。又 \(24B_n\) 为单位，结论成立。

[相邻层模运算](verify_gamma_quantum_5735_mod.py)与[精确分数](verify_gamma_quantum_5735.py)可用于检查前几层。相邻层差的赋值在 \(h=1,2,3,4\) 处分别为 \(5,9,13,16\) 和 \(3,8,11,14\)。
