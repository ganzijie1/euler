# 实部等于 1 的下标

沿用[最小周期](gamma_rotated_periodic_zh.md)中的 \(a_n,T_n\)。假如 \(\gamma=c/d\) 既约，则对充分大的 \(n\)，
\[
 \Re a_n=1\quad\Longleftrightarrow\quad d\mid F_n,\qquad
 F_n=\Re T_n=\sum_{2j+1\le n}(-1)^{j+1}(n)_{\underline{2j+1}}.
\]
事实上 \(w_n\equiv-\gamma T_n\bmod\mathbb Z[i]\)，每个分量的绝对值至多 \(1/2\)，且
\(a_n=\gamma+i w_{n+1}-(n+1)w_n\)。
若 \(\Re w_n\ne0\)，其绝对值至少是 \(1/d\)，故实部最终不能等于 1。若为零，则实部是距离 \(\gamma\) 至多 \(1/2\) 的整数，必为 1。特别在 \(d\mid n\) 时 \(T_n\equiv-i,\ T_{n+1}\equiv-1-i\bmod d\)，所以
\[
 a_n=1+in(1-\gamma).
\]

## 密度上界

置 \(\rho(d)=d^{-1}\#\{0\le n<d:d\mid F_n\}\)。因 \(F_n\bmod d\) 的周期整除 \(d\)，这就是上述有理性假设下的自然密度。其满足
\[
 1/d\le \rho(d)\ll\frac{\log(2+\log d)}{\log(2d)},\qquad
 \rho(p)\ll p^{-1/3}\quad(p\text{ 为素数}).
\]

证明从递推 \(F_{n+2}=-(n+2)(1+(n+1)F_n)\) 出发。若 \(n,n+2h\) 都为模 \(d\) 的零点，则 \(n\) 是某个首系数为 \(\pm1\) 的 \(2h-1\) 次多项式的零点。这是将 \(F_n=0\) 代入递推 \(h\) 次得到的。对均匀的模 \(d\) 下标，记 \(Z\) 为 \(n,n+2,\ldots,n+2(H-1)\) 中零点个数，则
\[
 H^2\rho(d)^2\le \mathbb E Z^2\le H\rho(d)+H^2\max_{1\le h<H}r_h(d),
\]
其中 \(r_h\) 为对应多项式零点比例。对素数 \(p\)，取 \(H=\lfloor p^{1/3}\rfloor\)，用 \(r_h(p)\le 2H/p\) 得第二式。

对素数幂 \(q=p^e\)，首一的 \(l\) 次多项式模 \(q\) 的零点比例至多 \(l q^{-1/l}\)。将它在 \(\overline{\mathbb Q}_p\) 上分解，任一解与某根的距离至多为 \(q^{-1/l}\)，每个这样的球与整数的交至多占比例 \(p^{-\lceil e/l\rceil}\)。故对充分大的 \(q\) 取 \(H=\lfloor\log q/(10\log\log q)\rfloor\)，则 \(r_h(q)\le 2H q^{-1/(2H)}\ll H^{-2}\)，得到素数幂情形。

最后 \(\rho\) 由中国剩余定理为积性函数。对足够大的 \(q=p^e\) 可取同一常数 \(C\)，使 \(\rho(q)\le C\log\log q/\log q\)，且右端不超过 \(1/2\)。对数变量 \(u=\log q\) 充分大时，\(f(u)=C\log u/u\) 满足 \(f(u)f(v)\le f(u+v)\)，因为不妨令 \(u\le v\)，则 \(f(u)\le1/2\)，且 \(f(v)/2\le f(u+v)\)。其余有界的素数幂的乘积有界，故得一般估计。

若能证明 \(\#\{n\le X:\Re a_n=1\}=o(X)\)，就能排除全部固定分母。但 \(\rho(d)\) 随 \(d\) 变小不能用来证明实际下标的零密度。
