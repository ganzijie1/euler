# Anderson 级数换掉一次项的精确代价

采用[一次项笔记](gamma_anderson_zh.md)的记号，将素数写成 \(p\)。只用[Nakamura 综述第 5 页](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/2120-09.pdf#page=5)中的两条性质。级数 \(F_\sigma\in 1+tW[[t]]\) 整，且其对数在 \(T=\log(1+t)\) 的一次项 \(c_\sigma\) 满足
\((1-\phi)c_\sigma=\kappa_p(\sigma)\)。

固定 \(\sigma\in H\)，设 \(a=v_p(\kappa_p(\sigma))<\infty\)。保持对数的高次项不变，换一次系数为任意 \(r\in\mathbb Z_p\)，得到
\[
 F_r(t)=F_\sigma(t)(1+t)^{r-c_\sigma}.
\]
则截至次数 \(N\) 把全部系数乘成整元所需的最小非负 \(p\) 指数恰为
\[
 D_N=v_p\big(\lfloor N/p^a\rfloor !\big).
\]
其收敛半径为 \(p^{-1/(p^a(p-1))}\)。第一次出现分母恰在 \(p^{a+1}\) 次。若 \(\kappa_p(\sigma)=0\)，则任意上述替换均整。

## 证明

写 \(r-c_\sigma=z+p^au\)，其中 \(z\in\mathbb Z_p\)，\(u\bmod p\notin\mathbb F_p\)。这是因为 \(\theta-\phi\theta=1\) 的剩余类不属于素域。乘以 \(F_\sigma(1+t)^z\) 或其逆在截断整系数环上可逆，故保持每一级的 \(D_N\)。

对于二项式的第 \(n\) 项，分子中第 \(j\) 个因子 \(p^a u-j\) 的赋值为 \(\min(a,v_p(j))\)，其中 \(0\le j<n\)。逐层计数给出
\[
 v_p\binom{p^a u}{n}
 =\sum_{k=1}^a\lceil n/p^k\rceil-v_p(n!)
 =\sum_{k=1}^a{\bf1}_{p^k\nmid n}-v_p(\lfloor n/p^a\rfloor !).
\]
最小值在 \(n=p^a\lfloor N/p^a\rfloor\) 取得。由 Legendre 公式及收敛半径公式得结论。若允许 \(r\in\mathbb Q_p\setminus\mathbb Z_p\)，直接按因子计数得 \(D_N=v_p(N!)-Nv_p(r)\)，只会增加代价。

## 需要缩小多少 Galois 群

对 \(N\ge1\)，全部次数至 \(N\) 保持整恰需 \(\kappa_p(\sigma)\in p^{\lfloor\log_p N\rfloor}\mathbb Z_p\)。奇素数时 \(\kappa_p(H)=\mathbb Z_p\)，因为 \(p^{1/p}\) 生成的域非正规，不包含于分圆塔。闭子群模 \(p\) 非零便是全群。对 \(p=2\)，分圆塔包含 \(\sqrt 2\) 而不包含 \(2^{1/4}\)，故像为 \(2\mathbb Z_2\)。满足条件的最大子群在 \(H\) 中指数为
\[
 p^{\max(0,\lfloor\log_p N\rfloor-{\bf1}_{p=2})}.
\]

## 多变量张量

令 \(1+t_i=\prod_j(1+x_j)^{m_{ij}}\)，\(m_{ij}\in\mathbb Z_p\)，考虑同一 \(\sigma\) 的各 \(F_r(t_i)\) 的整数幂 \(e_i\) 之积。除掉整单位后为各变量单独的二项式之积，参数为 \(p^au\sum_i e_i m_{ij}\)。若 \(b=\min_j v_p(\sum_i e_i m_{ij})<\infty\)，总次数至 \(N\) 的代价为
\(v_p(\lfloor N/p^{a+b}\rfloor!)\)。下界由只留一个最小赋值变量得到，上界用多项式系数为整数及向下取整的超可加性。若全部和为零，一次项完全消去，包括复侧相同整数代换下对 \(-\gamma\) 的依赖。

这给出了直接将 étale 一次项改成有理数的限制。尚没有理由从实数 \(\gamma\in\mathbb Q\) 推出这个替换后的级数必须整。
