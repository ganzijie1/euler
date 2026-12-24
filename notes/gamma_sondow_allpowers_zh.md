# Sondow 对数权重的逐素数幂公式

记 \(C_n=\binom{2n}n\)，按[经典积分](gamma_sondow_classicalrank_zh.md)定义
\[
 a_{p^k}^*(n)=\sum_{p^k\mid n+j,\ 1\le j\le n}w_{n,j},\qquad
 a_p(n)=\sum_{k\ge1}a_{p^k}^*(n).
\]
这里 \(p\) 可取任意素数，包括二。定义
\[
 P=p^{k-1},\quad n=PL+b,\quad L=pl+h,\quad
 0\le b<P,\quad 0\le h<p,\quad w=v_p(L!).
\]
则 \(U_k=(C_n-p^k a_{p^k}^*(n))/p^{2w}\) 是 \(p\) 进整数，且
\[
 U_k\equiv C_b\left(\frac{L!}{p^w}\right)^2
 \frac{C_h}{h!^2}\,E_p(l)\pmod p,\quad
 E_p(l)=
 \begin{cases}
 \binom{2l+1+t}{t},&t=2l/(p-1)\in\mathbb Z,\\
 0,&\text{其余情形}.
 \end{cases}
\]

## 先按模 \(P\) 缩放

令 \(R(X)=n!^2/\prod_{i=0}^n(X-i)^2\)。按[剩余类求和](gamma_sondow_residueclass_zh.md)，\(C_n-p^k a_{p^k}^*\) 是对模 \(p^k\) 每个剩余类的局部二阶系数求和，各类中心取在 \([-n,p^k-1-n]\)。公式不要求下标小于 \(p^{2k}\)，因为这里只统计能被 \(p^k\) 整除的下标一次。

先取模 \(P\) 的代表 \(0\le r<P,\ r\le n\)。换元 \(X=r+PZ\)，使用 \(P^2R(r+PZ)\)，使带权留数在换元后不变。令 \(M=\lfloor(n-r)/P\rfloor\)，则
\[
 P^2 R(r+PZ)=\frac{V_r(Z)}{\prod_{i=0}^M(Z-i)^2},\quad
 V_r(Z)=\binom nr^2 M!^2
 \prod_{\substack{0\le i\le n\\i\not\equiv r\bmod P}}
 \left(1+\frac{PZ}{r-i}\right)^{-2}.
\]
常数由 \(Z=0\) 处二阶系数确定。每个乘积因子在闭单位圆盘上有整系数展开，模 \(p\) 恒为一。若 \(r\le b\)，\(M=L\)，所以 \(V_r/p^{2w}\) 整且模 \(p\) 等于
\(\binom br^2(L!/p^w)^2\)，这里用了 Lucas 同余。

若 \(r>b\)，则 \(M=L-1\) 且 \(L\ge1\)。从 \(n\) 中减去 \(r\) 要在第 \(k-1\) 位借位，并越过 \(L\) 的所有末尾零位，故 \(v_p\binom nr\ge1+v_p(L)\)。等价地，可用阶乘赋值公式在 \(P,pP,\ldots,p^{v_p(L)}P\) 各取一次贡献。因此 \(V_r/p^{2w}\) 整且模 \(p\) 为零。

每个父类内的模 \(p^k\) 子类，现在是 \(Z\) 的模 \(p\) 类。在子类中心 \(c\) 处，环域 \(p^{-1}<|Z-c|_p<1\) 中取二阶系数。与前篇一样，内侧极点贡献的高阶负幂系数趋于零且带有 \(p\) 因子，外侧因子在此圆盘上整。故先除以 \(p^{2w}\) 再取模是合法的。对 \(r\) 求和留下因子 \(\sum_{r=0}^b\binom br^2=C_b\)。

## 有限域的平移和

剩下的是 \(\prod_{i=0}^{L}(Z-i)^{-2}\) 在 \(\mathbb F_p\) 全部点的二阶系数之和。模 \(p\) 分解为
\[
 (Z^p-Z)^{-2l}f(Z),\qquad f(Z)=\prod_{i=0}^h (Z-i)^{-2}.
\]
把 \(f\) 作部分分式展开，一阶系数之和为零，二阶系数之和为 \(C_h/h!^2\)。由 \(Z^p-Z=\prod_{u\in\mathbb F_p}(Z-u)\) 取对数导数再求导，得
\[
 \sum_{u\in\mathbb F_p} f(Z+u)=\frac{C_h}{h!^2}(Z^p-Z)^{-2}.
\]
故所求即 \(C_h/h!^2\) 乘 \([Z^{-2}](Z^p-Z)^{-2l-2}\)，二项式展开得 \(E_p(l)\)，包括 \(p=2\)。

## 各层相加

取 \(p^s\le2n<p^{s+1}\)，设 \(s\ge1\)。有
\[
 (1+p+\cdots+p^{s-1})C_n-p^s a_p(n)
 =\sum_{k=1}^s p^{s-k+2v_p(\lfloor n/p^{k-1}\rfloor!)} U_k .
\]
令 \(l=\lfloor n/p^s\rfloor\)。末层的阶数至少 \(2l\)，此前各层即使不使用额外同余也至少为 \(2l+1\)。因此判定是否恰好 \(2l\) 只需检查末层。若 \(2l<p-1\)，当 \(l>0\) 时有 \(E_p(l)=0\)，当 \(l=0\) 时有 \(2h\ge p\)，所以两种情形均至少为 \(2l+1\)。若 \(2l=p-1\)，则最低位非零恰当 \(p\nmid C_b\)，因为此时 \(2h<p\) 且 \(E_p(l)\equiv1\)。

因此在 \([n,m]\) 内取整数权重消掉 \(\log p\)，令 \(s=\lfloor\log_p(2m)\rfloor\ge1\)。只要 \(p^s\le2n\)，所得质量就必被
\[
 p^{\min(2\lfloor n/p^s\rfloor+1,p-1)}
\]
整除。此处用到 \(1+p+\cdots+p^{s-1}\) 为单位。这个同余涵盖[经典积分整数格](verify_gamma_sondow_classicallattice.py)中观测到的部分小素数限制。

[逐层验证](verify_gamma_sondow_allpowers.py)在 \(1\le n\le500\) 上检查了全部 55264 组 \((n,p^k)\) 的归一化最低位，其中非零 267 组，并核验了合并后 46021 组 \((n,p)\) 的整除性。
