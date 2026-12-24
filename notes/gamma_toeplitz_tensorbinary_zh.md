# 加上二进制修正项后最后两个极小值的精确极限

取 \(k+1\) 为 \(p(p-1)\) 的倍数，\(x=A(k,3k+2)=a/B\) 为[双端取样](gamma_toeplitz_reciprocal_zh.md)的既约值。令 \(M=p^{v_p(x)}\)，\(u=M/B^2\)。令 \(r\) 为满足 \(\Delta=(2^r-1)u\le p^{-k^2}\) 的最大整数。于是
\[
 \Delta\asymp p^{-k^2},\qquad M=p^{3k^2+O_p(k)},\qquad |x-\gamma|=o(\Delta).
\]
考察有理向量
\[
 (1,x,x^2,u,2u,\ldots,2^{r-1}u)
\]
的整数关系格，按最大系数绝对值取逐次极小值。则
\[
 \frac{\lambda_{r+2}}{M}\longrightarrow\frac1{\gamma+\gamma^2},\qquad
 \Delta\,\lambda_{r+1}\longrightarrow
 \begin{cases}
 0&\gamma\notin\mathbb Q,\\
 \gamma/q&\gamma=a_0/q\text{ 既约}.
 \end{cases}
\]
这些新增坐标用于把余差表示为整数线性组合。原始多项式格中未证明能以相同成本产生这些坐标。

## 证明

前三个系数记为 \(c,b,h\)。余项可补齐当且仅当 \(M\mid c\)，因为清分母后 \(B\) 与 \(M\) 互素，\(M\mid a\)。在满足整除条件时，余项系数最大绝对值的最小值为
\[
 \left\lceil |c+bx+hx^2|/\Delta \right\rceil .
\]
事实上 \([0,2^r-1]\) 中每个整数可用一组二进制位表示，叠加并允许整体变号即得。前三个系数均为零的子格有 \(r-1\) 个独立的高度 2 的进位关系。

取 \(c=0\)，用 \((b,h)=(1,0),(0,1)\) 得两个独立方向，代价 \(O(1/\Delta)=o(M)\)。最后一个方向必须 \(c\ne0\)，故代价至少 \(M/(x+x^2+\Delta)\)。取 \(c=M\)，令 \(b=h\) 为 \(-M/(x+x^2)\) 的最近整数，修正成本 \(O(1/\Delta)\)，由 \(\gamma+\gamma^2<1\) 得第一式。

倒数第二个极小值只需在 \(c=0\) 内考虑。若 \(\gamma=a_0/q\)，两个独立方向至少有一组满足 \(|b+h\gamma|\ge1/q\)。因 \(|h|=O(1/\Delta)\)，以 \(x\) 替换 \(\gamma\) 只引入 \(o(1)\)。上界取固定两组解 \(qb+a_0h=0,1\)，第一组取非零解。若 \(\gamma\) 无理，则对任意 \(\epsilon>0\) 取相邻两个充分靠后的连分数收敛分数，给出两组固定独立向量使 \(|b+h\gamma|<\epsilon\)。令 \(k\to\infty\) 再令 \(\epsilon\to0\)，得第二式。
