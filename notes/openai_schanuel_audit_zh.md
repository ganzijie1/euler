# OpenAI Schanuel 预印本的逻辑审计

公开仓库中的文件把下列命题称为 Differential independence：
\[
 \dim_{\mathbb C}\operatorname{span}
 \{\,dz-d(e^z)/e^z:\ z\in\mathbb C\,\}
 =\operatorname{rk}_{\mathbb Q}z .
\]

## 这个命题已经蕴含 Schanuel

令
\[
 K=\mathbb Q(z_1,\ldots,z_m,e^{z_1},\ldots,e^{z_m}).
\]
所有 \(w(z_j)=dz_j-d(e^{z_j})/e^{z_j}\) 都属于
\(\Omega^1_{\mathbb C/\mathbb Q}\) 中由 \(dK\) 张成的空间。该空间维数等于
\[
 \operatorname{trdeg}_{\mathbb Q}K.
\]
如果 Differential independence 成立，那么这个维数至少是
\(\operatorname{rk}_{\mathbb Q}z\)，所以立刻得到 Schanuel 不等式。

因此，预印本中从 Differential independence 推出 Schanuel 的部分是正确的，但没有降低问题难度。真正困难全部集中在 Differential independence。

## 所谓局部子群命题没有被证明

文中把核心命题写成存在代数子群 \(H\)，其单位元附近的芽包含在 \(\Phi(W)\) 中，并且有一个使某个端点变化的切向量。后面的“证明”从该命题开始，并用留数反推出矛盾。

这只是
\[
 \text{局部解析像包含代数子群}
\]
这一核心断言的后果。如何从任意指数图像的代数关系得到该子群，仍然是未证明的步骤。文中把它指向后文的 arithmetic estimates 和 jet estimates，但这些估计至多控制一个候选代数群的有限阶截面，不能自动给出整个群芽包含关系。

## 另外两个逻辑问题

1. 文中在代数簇 \(V\) 上直接说“\(V\) 在该点光滑”。由定义，\(V\) 是所有代数关系的 Zariski 闭包，原点可以是奇异点。必须先证明取到光滑点或处理 Zariski 切空间的奇异情形，文中没有这一证明。

2. 文中将 \(\log(Y_j/e^{z_j})\) 的局部解析分支用于 \(V\) 的隐函数论证，但局部解析图像的维数结论依赖前面未证明的微分独立性。这个步骤不能反过来证明该独立性。

所以该预印本不能作为 Schanuel 的已证证明，也不能直接给欧拉常数无理性提供新定理。它与当前笔记中的结论相同，都是把最后的算术—解析比较压缩成一个尚未证明的桥接命题。

## Lean 文件的表面形式不能替代数学证明

对应的 Lean 文件大量使用形如 \`Structure.of_estimates\`、\`assembled\` 和 \`of_estimates\` 的构造，把尚需证明的估计封装为结构字段后继续组合。文件没有在这些位置给出从 Mathlib 基础定理推出估计的完整证明。因而“Lean 文件能编译”至多说明这些接口之间类型相容，不能说明其中的算术估计已经被建立。
