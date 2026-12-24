# 指数积分与参数导数的共同分母高度

固定 \(r\ge1\)，引入
\[
 F(x,z)=\sum_{n\ge0}\frac{x^n}{(1+z)\cdots(n+z)}.
\]
其常数层为 \(e^x\)，一次层为 \(-e^x\operatorname{Ein}(x)\)，由调和数的指数生成函数即得。要求 \(Q\in\mathbb Z[x]\)，\(Q(0)\ne0\)，且 \(QF\) 的 \(x^nz^j\) 系数在 \(0\le n\le N,\ 0\le j<r\) 全为整数。则
\[
 \min\log|Q(0)|=\frac r{r+1}N\log N+O_r(N).
\]
特别地，对指数项及指数积分项同时施加条件，主系数从 \(1/2\) 升到 \(2/3\)。

## 下界

可假定 \(N=(r+1)m\)，因为所求最小值随 N 单调不减。写 \(Q=\sum_{i=0}^N q_i x^i\)，
\(f(t)=\sum q_i t^{\underline i}\)，\(L=\operatorname{lcm}(1,\ldots,N)\)。则
\[
 [x^n]QF=\frac{\sum_{i\le n}q_i(n+z)^{\underline i}}{\prod_{k=1}^n(k+z)}.
\]
由系数整性，分子的第 j 个 Taylor 系数乘 \(L^j\) 后为 \(n!\) 的倍数。对 \(i>n\) 的下降阶乘，常数项为零，其他项的展开先取出 z，再从 \(n!(i-n-1)!\) 去掉至多 j 个非零因子，故同样成立。

令 \(g(t)=\sum_{i<rm} q_i t^{\underline i}\)。对于 \(rm<n\le N,\ i\ge rm,\ i\le n\)，常数项 \(n^{\underline i}\) 为 \((rm)!\) 的倍数，展开到 z 的 j 次最多除去 j 个因子。于是
\[
 (rm)!\mid L^j[z^j]g(n+z),\qquad j<r .
\]
在这 m 个节点以重数 r 作 Hermite 插值。设 \(\ell_n\) 为各节点的 Lagrange 基，\(\ell_n(0)\in\mathbb Z\)，因为对连续整数节点作整数点外推时插值权是两个带符号二项式的乘积。局部的 \(1/\ell_n(n+z)^r\) 在 k 次的系数乘 \(L^k\) 为整数。将 \(g(n+z)/\ell_n(n+z)^r\) 截至 \(r-1\) 次，代入 \(z=t-n\) 并乘 \(\ell_n(t)^r\)，对 n 求和即得 g，因次数小于 rm 且各节点展开都相同。代入 0 得
\[
 (rm)!\mid L^{r-1}g(0)=L^{r-1}Q(0).
\]

## 上界

取
\[
 f(t)=L^{r-1}\frac{(rm)!}{(m!)^r}
 \prod_{n=rm+1}^N(t-n)^r.
\]
换为下降阶乘基给出整系数 Q。在每个 \(0\le n\le rm\)，乘积在 n 处是 \((m!)^r\) 的倍数。展开第 j 层至多除去 j 个 1 至 N 的整数，故该层为 \(n!L^{r-1-j}\) 的倍数。在更高节点前 r 层为零。对 \(i>n\) 的尾项，注意每个 \(q_i\) 含 \(L^{r-1}\)，故扣除后仍有相同整除。再除以 \(\prod_{k=1}^n(k+z)\)，逆级数在 k 次只多出 \(L^k\) 和 \(n!\) 的分母，故满足全部要求。此时
\[
 |Q(0)|=L^{r-1}(rm)!\binom{N}{m}^r ,
\]
与下界相差至多指数因子。
