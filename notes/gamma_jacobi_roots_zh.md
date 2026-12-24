# 用连续的 Jacobi 权重精确消去指定节点

固定 \(N\ge J>d\)，在区间 \([s_0,N+1]\)，\(s_0=N+1-J\)，指定 \(d\) 个不同整数 \(\ell_1<\cdots<\ell_d\)。存在整数权重 \(w_{J-r}\ (0\le r\le d)\)，使对应的 \(x^{\ell_i-1}\) 系数同时为零，并且
\[
 \sum w_k=N^{\underline d},\qquad
 \sum |w_k|\le (3N)^d,\qquad (-1)^{J-d}R(y)>0\quad(0<y<1).
\]
下划线指下降阶乘，\(R\) 采用[整数变换](gamma_jacobi_log_zh.md)。

## 递推

令 \(t_i=\ell_i-s_0\)，开始取 \(u_0=1\)。第 \(i=1,\ldots,d\) 步，从旧向量的第 \(r\) 项向新向量的第 \(r,r+1\) 项分别累加
\[
 (r-t_i)u_r,\qquad (N-d+i+t_i-r)u_r .
\]
取最终 \(w_{J-r}=u_r\)。每步总和乘 \(N-d+i\)。由 \(r\le i-1\le t_i\)，第一乘数非正，第二乘数正，因此每步后第 \(r\) 项符号为 \((-1)^{i-r}\) 或该项为零。两乘数绝对值之和至多 \(3N\)。

## 节点公式

对 \(s=N+1-j,\ 0\le j\le J\)，记 \(X=N+J-j\)。第 \(J-r\) 列单项式系数为
\[
 (-1)^j\binom Nj\binom{X-r}{N}.
\]
相对于第 \(J\) 列，其比值为 \((X-N)^{\underline r}/X^{\underline r}\)。定义
\[
 B_{i,r}(x,n)=(x-n)^{\underline r}(x-r)^{\underline{i-r}}.
\]
有
\[
 B_{i,r}(x,n)=(x-r) B_{i-1,r}(x-1,n-1),\quad
 B_{i,r+1}(x,n)=(x-n-r) B_{i-1,r}(x-1,n-1).
\]
用递推的两个乘数相加，得到共同因子 \(n(x-n-t_i)\)，其中 \(n=N-d+i\)。归纳即得
\[
 \sum_{r=0}^d w_{J-r} B_{d,r}(X,N)
 =N^{\underline d}\prod_i(s-\ell_i).
\]
故在第 \(J\) 列上乘以 \(N^{\underline d}\prod_i(s-\ell_i)/X^{\underline d}\) 就得到目标系数。

## 消去大素数

固定 \(0<\delta<1/2,\ J=\lfloor\delta N\rfloor\)，指定区间中的所有素数。由素数定理，\(d\sim \delta N/\log N\)。大于 \((N+1)/2\) 的素数均不再贡献对数。记
\(\mathcal H(x)=-x\log x-(1-x)\log(1-x)\)。单项式的最大值给出
\[
 \|R\|_\infty\le\exp((\delta-\mathcal H(\delta)+o(1))N).
\]
此指数严格为负。因而存在严格保号、指数小、系数和非零的整数解消去全部大素数行。小素数行和调和投影整性仍待处理。

