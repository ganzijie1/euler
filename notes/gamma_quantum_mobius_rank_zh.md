# 单位斜率的指数与加法群表示的最小维数

固定奇素数 \(p\)，取 \(\lambda\in\mathbb Z_p^\times\)。令 \(N\ge0\)，考虑连续群同态
\[
 \rho:(\mathbb Z_p,+)\longrightarrow {\rm GL}_d(\mathbb Q_p)
\]
及一个向量 \(v\) 和线性泛函 \(u\)，要求
\[
 u\rho^{(j)}(0)v=\lambda^j\quad(0\le j\le N).
\]
这表示一个矩阵系数与形式指数 \(e^{\lambda t}\) 在原点的前 \(N\) 阶导数及函数值相同。满足要求的最小维数恰为
\[
 \boxed{\min(N+1,p)} .
\]
若要求所有阶相同，最小维数为 \(p\)。

## 下界

记 \(M=\rho(1)\)。由连续性，足够大 \(h\) 时 \(M^{p^h}\) 落在 \(1+pM_d(\mathbb Z_p)\)。在 \(p^h\mathbb Z_p\) 上有
\[
 \rho(t)=\exp(tA),\qquad A=p^{-h}\log(M^{p^h}).
\]
该式先对 \(p^h\) 的非负整数倍成立，再用连续性。若 \(d\le N\)，将 \(A\) 的特征多项式 \(P\) 代入并取矩阵系数，Cayley–Hamilton 给出 \(P(\lambda)=0\)。

令 \(V=\ker(A-\lambda I)^d\)，维数 \(m>0\)。因 \(M\) 与 \(A\) 交换，\(V\) 在 \(M\) 下稳定。设 \(a=\det(M|_V)\)。有 \(a^{p^k}\to1\)，故 \(a\in1+p\mathbb Z_p\)。在足够小的邻域取行列式再取对数，得
\[
 p^h\log a=p^h\operatorname{tr}(A|_V)=p^h m\lambda.
\]
从而 \(p\mid m\)，尤其 \(d\ge p\)。这也说明每个有理 \(p\) 进单位特征值的代数重数均被 \(p\) 整除。

## 只要求模 p 匹配

上述最小维数对逐项模 \(p\) 匹配仍成立。更强地，若 \(d<p\) 且 \(uA^jv\in\mathbb Z_p\) 对 \(0\le j<d\) 成立，则所有 \(j\ge d\) 都有
\[
 uA^j v\in p^{\lfloor j/d\rfloor}\mathbb Z_p .
\]

确实，取紧群 \(\rho(\mathbb Z_p)\) 下稳定的格，可用标准格的所有像之和，因为紧性保证这整个和被某个固定的格包含。以此选基，\(X=M-I\) 满足 \(X^d\equiv0\bmod p\)，由 \(M^{p^h}\equiv I\bmod p\) 即得。取有限自由的交换代数 \(B=\mathbb Z_p[X,X^d/p]\subset M_d(\mathbb Z_p)\)。则
\[
 A=\log(I+X)=X\sum_{n\ge1}(-1)^{n+1}X^{n-1}/n\in XB.
\]
理由是 \(\lfloor(n-1)/d\rfloor\ge v_p(n)\)，且差趋于无穷。对数等于前述 \(A\) 可由收敛的对数幂公式得到。故 \(A^d\in pB\)，特征多项式模 \(p\) 为 \(T^d\)。用 Cayley–Hamilton 递推，每推进 \(d\) 阶至少多出一个 \(p\) 因子，得到所述估计。

## 上界

取 \(N+1\) 阶的上移幂零矩阵 \(T\)，令 \(\rho(t)=\exp(tT)\)，令 \(u\) 取首坐标，\(v=(1,\lambda,\ldots,\lambda^N)^t\)。得到指数的截断多项式。

另取 \(p\) 维基 \(e_0,\ldots,e_{p-1}\)，令 \(M e_i=e_{i+1}\) 对 \(i<p-1\) 成立，并取 \(M e_{p-1}=\exp(p\lambda)e_0\)。于是 \(M^p=\exp(p\lambda)I\)。当 \(t=r+ps\)，\(0\le r<p,\ s\in\mathbb Z_p\) 时，令
\[
 \rho(t)=M^r\exp(p\lambda s).
\]
进位公式保证群律。取第一个对角元，它在 \(p\mathbb Z_p\) 上恰为 \(\exp(\lambda t)\)，因而达到所有阶。

## 对局部比较的意义

若 \(\gamma=b\in\mathbb Q\)，则 \(b\ne0\)。[阶乘样本](gamma_quantum_mobius_unit_zh.md)所需分支值为 \(\lambda_p=(p-1)(\gamma_p-b)\)，其中 \(\gamma_p\in p\mathbb Z_p\)，故对几乎所有 \(p\)，\(\lambda_p\) 为单位。若能从该假设构造固定维数上界 \(D\) 的上述表示，使矩阵系数匹配到 \(D\) 阶，且适用于任一充分大的好素数 \(p>D\)，即得矛盾。

此附加条件尚未得到。单独的一阶信息始终有二维实现，甚至整个加法函数 \(\lambda_p t\) 都可由 \(\left(\begin{smallmatrix}1&\lambda_p t\\0&1\end{smallmatrix}\right)\) 的非对角元实现。张量乘法可构造任意有限阶的多项式，所需维数会随阶数增加。由此无法直接得到上段所需的统一上界。
