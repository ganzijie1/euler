# 三次衰减与整数方向

采用[贝塞尔基](gamma_bessel_basis_zh.md)中的记号。令
\[
 u_n=U_n+(J/I)D_n,\qquad v_n=V_n+D_n/I,
 \quad a=f(1/4),\quad h=g(1/4)/a,\quad
 \mu=(\theta f)(1/4)/a,\qquad \Delta=\log 2+h-H/I.
\]
则 \(u_n>0\) 且
\[
 u_n\sim\frac{a^2}{2In},\qquad
 \frac{v_n}{Iu_n}
 =-2\Delta+\frac{1+2\mu}{8a^2(n+1/2)^2}+o(n^{-2}).
\]
因此在两种尾部同余下，\(k_n-yD_n=o(n^{-3})\) 的实数 \(y\) 恰为整数。

## 正权表达式

令 \(T(F)=\sum_{r>n}F(r)/((r-1)!)^2\)，这里仅作用在 \(F=\Phi_n,z\Phi_n\) 上。由[正整数处的留数](gamma_bessel_basis_zh.md)，
\[
 IA_z+JA_1=B+T.
\]
事实上两种留数线性组合中 \(F'\) 的系数为零，\(F\) 的系数用 \(I(I-2K)+2HJ=1\) 得到。于是
\[
 Iu_n=[B,T],\qquad Iv_n=[A_1,T].
\]
记 \(q_r=\Phi_n(r)/((r-1)!)^2\)，取 \(p_0=1\)。则
\[
 [B,T]=\sum_{0\le k\le n,\ r>n}p_kq_r(r+k)>0,
\]
\[
 [C,T]=\sum_{k,r}p_kq_r
 \left[2(H_k-H_{n+k}-H_{n-k})(r+k)-1\right].
\]
由 \(A_1=IC+2HB+E_1\)，且 \([E_1,T]=O(\log(2n)/(P^2n^3))\)，只需展开 \([C,T]/[B,T]\)。

## 中心化的二阶展开

令 \(N=n+1/2,\ k=n-i,\ r=n+1+j,\ w_i=4^{-i}/(i!)^2\)。以
\(p_n=P,\ q_{n+1}=1/(4N^2P)\) 归一化，有
\[
 \frac{p_{n-i}}P=w_i\left(1+\frac{b(i)}N+\frac{c(i)}{N^2}+\cdots\right),
 \qquad 4N^2Pq_{n+1+j}=w_j\left(1-\frac{b(j)}N+\frac{c(j)}{N^2}+\cdots\right),
\]
\[
 b(i)=-i(i-1)/2,\qquad c(i)=b(i)^2/2-i(i-1)(2i+1)/8 .
\]
这是将第一组的乘积因子
\(((1-(l+1/2)/N)/(1-(l+1)/(2N)))^2\)
对 \(0\le l<i\) 展开所得，另一组改变 \(N\) 的符号。对 \(i,j\le\log N\) 各余项一致为 \(O(N^{-3}(1+\log N)^{10})\)。区间外使用未展开的阶乘界 \(1/(i!)^2,1/(j!)^2\)，即使乘上调和数及固定次数多项式，尾部仍为任意固定负幂以下。这些界也给出 \([B,T]\sim a^2/(2N)\)。

令 \(i,j\) 独立，各自以概率 \(w_i/a\) 取值。乘上 \((r+k)/(2N)\) 后，两权重的修正因子为 \(1+W_1/N+W_2/N^2\)，其中
\[
 W_1=(j^2-i^2)/2,\qquad
 W_2=c(i)+c(j)-b(i)b(j)+(j-i)(b(i)-b(j))/2.
\]
调和数的展开为
\[
 2(H_k-H_{n+k}-H_{n-k})
 =-2(\log2+H_i)+(1/2-i)/N+(1/8+i/4-3i^2/4)/N^2+\cdots .
\]
分子额外的 \(-1\) 项在比值中贡献 \(-1/(2N)+o(N^{-2})\)，因为 \(\mathbb E W_1=0\) 且 \(\mathbb E(b(i)-b(j))=0\)。

## 计算系数

记 \(\nu=\mathbb E[(H_i-h)i]\)。由 \(i^2 w_i=w_{i-1}/4\)，对任意多项式 \(P_0\) 有
\[
 \mathbb E[(H_i-h)i^2P_0(i)]
 =\tfrac14\mathbb E[(H_i-h)P_0(i+1)]+\mathbb E[iP_0(i)].
\]
特别地，一阶修正为
\(-2\mathbb E[(H_i-h)W_1]-\mu=0\)。二阶项可用
\[
 W_2=(i^4+j^4)/8-(i^3+j^3)/4-i^2j^2/4+ij/4+(i+j)/8
\]
算得
\[
 \mathbb E[(H_i-h)W_2]=-1/32+\nu(\mu/4+1/8),
 \quad\mathbb E[(1/2-i)W_1]=1/8.
\]
因此二阶项为
\[
 -2\mathbb E[(H_i-h)W_2]+\frac18+\frac18+\frac\mu4-\frac3{16}
 =\frac{(1+2\mu)(1-2\nu)}8.
\]
前文的恒等式 \(f^2-2f\theta g+2g\theta f=1\) 在 \(1/4\) 处给出 \(1-2\nu=1/a^2\)。这证明了所述渐近式。

由精确格结论，有理数 \(\alpha,\beta,\delta\) 使 \(k_n=\alpha D_n+\beta U_n+\delta V_n\) 最终成立。若误差为 \(o(n^{-3})\)，则 \(\beta u_n+\delta v_n=o(n^{-3})\)。先比较首项得 \(\beta-2I\Delta\delta=0\)，再由严格正的二阶系数得 \(\delta=0\)，故 \(\beta=0\)，剩下 \(\alpha\in\mathbb Z\)。

## 应用于欧拉常数

写 \(E=K_0(2)/I_0(2)\)，用原始分子 \(B_n\) 定义
\[
 e_n=2D_n(R(1)-L_n(1)),\qquad
 Z_n(b)=2bD_n(E-2H_n)-b e_n.
\]
这些量可通过贝塞尔函数及级数计算。由 \(R(1)=\gamma+E\) 和 \(2L_n(1)=4H_n+B_n/D_n\) 得
\[
 Z_n(b)=bB_n-2b\gamma D_n .
\]
故 \(\gamma\) 有理当且仅当对某个正整数 \(b\)，存在满足两种尾部同余的整数 \(Y_n\)，使 \(Y_n-Z_n(b)=o(n^{-3})\)。充分性应用上面的整数结论到 \(k_n=bB_n-Y_n\)。必要性取 \(b\gamma\in\mathbb Z\) 即可。尚未排除这种 \(b\)。
