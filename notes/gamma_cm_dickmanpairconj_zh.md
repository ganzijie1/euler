# 复共轭消去一维缺额

以 [OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 所述结论为前提。取实数 x，令
\[
 B=\overline{\mathbb Q}(\ell:\exp\ell\in\overline{\mathbb Q}^{\times}).
\]
若 \(x\notin\mathbb Q\)，而代数数的对数 \(z_j\) 连同它们的共轭在有理数域上线性独立，则
\[
 \big(\exp(x z_j)\big)_j
 \quad\text{在 } B(x)\text{ 上代数独立。}
\]

取任意 k 个下标。将这 \(2k\) 个对数扩充成全部代数数对数空间的有理基，指数均为代数数，故由 Schanuel 全基代数独立。[素数幂矩阵](gamma_cm_dickmanpairgrid_zh.md) 的单行证明对该基照用，所得 \(2k\) 个指数的超越次数在 \(B(x)\) 上至少 \(2k-1\)。如果所选 k 个相关，底域在复共轭下稳定，所以共轭组也相关，总超越次数至多 \(2k-2\)，矛盾。

单行估计还可直接看出。令 V 为全部代数数对数的有理空间。若 \(xV\cap V\) 中有非零元，便有 \(x=A/C\)，其中 A 和 C 为基变量的非比例线性式。若 \(x=A'/C'\)，则 \(AC'=A'C\) 为多项式恒等式，故 \(C'\) 是 C 的有理倍数。此时至多损失一个有理线性维数，且 \(x\in B\)。若交为零，则无秩损失，加入 x 至多耗去一个超越次数。两种情形均得所需下界。

## 单个代数底数

取 \(z=\log 2+i\pi\)，其共轭与它有理线性独立。于是
\[
 \gamma\notin\mathbb Q\quad\Longleftrightarrow\quad
 2^\gamma e^{i\pi\gamma}\text{ 在 } B(\gamma)\text{ 上超越}.
\]
有理时它是代数数。在只要求对有理数域超越时，充分性无条件，必要性也可由四指数结论直接得到，取 \(1,\gamma\) 与 \(z,\bar z\) 两组参数。不能从共轭的两个指数相异推断它们有一个超越。

## 无限多个底数

可从每个分裂的有理素数上方取一个高斯素元 \(\rho_j\)。由高斯整数唯一分解，\(\log\rho_j,\overline{\log\rho_j}\) 全族有理线性独立，任意分支均可。因此若欧拉常数无理，全部 \(\rho_j^\gamma\) 在 \(B(\gamma)\) 上联合代数独立。给出这族中任一超越值，或给出联合超越次数的任意正下界，仍需额外输入。
