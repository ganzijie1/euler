# 截断 Ein 的有理取值格

令 \(L\ge2,\ D=\operatorname{lcm}(1,\ldots,L)\)，\(p\) 为不超过 \(L+1\) 的最大素数。取
\[
 E(X)=\sum_{i=1}^L(-1)^{i-1}X^i/(i\,i!).
\]
这是[负次矩公式](gamma_log_center_zh.md)在 \(b=L+1\) 的多项式。设整数 \(w_n\) 满足
\[
 \sum_{n=1}^{p^2} w_n=1,\qquad \sum_{n=1}^{p^2} w_n\log n=0 .
\]
对充分大 \(L\)，所有 \(\sum_n w_n E(n)\) 组成格 \(B_L^{-1}\mathbb Z\)，且
\[
 B_L\mid D L!,\qquad L!\mid D^2 B_L.
\]
其中 \([-1,1]\) 内的每个格点均可用 \(\sum |w_n|\le e^{O(L)}\) 实现。

## 格间距

写 \(E=\sum_{j=1}^L a_j\binom Xj\)。由[整数满射](gamma_log_grid_zh.md)，格由 \(a_1,\ldots,a_L\) 生成。因 \(a_L=(-1)^{L-1}/L\)，格包含 1，故有指定形式。显然 \(B_L\mid DL!\)。

写 \(\partial=d/dX,\ \theta=X\partial\)。截断多项式满足
\[
 (\partial+1)\theta E=1-(-X)^L/L!.
\]
整数值多项式的导数乘 \(D\) 仍为整数值，因为 \(\partial=\sum_{j=1}^L(-1)^{j-1}\Delta^j/j\)，其中 \(\Delta\) 为前向差分。因此对 \(B_L E\) 用上式，再代入 \(X=1\) 得 \(L!\mid D^2 B_L\)。
## 逐阶选取坐标

令 \(g_j\) 为 \(a_j,\ldots,a_L\) 生成的有理格的正生成元。对每个 \(1\le j<L\)，有
\[
 g_{j+1}/g_j\mid D^3 j(L-j).
\]
事实上 \((\theta-L)(\partial+1)\theta E=-L\)。该算子保持次数过滤，乘 \(D^3\) 后在二项式基上为整矩阵，第 \(j\) 个对角元为 \(D^3 j(j-L)\)。取第 \(j\) 个系数即得整除。

给定 \(|x|\le1,\ x\in g_1\mathbb Z\)，从 \(j=1\) 到 \(L-1\) 逐次选 \(m_j\)，使 \(x-\sum_{i\le j}m_i a_i\in g_{j+1}\mathbb Z\)。可取 \(0\le m_j<g_{j+1}/g_j\)，故都为 \(e^{O(L)}\) 以内。又 \(|a_i|\le 2^L e^L\)，由在整数点取差分可知。最后用 \(a_L=\pm1/L\) 补齐，\(m_L\) 也有指数高度。用[最小范围内的高度界](gamma_log_grid_height_zh.md)实现所有目标矩即可。

## 与无理性的距离

对任意固定分母 \(b\)，有 \(b\mid B_L\) 对充分大 \(L\) 成立，因为 \(v_q(L!)\) 线性增长，而 \(v_q(D)=O_q(\log L)\)。因此若 \(\gamma\) 为有理数，上述格会精确包含它。若 \(\gamma\) 无理，则每一阶都能选到满足
\[
 0<\left|B_L\left(\gamma-\sum w_n E(n)\right)\right|\le1/2
\]
的权重，且有前述指数高度界。故无穷多次出现这个严格不等式与无理性等价。小误差中的非零条件仍需独立论证。
## 分母的次主项

事实上
\[
 \log B_L=\log(L!)+L+o(L).
\]
对每个 \(p\le L\) 设 \(m=\lfloor L/p\rfloor,\ e=\lfloor\log_p L\rfloor\)。则 \(v_p(L!)=v_p((mp)!)\)。考察 \(u_j=v_p(j\,j!)\)。最大值 \(U\ge v_p(L!)+1\) 在 \(p\) 倍数上取到，因为非倍数处至多为 \(v_p(L!)\)。若 \(j=kp\) 取到最大值，则 \(m-k\le e-1\)，因阶乘赋值至少少了 \(m-k\)。

若 \(p>e\)，模 \(p\) 看 \(p^U E(X)\) 在单位上的取值，只剩上述最高项。将 \(X^{kp}\) 换为 \(X^k\)，提出 \(X\) 的最低幂，剩余非零多项式次数至多 \(e-1<p-1\)。所以有单位使值非零，给出精确等式
\[
 v_p(B_L)=\max_{1\le j\le L}v_p(j\,j!) .
\]
特别是 \(\sqrt L<p\le L\) 时，\(v_p(B_L)=v_p(L!)+1\) 对充分大 \(L\) 成立。其余素数由 \(L!\mid D^2 B_L,\ B_L\mid DL!\) 所致误差至多 \(O(\sqrt L\log L)\)。素数定理即给结果。
[整数核验](verify_gamma_log_ein_grid.py)检查了 2 至 100 阶的分母整除、逐阶比值及素数赋值。

