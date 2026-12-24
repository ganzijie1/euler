# 整数对数列在素数幂处的首项

取[整数对数列](gamma_cmf_primitive_zh.md)的第一坐标 \(u_0,v_0\)，令 \(N_i=c_i p^h\)，各 \(c_i\) 为固定正整数。置
\[
 T_{r,p}=\sum_{j\ge1}(-1)^{r(j-1)}\frac{j!}{j^r}\in\mathbb Q_p.
\]
则
\[
 \lim_{h\to\infty}p^{-rh}(u_0-1)=\Big(\prod c_i\Big)T_{r,p},\qquad
 \lim_{h\to\infty}p^{-(r-1)h}v_0
 =-\Big(\sum_i\prod_{l\ne i}c_l\Big)T_{r,p}.
\]

对固定 \(j\) 有 \(p^{-h}\binom{c_i p^h}{j}\to(-1)^{j-1}c_i/j\)，且赋值至少为 \(-v_p(j)\)，后者由提出 \(c_i p^h/j\) 得到。对 \(f_j(X)=X_{\underline j}\) 有 \(f'_j(0)=(-1)^{j-1}(j-1)!\)，在任意非负整数点 \(v_p(f'_j)\ge v_p(j!)-\lfloor\log_p j\rfloor\)，因
\[
 f'_j(X)=j!\sum_{i=1}^j\frac{(-1)^{i-1}}i\binom X{j-i}.
\]
因此在两列的显式求和中，缩放后各项的赋值都至少为 \(v_p(j!)-(r+1)\lfloor\log_p j\rfloor\)。对数导数中来自 \(j!H_j\) 的项还多出 \(p^h\)，逐项取极限即可。

若 \(p\nmid r\)，则 \(T_{r,p}\ne0\)。事实上固定 \(t=v_p(j)>0\)，项赋值的最小值仅在 \(j=p^t\) 处取得，等于
\[
 f(t)=(p^t-1)/(p-1)-rt.
\]
在 \(t=0\) 的项赋值非负。因 \(f(1)<0\)，且 \(f(t+1)-f(t)=p^t-r\)，当 \(r\) 不是 \(p\) 的幂时唯一最低项出现在 \(t=\lceil\log_p r\rceil\)。这也放宽了 \(p\nmid r\) 这一条件。

## 选取没有相消的坐标

对 \(0\le i\le r-2\)，令
\[
 T^{(i)}_{r,p}=\sum_{j\ge1}(-1)^{r(j-1)}j!j^{i-r}.
\]
在上式中将 \(u_0-1,v_0\) 分别换成 \(u_i-\mathbf1_{i=0},v_i-\mathbf1_{i=1}\)，右边的 \(T_{r,p}\) 换成 \(T^{(i)}_{r,p}\)，所得极限仍成立。额外的导数项 \(i j^{i-1}w_j(0)\) 在除以 \(p^{(r-1)h}\) 后趋零。

若 \(r\) 不是 \(p\) 的幂，取 \(i=0\)。若 \(r=p^a\)，取 \(i=1\)，这时 \(r-1\ge2\) 且不被 \(p\) 整除。两种选择均使 \(T^{(i)}_{r,p}\ne0\)。写 \(t=\lceil\log_p(r-i)\rceil\)，对充分大的 \(h\) 有
\[
 v_p(v_i-\mathbf1_{i=1})=(r-1)h+
 v_p\Big(\sum_j\prod_{l\ne j}c_l\Big)
 +\frac{p^t-1}{p-1}-(r-i)t.
\]
特别是 \(c_j=1,\ p>r\) 时第一坐标具有赋值 \((r-1)h+1-r\)。这个量级随 \(h\) 线性增长，仍远小于 \(p^h\) 个因子所带来的阶乘高度。

## 任意下标的首位同余

令所有参数等于 \(n=p^h u,\ p\nmid u,\ h\ge1,\ p>r\)。置 \(s=(r-1)(h-1)\)。有
\[
 (u_0-1)/p^{s+h}\equiv-u^r,\qquad
 v_0/p^s\equiv r u^{r-1}+\mathbf1_{h=1}(r-1)u^r\pmod p .
\]
为证明，令 \(t=\lfloor\log_p j\rfloor\)。第一个展开中第 \(j\) 项的赋值至少为 \(rh+v_p(j!)-rt\)。第二个展开中的分子导数项赋值至少为 \((r-1)h+v_p(j!)-rt\)，分母导数项用 \(v_p\binom nj\ge\max(0,h-t)\) 得到同一下界。由 \(p>r\)，二者最低下界仅在 \(j=p\) 处取得。此项满足
\[
 p!/p\equiv-1,\quad \binom np/p^{h-1}\equiv u,\quad
 \frac{w'_p(0)}{w_p(0)}=-r\sum_{i=0}^{p-1}\frac1{n-i}-(r-1)H_p .
\]
直接代入即可。[精确检验](verify_gamma_cmf_prime_limit.py)覆盖 398 组参数。
