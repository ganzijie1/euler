# 有限代数扩张中的延拓障碍

设 \(L_b\) 为以零为中心、半径 \(b\) 的开圆盘上的亚纯函数域，以原点处的 Laurent 展开嵌入 \(\mathbb C_p((t))\)。沿用[亚纯半径](gamma_quantum_meromorphic_zh.md)中的 \(K,X,R(a)\)。下面推导
\[
 f\in K(X)\setminus K,\quad b>R(a)
 \quad\Longrightarrow\quad f\text{ 在 } L_b\text{ 上超越}.
\]

## 原点处可取的共轭

若 \(f\) 在 \(L_b\) 上代数，其各阶导数也在同一有限扩张内。由前文正规化子证明，所有 \(X_{ij}^2\) 均在 \(K\langle f\rangle\) 中。因此矩阵各项都在 \(L_b\) 上代数。将其所有共轭嵌入原点 Puiseux 域。特征零下导数在代数扩张上的延伸唯一，故全部共轭均满足[同一个四维方程](gamma_quantum_all_entries_zh.md)。

写 \(S=\Phi_{p,a_p}\)，另记 \(B\) 为常数矩阵取 \(E_{21}\) 的水平矩阵解。它的左下项为
\(J=I(\pi_p t)I(\pi_p t^p)\)。
原点 Puiseux 解空间恰为 \(\mathbb C_p S+\mathbb C_p B\)。事实上方程为 \(DY=M(t)Y\)，\(M(0)\) 幂零，非零解最低指数必须为 0。常数项属于二维核，所有更高项唯一确定。直接由基本解矩阵或行列式方程得
\(\det(cS+dB)=c^2/p\)。

## 秩一解不能在更大的圆盘上代数化

若 \(B\) 的各项在某个 \(L_b,\ b>1\) 上均代数，每个共轭都因行列式为零而为 \(B\) 的常数倍。取有限正规闭包，群在该线上通过有限阶特征作用。因此某个正整数 \(m\) 使 \(J^m\in L_b\)。

由[单位圆周的计算](gamma_quantum_all_entries_zh.md)，\(J=1+\pi_p^2 V\)，其中 \(V\) 系数整且约化非有理。则
\[
 W=\frac{J^m-1}{m\pi_p^2}
 \quad\text{满足}\quad \overline W=\overline V.
\]
因为二项展开中第 \(i\ge2\) 项的标量赋值至少为
\(2(i-1)/(p-1)-v_p(i)>0\)。即使 \(p\mid m\) 也成立。若 \(W\in L_b\)，可乘一个非零多项式清掉包含闭单位盘的稍大闭盘内所有极点，和非有理约化冲突。

## 任意斜率

若 \(a\ne a_p\)，将半径缩至 \(1<b'<\min(b,R(a_p))\)。此时 \(S\) 在 \(L_{b'}\) 内，而 \(X-S=(1-1/p)(a-a_p)B\)。于是 \(B\) 各项代数，矛盾。

若 \(a=a_p\)，则 \(X=S\)。各共轭因行列式固定而为 \(\pm S+dB\)。若有 \(d\ne0\)，仍推出 \(B\) 代数。否则 \(S_{21}^2\in L_b\)，与[亚纯半径](gamma_quantum_meromorphic_zh.md)冲突。结论成立。
