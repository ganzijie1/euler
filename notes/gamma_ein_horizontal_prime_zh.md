# 指数积分共同分母的大素数公式

记 C 为[两层问题](gamma_ein_horizontal_jet_zh.md)中最小正 \(Q(0)\)，即要求 \(Q,Qe^x,Qe^x\operatorname{Ein}(x)\) 在 N 阶以内整。令 \(p\) 为奇素数，\(a=\lfloor N/p\rfloor<p\)。则
\[
 v_p(C)=
 \begin{cases}
 0&a=0,\\
 2&a=1,\\
 \lfloor 2a/3\rfloor+1+O(1)&a\ge2.
 \end{cases}
\]
对每个固定 \(a\ge2\)，所有充分大的 p 上最后一行误差恰为零。以下给出精确例外规则。局部最小赋值可以单独计算，因为清去其他素数分母只要乘一个 p 进单位，有限截断的局部系数可由整数按任意精度逼近。

## 降阶

令 \(y=-x^p/p,\ A=e^{y-x}\)。由 Artin–Hasse 分解，A 及其逆到 \(p^2-1\) 次均 p 整。可以选 \(b\in\mathbb Z_p\)，使
\[
 B=e^y(b+\operatorname{Ein}(x)-p^{-1}\operatorname{Ein}(y))
\]
到 N 次也 p 整。事实上[递推](gamma_ein_dworkdirect_zh.md)化成 \(jB_j=-B_{j-p}-A_j\)（负下标取零）。规定 \(B_{ap}=0\)，在 p 的倍数上逆推至 \(B_0=b\)，其他剩余类正推即可。

于是由 \(e^x=A^{-1}e^y\) 和
\(e^x\operatorname{Ein}(x)=A^{-1}B-b e^x+p^{-1}e^x\operatorname{Ein}(y)\)，条件等价于 \(Q,Qe^y,p^{-1}Q e^y\operatorname{Ein}(y)\) p 整。只取 x 次数为 p 倍数的部分即可，常数项不变。写 \(Q=\sum_{i=0}^a c_i y^i\)，\(f(t)=\sum c_i t^{\underline i}\)。整性等价于
\[
 v_p(c_i)\ge i,\quad v_p(f(k))\ge k,\quad
 v_p(H_k f(k)-f'(k))\ge k+1\quad(0\le k\le a).
\]
这里 \(k!\) 为单位，\(i>k\) 对导数的贡献已经含 \(p^{k+1}\)。

## 模 p 的必要条件和提升

设 \(h=\min v_p(c_i)\le a\)。则 \(g=p^{-h}f\bmod p\) 非零，次数至多 h，在 \(h+1,\ldots,a\) 都有二重零点，且 \(g'(h)=H_h g(h)\)。写
\[
 D(t)=\prod_{k=h+1}^a(t-k)^2,\quad
 g=D u,\quad \deg u\le s=3h-2a,\quad
 u'(h)=R u(h),\quad R=H_h+2H_{a-h}.
\]
若 \(s<0\) 则不可能。若 \(s=0\)，要求 \(R=0\bmod p\)，可取 \(u=1\)。若 \(s=1\)，只有 \(u=1+R(t-h)\) 的倍数，其常数项非零需要 \(1-hR\ne0\bmod p\)。若 \(s\ge2\)，取 \(u=(t-h)^2\) 即可使常数项非零。此处 \(a>0\) 且可行 h 均正。

在可取非零常数项时，将上述 u 提升到 p 整系数，置 \(f=p^h D u\)，所有条件自动满足。若 s 为 1 而常数项被迫为零，则 \(v_p(f(0))\ge h+1\)，下一层可以达到。若 \(h=a+1\)，直接取常数 \(p^{a+1}\)。故从 \(h=\lceil2a/3\rceil\) 开始取首个可行且常数项非零的层，准确给出 \(v_p(C)\)。固定 a 时 R 为正有理数，而 \(hR>1\) 除非 \(h=a=1\)，得到开头的结论。

## 对数高度的线性项

记 \(C=C_N\)。有
\[
 \log C_N=\log(\lfloor2N/3\rfloor!)+cN+o(N),\qquad
 c=\frac32+\sum_{k=1}^{\infty}
 \left(\frac1{3k-1}-\frac1{3k-3/2}\right)
 \simeq1.28490813.
\]
对 \(p\le\sqrt N\)，用[两层问题](gamma_ein_horizontal_jet_zh.md)上下界，向下和向上取 3 的倍数，每个素数的赋值偏差为 \(O(\log_p N)\)，因为二项式的 p 赋值也满足该界。合计 \(o(N)\)。

对 \(p>\sqrt N\)，设 \(u=N/p,\ a=\lfloor u\rfloor\)。与基准阶乘的赋值差等于
\[
 D(u)=1+\mathbf 1_{1\le u<2}+\lfloor2a/3\rfloor-\lfloor2u/3\rfloor
 \quad(u\ge1),
\]
除掉每个固定 a 的有限个例外。先固定 M，只在 \(u\le M\) 上应用素数定理，得到加权差除以 N 的极限 \(\int_1^M D(u)\,du/u^2\)。余下素数的差一致有界，其总贡献除以 N 为 \(O(1/M)\)。用
\(\lfloor 2a/3\rfloor=\lfloor u/3\rfloor+\lfloor(u+1)/3\rfloor\)，两阶梯函数相减只留下区间 \([3k-3/2,3k-1)\) 上的负单位，得级数。

[整数格核验](check_gamma_ein_horizontal_jet.py)对 \(1\le N\le25\) 核验两层情形的全部奇素数 \(p\le N<p^2\)。其中 \(N=21,p=7\) 时 \(a=3,h=2,R=7/2\)，确实出现下降一层的例外。
