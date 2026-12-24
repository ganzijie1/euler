# 仅用有理数据的最小一范数判据

固定 \(s,a\in\mathbb Z\)。令 \(C_R(s,a)\) 是下标位于 \([R/4,1000R^{1.01}]\) 的整数序列 \(w\) 满足
\[
 \sum w_n=s,\qquad \sum w_n v_\ell(n)=0\quad(\ell\text{ 为素数}),\qquad
 \sum w_n(H_n-1/(2n))=a
\]
时的最小 \(\sum |w_n|\)。充分大时有
\[
 \boxed{\displaystyle \lim_{R\to\infty}\frac{C_R(s,a)}{R^2}
 =\frac32|s\gamma-a|.}
\]
若该极限为零，则[八次矩构造](gamma_cubic_power_zh.md)还给出 \(C_R\ll_{s,\epsilon} R^{1.99+\epsilon}\)。

## 下界

令 \(V(n)=\log n+\gamma-U(n)\)，其中 \(U(n)=H_n-1/(2n)\)。由 Binet 公式 \(0<V(n)<1/(12n^2)\)。正、负两种符号的系数质量各至多 \((\|w\|_1+|s|)/2\)。因此
\[
 |s\gamma-a|=\left|\sum w_n V(n)\right|
 \le \frac{16}{12R^2}\frac{\|w\|_1+|s|}{2}.
\]

## 上界

取 \(u=\lceil R/4\rceil\)，固定整数 \(k\ge2\)，令
\[
 v=(k-1)e_u-k e_{2^k u}+e_{2^{k^2}u}.
\]
其总和和对数投影均为零，\(\|v\|_1=2k\)，且
\[
 R^2 V(v)\longrightarrow \frac{16}{12}
  (k-1-k4^{-k}+4^{-k^2}).
\]
取[分组构造](gamma_cubic_blocks_zh.md)的初始向量 \(b\) 使 \(U(b)=s\gamma+O_s(R^{-2}\log R)\)。取最接近 \((U(b)-a)/V(v)\) 的整数 \(j\)。这是有理运算，因为 \(V(v)=-U(v)\)。于是 \(U(b+jv)-a=O_k(R^{-2})\)，分母整除 \(2L_{2^{k^2}R}\)。在尺度 \(R'=2^{k^2}R\) 上用分组取整，代价为 \(O_{s,k}(R^2/\log R)=o_k(R^2)\)。所有下标在固定 \(k\) 后对充分大的 \(R\) 均属允许区间。故极限上确界至多
\[
 \frac32\frac{k}{k-1-k4^{-k}+4^{-k^2}}|s\gamma-a|.
\]
令 \(k\) 趋于无穷即得。

## 剩下的非消失问题

要排除 \(\gamma\) 为有理数，需要对每个固定 \(s\ne0,a\)，独立证明上面整数问题的最小值在某无穷子列大于 \(R^{1.995}\)。单独证明某个构造得到的系数很大不能给出最小值下界。
