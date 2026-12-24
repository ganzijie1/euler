# 零参数下的整数距离与双向判据

取 \(h=0\)，定义整数与正积分
\[
 Q_J=J!L_J(-1)=\sum_{j=0}^J\binom Jj^2j!,\qquad
 I_J=J!\int_1^\infty e^{-t}(1-1/t)^J\,\frac{dt}{t}.
\]
其中 \(L_J\) 为 Laguerre 多项式。设 \(\|x\|_{\mathbb Z}\) 表示到最近整数的距离。置
\[
 \beta_J=2H_JQ_J-I_J+\frac1{(J+1)^2}.
\]
则 \(\gamma\) 有理等价于下列条件
\[
 \sup_{J\ge1}\ \max_{1\le k\le J^2}\
 \min_{m\in\mathbb Z_{>0}}
 \max\{m,J^{1/4}\|mk\beta_J\|_{\mathbb Z}\}<\infty .
\]

## 与格的关系

当 \(h=0\) 时，[等价范数](gamma_quantum_metric_zh.md)里的 \(s=J,\ c=1\)。两列对应的函数满足 \(\theta^2 y=x(J-\theta)y\)，因此在 1 处
\(r_2-Jr_0-r_1\) 的前两坐标均为零。由[整数格基](gamma_quantum_exactbasis_zh.md)的本原性，这个组合在原始整格内正是 \((0,0,\pm1)\)。因此用 \(r_0,r_1,r_2-Jr_0-r_1\) 作基，按首坐标 u 将末列改变 \(\alpha u\) 后，等价范数为
\[
 \max\{J^{-1/4}|a|,J^{1/4}|b|,
        |c_0+\alpha(aQ_J+bQ_J^*)|\}
\]
其中 \(a,b,c_0\) 是整数，\(Q_J^*\) 为第一阶导数行的首坐标。充分大的 J 时最短向量有 \(b=0\)，因为 \((0,0,1)\) 可取，而有 \(b\ne0\) 时范数至少为 \(J^{1/4}\)。因此上面的整数距离问题对应 \(\alpha Q_J=k\beta_J\)，另允许竖直向量给出截断值 \(J^{1/4}\)，不影响一致有界性。

## 误差的首项

由[格基积分公式](gamma_quantum_balancedbasis_zh.md)有 \(J! e^{-1}(p(1)-eGq(1))=-I_J\)，且
\(J!t(1)\equiv2H_JQ_J\bmod\mathbb Z\)。零点余项 L 的首项为负，后续项交错，由该文的阶乘比公式得
\[
 0\le J!L(1)+\frac1{(J+1)^2}
 \le\frac1{(J+1)^2(J+2)^2}.
\]
所以
\[
 \|\beta_J-Q_J\gamma\|_{\mathbb Z}
 \le ((J+1)(J+2))^{-2}.
\]
若 \(\gamma\) 有理，取 m 等于分母即可。

## 从整数距离恢复有理性

反设上面的上确界不超过整数 B。令 \(D=\operatorname{lcm}(1,\ldots,B)\)。对 \(1\le k\le J^2\)，有
\(\|kD\beta_J\|_{\mathbb Z}\le DB J^{-1/4}\)。
当右边小于 \(1/4\)，所有居中代表恰为第一个代表的 k 倍。事实上相邻代表之差与第一项同余，且两者相差不足 1。因此
\[
 \|D\gamma Q_J\|_{\mathbb Z}=O_B(J^{-9/4}).
\]
记居中代表为 \(\epsilon_J\)。由 Laguerre 递推
\[
 Q_{J+1}=2(J+1)Q_J-J^2Q_{J-1}
\]
可知对应的 \(\epsilon_{J+1}-2(J+1)\epsilon_J+J^2\epsilon_{J-1}\) 为整数且趋于零，故最终为零。反向解出 \(\epsilon_{J-1}\)，有
\[
 |\epsilon_{J-1}|\le (2J+3)J^{-2}\sup_{i\ge J}|\epsilon_i|.
\]
在充分远的尾部取上确界得尾部恒零。于是 \(D Q_J\gamma\) 为整数，结论得证。

该判据仍需独立证明左端无界。它把极限问题写为只涉及正积分、有理数与有限整数距离的检验。

## 两个距离只需一次尺度

置 \(P_J=Q_{J+1}-(J+1)Q_J,\ \delta_J=\beta_{J+1}-(J+1)\beta_J\)。则对每个固定正整数 d，若 \(d\gamma\notin\mathbb Z\)，必有
\[
 \limsup_J J\max\{\|d\beta_J\|_{\mathbb Z},\|d\delta_J\|_{\mathbb Z}\}\ge1.
\]
若 \(d\gamma\in\mathbb Z\) 则该极限为零。由前面误差界可把两项替换成 \(d\gamma Q_J,d\gamma P_J\) 的距离。整数对满足
\[
 Q_{J+1}=(J+1)Q_J+P_J,\qquad
 P_{J+1}=Q_{J+1}+(J+1)P_J .
\]
假若上极限小于 1，充分大的 J 时其居中代表满足相同的递推，因为移项后每式都是绝对值小于 1 的整数。反向递推的矩阵范数为 \(O(1/J)\)，故居中代表最终为零，再用下节的互素性即得结论。

### 一次积分的两个分量

置 \(d\mu_J(t)=J!e^{-t}(1-1/t)^J\,dt/t\) 在 \(1<t<\infty\)。直接由定义及 \(Q_{J+1}\equiv1\bmod(J+1)\)，有
\[
 \begin{pmatrix}\beta_J\\ \delta_J\end{pmatrix}
 \equiv 2H_J\begin{pmatrix}Q_J\\P_J\end{pmatrix}
 +\int_1^\infty\begin{pmatrix}-1\\ (J+1)/t\end{pmatrix}d\mu_J(t)
 +\begin{pmatrix}1/(J+1)^2\\1/(J+1)+1/(J+2)^2\end{pmatrix}
 \pmod{\mathbb Z^2}.
\]
第二分量中的积分来自 \(I_{J+1}=(J+1)\int (1-1/t)d\mu_J\)。[区间核验](verify_gamma_quantum_orbit.py)以 \(I_0=E_1(1), I_1=2I_0-e^{-1}\) 为初值，由与 \(Q_J\) 相同的二阶递推检查了 180 项正余量。

## 单个距离的分界

对任一固定正整数 d，若 \(d\gamma\) 为整数，必有 \(J^2\|d\beta_J\|_{\mathbb Z}\to0\)。否则
\[
 \limsup_{J\to\infty}J^2\|d\beta_J\|_{\mathbb Z}\ge1.
\]
假设上极限严格小于 1，前述递推的整数余项绝对值最终严格小于 1，故 \(d\gamma Q_J\) 最终全为整数。相邻 \(Q_J\) 互素，因为 \(Q_J\equiv1\bmod J\)，递推给出 \(\gcd(Q_{J+1},Q_J)=\gcd(Q_J,Q_{J-1})\)。这就迫使 \(d\gamma\) 是整数。
