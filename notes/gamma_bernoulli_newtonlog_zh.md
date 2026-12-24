# 在负平方节点上插值对数

令 \(n> M+1,\ f_n=H_n-1/(2n)\)。写
\[
 L_m(n)=\sum_{j=1}^m(-1)^j\binom{2m}{m+j}
 \log(1-j^2/n^2),\qquad B_m^*=\frac1{2m(2m+1)\binom{2m}m}.
\]
则
\[
 0<(-1)^M\left[\gamma+\log n-f_n-\sum_{m=1}^M B_m^*L_m(n)\right]
 <B_{M+1}^*|L_{M+1}(n)|.
\]
令 \(M=\lfloor n/2\rfloor,\ D=2\operatorname{lcm}(1,\ldots,2M+1)\)。方括号乘 \(D\) 后，\(\gamma\)、常数项和各个素数对数的系数都是整数，严格非零的余项绝对值至多
\[
 \exp\!\left[-(\tfrac32\log3-1+o(1))n\right].
\]
尚有 \(\log(n-j),\log(n+j),\log n\) 产生的对数项。

## 插值与符号

在 \(0,-1,\ldots,-M^2\)（只取负平方）上对 \(\log(1+t/n^2)\) 作 Newton 插值。第 \(m\) 个项为 \(L_m(n)C_m(t)\)，其中 \(C_m\) 见[导数积分](gamma_bernoulli_derivative_zh.md)，这是由各点差的乘积公式得到的。也可对
\[
 \log(1+t/n^2)=\int_{n^2}^\infty(1/u-1/(t+u))\,du
\]
逐项插值。截断后的余项是
\[
 (-1)^M\int_{n^2}^\infty
 \frac{\prod_{j=0}^M(t+j^2)}{(t+u)\prod_{j=0}^M(u-j^2)}\,du .
\]
对 \(t>0\)，分子中的 \(t\) 与 \(t+u\) 配成递增函数，其余因子也递增。因此求导后仍有严格符号。积分权重 \(w(t)\) 为正，且 \(\int w(t)/(n^2+t)\,dt=\gamma+\log n-f_n\)，故两次相邻截断夹住目标值。

## 分母与指数

对每个素数幂 \(r\)，\(\lfloor(2m+1)/r\rfloor-2\lfloor m/r\rfloor\) 为零或一。当 \(r\mid 2m\) 时该差为零，唯一的例外是 \(r=2^{v_2(2m)}\)。故 \(2m(2m+1)\binom{2m}m\mid D\) 对 \(m\le M\) 成立。又 \(2M+1\ge n\)，足以清掉 \(f_n\) 的分母。

对 \(m=M+1\)，由积分的第 \(m\) 个差商
\[
 |L_m(n)|=\frac{(2m)!}{2}\int_{n^2}^\infty
 \frac{du}{\prod_{j=0}^m(u-j^2)}
 \le \frac{(2m)!}{2m\prod_{j=1}^m(n^2-j^2)}.
\]
这里用 \(u-j^2\ge(u/n^2)(n^2-j^2)\)。代入 \(\prod_{j=1}^m(n^2-j^2)=(n+m)!/(n(n-m-1)!)\) 和 Stirling 公式，得所述上界。

[区间检验](verify_gamma_bernoulli_newtonlog.py)对 \(n=10,20,40,80,160,320\) 的各次截断核对符号及公分母。检验中正系数为 \((-1)^{m-1}L_m(n)\)，初稿遗漏的交替符号已修正。
