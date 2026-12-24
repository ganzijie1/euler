# 用端点有理数估计 Gregory 余项

沿用[等距变换](gamma_cm_gregoryisometry_zh.md)。设消去对数且 \(H(t)\) 被 \((1-t)^r\) 整除，\(r\ge1\)。记
\[
 d_i=\sum_{j=0}^{N-1}\binom{N-j+i-1}i q_j,\qquad
 E_r=\sum_{i=0}^{r-1}d_i\frac{(N-1)!i!}{(N+i)!}.
\]
则有可用有理数验证的判据
\[
 \left|L\gamma+S_N-E_r\right|\le
 \frac{(N-1)!r!}{2(N+r)!}
 \left\|H(t)\left(\frac{t}{1-t}\right)^r\right\|_\infty .
\]
特别地 \(E_1=U(1)/N\)。

## 有限几何展开

写 \(B(x)=\int_0^1 H(t)w(t)/(1-xt)\,dt\)。由割线公式，
\[
 B(x)=x^{-N}\left(\sum_{j=0}^{N-1}q_jx^j-Q(x)\right).
\]
因 \(H=(1-t)^r H_0\) 等价于 \(X^r\mid C(X)\)，故 \(Q(x)=o((1-x)^r)\) 当 \(x\to1^-\)。对积分中分母按 \(1-x\) 展开，得到
\[
 B(x)=\sum_{i=0}^{r-1}d_i(1-x)^i+
 (-1)^r(1-x)^r\int_0^1 H(t)\left(\frac t{1-t}\right)^r
                  \frac{w(t)}{1-xt}\,dt.
\]
系数通过比较两个表达式确定。最后用 \(\int w(t)/(1-t)\,dt=1/2\)，乘 \(x^{N-1}\) 积分即得。

## 消去原截断和

记升阶乘 \((a)_r\)。逐项望远镜求和给
\[
 E_r=L\sum_{i=0}^{r-1}\frac1{N+i}
 +S_N-\sum_{j=1}^{N-1}\frac{q_j}{j}\frac{(N-j)_r}{(N)_r}.
\]
所以 \(L\gamma+S_N-E_r\) 也是另一个有理系数线性式。其中新系数比原系数更小，但有额外的分母。

## 加权平方平均

写 \(K_r=H(t)(t/(1-t))^r,\ d\nu=w(t)dt/(1-t)\)。由 Cauchy–Schwarz 及 \(\int d\nu=1/2\) 可将上述误差上界改进为
\[
 \frac{(N-1)!r!}{(N+r)!}\left(\frac12\int K_r^2\,d\nu\right)^{1/2}.
\]
平方后全部是有理运算。令 \(\mu_i=\int t^i d\nu\)，则 \(\mu_0=1/2,\ \mu_{i+1}=\mu_i+[z^{i+2}](z/(-\log(1-z)))\)，由割线积分得到。

[四组核验](verify_gamma_gregoryendpointexp.py)的 \(r=1\) 时，\(|E_r|\) 与新误差上界的比值在 \(N=100,120,144,168\) 依次约为 105.88、126.46、15.63、28.36。前 3 阶的比值均大于 1，故只用有理数就可决定各线性式符号。

