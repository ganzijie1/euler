# 经典 Sondow 权重的素数幂同余

记 \(C_n=\binom{2n}n\)，\(a_p(n)\) 为[经典积分](gamma_sondow_classicalrank_zh.md)中 \(\log p\) 的系数。对奇素数 \(p\) 满足 \(p\le2n<p^2\)，置 \(n=lp+h,\ 0\le h<p\)。则
\[
 v_p(C_n-p a_p(n))\ \ge\
 \begin{cases}
 2l+1,&2l<p-1,\\
 2l,&2l=p-1.
 \end{cases}
\]
第二种情形取得等号。约定 \(v_p(0)=+\infty\)。

## 按剩余类分组

取
\[
 R(X)=\frac{n!^2}{\prod_{i=0}^n(X-i)^2}
 =\sum_{i=0}^n\left(\frac{c_i}{(X-i)^2}+\frac{b_i}{X-i}\right),
 \quad c_i=\binom ni^2,\quad b_i=2c_i(H_{n-i}-H_i).
\]
由 \(\sum b_i=0\) 和权重的部分和公式，
\[
 a_p(n)=\sum_{i=0}^n b_i(\lfloor 2n/p\rfloor-\lfloor(n+i)/p\rfloor)
 =-\sum_i b_i\lfloor(n+i)/p\rfloor .
\]
令 \(r\) 遍历 \(-n,\ldots,p-1-n\)。每个 \(i\equiv r\bmod p\) 满足 \(i-r=p\lfloor(n+i)/p\rfloor\)。于是
\[
 C_n-pa_p(n)=\sum_r\sum_{i\equiv r\bmod p}
                 \operatorname{Res}_{X=i} (X-r)R(X).
\]

内和除以 \(n!^2\) 后是 \(p\) 进整数。事实上令 \(Z=X-r\)，对同类因子将 \((Z-(i-r))^{-2}\) 展为 \(Z^{-1}\) 的级数，异类因子展为 \(Z\) 的级数。取乘积中 \(Z^{-2}\) 系数就得到内和除以 \(n!^2\)。可在 \(p^{-1}<|Z|_p<1\) 的环域内用部分分式逐项核对。负次展开越往后含有越高的 \(p\) 次幂，故该系数整且可逐项约化。因 \(v_p(n!)=l\)，已得 \(2l\) 的下界。

## 再取一位

模 \(p\) 后，同类因子直接化为 \(Z^{-2}\)，故待求和是有理函数
\[
 (X^p-X)^{-2l} f(X),\qquad f(X)=\prod_{i=0}^h(X-i)^{-2}
\]
在 \(\mathbb F_p\) 每一点的 Laurent 展开中二阶极点系数之和。对 \(1\le2l\le p-1\)，在每点 \(X=r+Z\) 有
\[
 (X^p-X)^{-2l}=Z^{-2l}\left(1+O(Z^{p-1})\right).
\]
当 \(2l<p-1\) 时，因 \(f\) 的极点阶至多二，只需对所有 \(r\) 累加 \([Z^{2l-2}]f(r+Z)\)。把 \(f\) 分成一阶、二阶部分分式，每项在自身极点的非负次系数为零，在其余点求和只涉及
\(\sum_{x\ne0}x^{-(2l-1)}\) 与 \(\sum_{x\ne0}x^{-2l}\)，二者均为零。

当 \(2l=p-1\) 时，二阶部分分式 \(c/(X-i)^2\) 的常规贡献为 \(-(2l-1)c\)，来自展开 \(Z^{2l-2}\) 和 \(\sum_{x\ne0}x^{-(p-1)}=-1\)。另有 \(2lc\) 来自上式下一项 \(2l Z^{p-1}\) 乘本点的 \(c/Z^2\)。一阶部分分式贡献为零。所以总和为
\[
 \sum_{i=0}^h \frac{1}{i!^2(h-i)!^2}=\frac{\binom{2h}h}{h!^2}\ne0\pmod p ,
\]
末步用 \(2n<p^2\) 推出 \(2h<p\)。这证明等号。最后 \(l=0\) 时，总和直接等于上述二阶系数之和。若 \(2h\ge p\)，该数模 \(p\) 为零。若 \(2h<p\)，则 \(a_p(n)=0\) 且 \(C_n\) 是单位。

## 对连续组合的限制

若 \(2m<p^2\) 且 \(p\le2n\)，对所有 \(n\le j\le m\) 都有
\[
 C_j\equiv p a_p(j)\pmod {p^{\min(2\lfloor n/p\rfloor+1,p-1)}} .
\]
因而在 \([n,m]\) 上用整数权重消去 \(\log p\) 后，剩余质量必被此素数幂整除。可与[单位根筛](gamma_sondow_massbarrier_zh.md)给出的指数取最大值。推导中不需要假设 \(\gamma\) 有理。

[直接整除检验](verify_gamma_sondow_residueclass.py)覆盖 \(n\le500\) 的 42193 个合法数对，其中 41016 个恰达到下界。84 个边界例子均已额外核对最低非零位。
