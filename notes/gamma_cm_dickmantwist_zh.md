# 第二位同余能排除哪些变量变换

令 \(f(t)=t\exp(-\operatorname{Ein}(t))\)，\(g=f^{-1}\)。设 \(\psi,S\) 为有理系数形式级数，全部系数分母的素因子限于一个固定有限集，并且
\(\psi(0)=0,\ \psi'(0)=1,\ S(0)=1\)。定义
\[
 G=\psi\circ(f/S)^{\langle-1\rangle},\qquad A_n=[y^n]G.
\]
则对每个充分大素数 p，\(q\ge1,\ 1\le d<p\)，记 \(n=pq+d,\ T_q=(pq)!p^q\)，有
\[
 T_q A_n\equiv d^q\left(1+pq+\frac{3pq(q-1)}{4d}\right)A_d
 +p q d^{q-1}[y^d]D(\psi(g)) S(g)^d\log S(g)\pmod{p^2}.
\]
其中 \(D=y\,d/dy\)，最后的系数提取作用在整个乘积上。

特别地，若对每个固定 d 及无穷多个 p，G 满足[原第二位同余](gamma_cm_dickmansecond_zh.md)中 \(q=1\) 的等式，则 \(S=1\)。证明时设 \(S=1+s_j t^j+\cdots\)，取首个非零 \(s_j\)，则 \(d=j+1\) 处的修正系数恰为 \(s_j\)，不可能模无穷多个素数消失。

## 证明

写 \(U=\psi(g), V=S(g)\)。变换 \(y\mapsto y/V(y)\) 的反函数代入 U 即为 G。Lagrange 反演给出
\[
 n A_n=[y^n](DU)V^n.
\]
在[除幂变换](gamma_cm_dickmanjet_zh.md)下，模 \(p^2\) 有
\(\mathcal T(U)=U(Y),\ \mathcal T(V)=V(Y)\)。
因为 \(\psi,S\) 在 p 处系数整，直接按乘法代入即可。对每个固定下标只涉及有限项。又有
\(\mathcal T(DU)=(1+pX)(DU)(Y)\)。
取 \(y^d X^{[q]}\) 的系数，得到
\[
 n T_q A_n\equiv
 d^q\left(1+pq+\frac{3pq(q-1)}{4d}+\frac{pq}{d}\right)
 [y^d](DU)V^n .
\]
除以 n，利用 \(V^n\equiv V^d(1+pq\log V)\bmod(p^2,y^p)\) 及 d 阶的同一反演公式，结论成立。

## 有限代数变换的端点

再设 \(\psi\) 是代数级数，G 有正测度表示
\(nA_n=b^n-\int_0^b t^n d\eta(t)\)，其中 \(\eta\) 是在 b 无原子的概率测度。若满足上述第二位同余，则 \(b=\beta=e^\gamma\)。

事实上 \(G=\psi(g)\) 且
\[
 G(y)\sim-\log(1-by)\quad(y\uparrow1/b),
\]
因为 \(nA_n b^{-n}\to1\)，可直接逐项比较尾和。若 \(b>\beta\)，则 \(g\) 在 \(1/b\) 解析，故 G 满足系数在该点解析的非零多项式关系。若 \(b<\beta\)，用代数关系反过来得到 g 在 \(1/\beta\) 满足系数解析的非零多项式关系，因为 G 在此解析。这里可取 \(\psi\) 的二元多项式关系，代入非常数解析函数后至少有一个系数不恒零。两种情况均不可能，因为对数发散不能满足这种关系。将系数同时除以最低消失阶，再取该阶中最高的函数幂次，其余各项相对它都趋零。

这个结论限制了有限代数变换内的变形。它保留原端点，尚不能判断 \(\gamma\) 的有理性。
[直接反演核验](verify_gamma_cm_dickmantwist.py) 用三个不同的 S 核对了 1743 组公式。
