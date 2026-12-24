# 素数阶上全部对数行与两个输出的模秩

令 \(p\) 为充分大的素数，\(h=\lfloor p/5\rfloor\)，在 \(h+1\le s\le p-h\) 上令 \(J=p+1-s\)。使用[同质量平移](gamma_jacobi_newton_zh.md)的 \(P(X)=X,d=1,N=p\)，得
\[
 W_s=s e_J+(J-1)e_{J-1},\quad
 S=p,\quad A=pH_p+pH_{J-1}+s/J\equiv 1/J\bmod p.
\]
这里 \(e_j\) 为 Jacobi 阶坐标。将每个素数 \(\ell\le p\) 的对数系数行除以
\[
 d_\ell=\begin{cases}p&\ell\le p-h,\\p^2&p-h<\ell<p,\\p^3&\ell=p.\end{cases}
\]
所得行均为整数。它们和 \(S/p,A\) 在 \(\mathbb F_p\) 上一起线性无关。

## 计算

单项系数在 \(s\le n\le p+1\) 为
\[
 c_{n-1}=(-1)^{p+1-n}\binom p{n-1}\binom{p-1+n-s}{p-1}n .
\]
对 \(1\le t<p\)，有 \(\binom{p-1+t}{p-1}/p\equiv1/t\)。对 \(2\le n\le p\)，带符号的第一因子除以 \(p\) 后为 \(1/(n-1)\bmod p\)。因此除过的行模 \(p\) 为
\[
 B_\ell(s)=
 \begin{cases}
 (v_\ell(p+1)-s v_\ell(s))/J & \ell\le p-h,\\
 u_\ell/((\ell-1)(\ell-s)) & \ell>p-h,
 \end{cases}
\quad u_\ell=\begin{cases}\ell&\ell<p,\\1&\ell=p.\end{cases}
\]
大素数只在单一节点出现，且不能整除偶数 \(p+1\)。

## 独立性

若有线性关系，将小素数的系数写成完全加性函数 \(f\) 的素数值，大素数处令 \(f=0\)。乘 \(J\) 并整理得
\[
 f(s)=R(s)=\frac{f(p+1)+a(1-s)+b}{s}
 +\frac{1-s}{s}\sum_{\ell>p-h}\frac{b_\ell}{\ell-s}.
\]
区间内 \(s,2s\) 同时出现的 \(s\) 有 \((1/5+o(1))p\) 个。故 \(R(2X)-R(X)=f(2)\) 为有理函数恒等式，因为清分母后次数为 \(O(\pi(p))=o(p)\)。在无穷远取值得 \(f(2)=0\)。非零极点只能是 \(-r\)，其中 \(1\le r<h\)。若有此极点，反复翻倍到首次 \(r'\ge h\)，此时 \(r'<2h<p\)，与极点集合矛盾。故所有 \(\ell<p\) 的大素数系数消失。零点处极点至多二阶，因 \(2,4\ne1\bmod p\)，其主部也为零。二阶项首先给出 \(b_p=0\)，故 \(R\) 为常数。

区间中包含二的幂，故常数为零。每个不超过 \(p-h\) 的素数乘适当二的幂均可落入区间，故 \(f=0\)，最后 \(a=b=0\)。

[整数检验](verify_gamma_jacobi_primeframe.py)逐项核对了 \(31\le p<300\) 中全部素数的系数和秩。

## 整数化与大小

由模满秩，任选一组模可逆的主列，解方程并清与 \(p\) 互素的分母，可实现消对数且 \(A\) 整数，并使 \((S/p,A)\) 在模 \(p\) 下满射。这个结论对全格成立。用 Cramer 公式得到的系数对数大小上界为 \(O(p^2/\log p)\)。

若对无穷多个 \(p\) 存在整数 \(z_s\)，满足
\[
 \sum_s z_s B_\ell^{\rm exact}(s)=0\ \ (\ell\le p),\quad
 A(z)\in\mathbb Z,\quad p\nmid A(z),\qquad
 \max|z_s|\le e^{0.49p},
\]
其中 \(B_\ell^{\rm exact}\) 为除过的整数行，则欧拉常数无理。因为 \(\mathcal H(1/5)>0.50\)，[积分界](gamma_jacobi_log_zh.md)给出 \(|S(z)\gamma-A(z)|\to0\)。若 \(\gamma=a/b\)，则最终 \(bA=aS\)，又 \(p\mid S\)，故 \(p\mid A\)，矛盾。模秩尚未保证这些解的高度。
