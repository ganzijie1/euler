# 连续高层给出的一阶上同调类

取[余不变商计算](gamma_residue_coinvariants_zh.md)中的整格 \(L_{m,n}\)，\(m\ge2,\ N=n-m+1\)，令 \(G_n=(\mathbb Z/p^n)^\times\)，\(M_{m,n}=\operatorname{Hom}_{\mathbb Z_p}(L_{m,n},\mathbb Z_p)\)。群作用取对偶作用。则
\[
 H^1(G_n,M_{m,n})\simeq(\mathbb Z/p^N)^{m-1}.
\]
它含有一个由原核方向检测的典范类 \(\kappa_n\)，阶为 \(p^N\)。固定 \(m\) 后，按自然映射有 \(p\kappa_{n+1}=\kappa_n\)。

## 类的定义

对 \(R\in\mathbb Z_p[X]\)，定义
\[
 \eta_n([R])=R(1)/p^N\bmod\mathbb Z_p .
\]
因定义 \(L_{m,n}\) 的多项式在 1 的值为 \(p^N\)，此映射良定且 \(G_n\) 不变。用
\[
 0\to M_{m,n}\to M_{m,n}\otimes\mathbb Q_p
 \to\operatorname{Hom}(L_{m,n},\mathbb Q_p/\mathbb Z_p)\to0
\]
的连接同态，取 \(\kappa_n=\delta\eta_n\)。具体地，任取有理提升 \(u_n\)，则 \(\sigma\mapsto\sigma u_n-u_n\) 为所求整系数余循环。[带权迹公式](gamma_residue_recovery_zh.md)除以 \(p^N\) 就给出一个提升。

有限群在特征零向量空间上的正次上同调由平均消失。因此 \(H^1\) 恰是余不变商到 \(\mathbb Q_p/\mathbb Z_p\) 的同态模掉能提升到 \(\mathbb Q_p\) 的同态。有限生成模上，此商经限制到扭子模，典范等同于该扭子模的对偶。前文的计算给出所述同构。特别地 \([X]\) 的阶为 \(p^N\)，对偶配对给
\[
 \langle\kappa_n,[X]\rangle=p^{-N}\bmod\mathbb Z_p .
\]

## 层间相容

从 \(G_{n+1}\) 到 \(G_n\) 的商映射给出上同调膨胀，随后用 \(L_{m,n+1}\to L_{m,n}\) 的对偶映射变更系数。由连接同态自然性，这个映射在扭对偶中为预合成。等价地，按 \(e_j\) 的坐标写成从模 \(p^N\) 到模 \(p^{N+1}\) 的乘 \(p\) 嵌入。因此
\[
 \varinjlim_n H^1(G_n,M_{m,n})\simeq(\mathbb Q_p/\mathbb Z_p)^{m-1},
 \qquad T_p\!\left(\varinjlim_n H^1\right)\simeq\mathbb Z_p^{m-1}.
\]
在此 Tate 模中，\((\kappa_n)\) 对应所有坐标均为 1 的向量。\(m=2\) 时得到秩一的本原元。

这些类在每个有限层把系数改为 \(\mathbb Q_p\) 后都会消失。先取直极限再取 Tate 模给出了非零自由模。上述步骤本身没有产生一个带实周期比较同构的伽罗瓦表示。
