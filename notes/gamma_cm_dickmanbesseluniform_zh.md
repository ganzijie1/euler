# 变参数截断分母的一致下界

对每个固定 \(0\le\alpha<1/2\)，在正整数 \(1\le x\le m^\alpha\) 上一致有
\[
 \log\operatorname{den}(S_m(x)/I_m(x))\ \ge\
 \left(\frac{(1-2\alpha)(2-\alpha)}{4-2\alpha}-o(1)\right)m\log m
 =\left(\tfrac12-\alpha-o(1)\right)m\log m .
\]
此处只用[显式四行构造](gamma_cm_dickmanbesselmatrix_zh.md)，无需外部无理性度量。

## 系数与尾项

记 \(D=d!L=\exp(2N\log N+O(N))\)。在 \(|w|\le4N\) 上，\(Q_b(w),P_b(w)\) 都至多 \(e^{O(N)}\)。这是因为该圆盘上 \(\binom wj\) 至多 \(e^{O(N)}\)，P 的初始差分由前 d 阶的值作二项式变换而来。

对基 \(T_j,(w-j)T_j\) 作 Newton 展开，节点依次为 \(0,0,1,1,\ldots,N,N\)。由半径 \(4N\) 的围道差商公式，第 i 个系数（从 0 计）至多 \(e^{O(N)}N^{-i}\)。先应用于 \(Q_b\)，故矩阵中 \(c_j,e_j\) 至多 \(De^{O(N)}N^{-2j}\)。处理非调和部分时，需加回
\[
 \sum_j T_j(w)(c_j+e_j(w-j))\sum_{\ell<j}(w-\ell)^{-1}.
\]
该多项式在同一圆周上仍至多 \(De^{O(N)}\)，因为 \(|T_j|\le(5N)^{2j}\)。再用一次围道差商，给出 \(a_j,b_{1j}\) 同样的界。因此 \(1\le x\le N^2\) 时矩阵元的绝对值至多
\(B=\exp(2N\log N+O(N))\)。

对 \(n\ge4N\)，由二项式基展开，
\[
 |Q_b(n)H_n-P_b(n)|\le e^{O(N)}(n/(4N))^{d+1}.
\]
取 \(1\le x\le N\)，从 \(n=4N\) 起用 \((n!)^{-2}x^n\) 加权，上界项之比为 \(O(1/N)\)。故
\[
 \|M_N(x)V(x)\|_\infty\le
 E=\exp(-6N\log N+4N\log x+O(N)).
\]

## 整数行列式

令 \(p/q=S_m(x)/I_m(x)\) 既约，\(q>0\)。因 \(M_N(x)\) 可逆，可取三行与 \((-p,0,q,0)\) 构成非零整数行列式。将第一列替换为矩阵乘 V 后得到的列，行列式乘以 \(I(x)\ge1\)。展开这一列得
\[
 1\le C(B^3|qS-pI|+B^2 E q(1+H_m)).
\]
当 \(N=\lfloor\beta m\rfloor\)，固定 \(0<\beta<(2-\alpha)/6\)，有
\[
 |qS-pI|\le q\exp(-(2-\alpha)m\log m+O(m)).
\]
故
\[
 \log q\ge\big(\min(2-\alpha-6\beta,(2-4\alpha)\beta)-o(1)\big)m\log m.
\]
取 \(\beta=1/4\) 得结论。此范围尚未包括 \(x\asymp m^2\) 的贝塞尔逼近尺度。
