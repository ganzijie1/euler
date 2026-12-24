# 固定倍数作用的相容修正都来自一次坐标平移

令 \(S\) 是含有某个 \(a>1\) 的正整数乘法子幺半群，在代数数域上给定彼此交换的自同构 \(\sigma_b\)，满足 \(\sigma_b\sigma_c=\sigma_{bc}\)。对[余切和极限](gamma_cotangent_shift_zh.md)考虑修正，使作用具有形式
\[
 \pi\mapsto b\pi,\qquad \gamma\mapsto\gamma+\pi t_b,\qquad
 t_b\in\overline{\mathbb Q}.
\]
若该作用相容，则 \(t_{bc}=t_b+b\sigma_b(t_c)\)。存在唯一的代数数 \(\alpha\) 使
\[
 t_b=b\sigma_b(\alpha)-\alpha\qquad (b\in S).
\]

事实上 \(a\sigma_a-1\) 在代数数域上可逆。任意代数数都在一个有限 Galois 扩张中，设 \(\sigma_a\) 在其中的阶为 \(l\)，则逆算子为
\[
 (1+a\sigma_a+\cdots+(a\sigma_a)^{l-1})/(a^l-1).
\]
取 \(\alpha=(a\sigma_a-1)^{-1}t_a\)。由交换性 \((a\sigma_a-1)t_b=(b\sigma_b-1)t_a\)，给出公式及唯一性。

所以 \(\gamma-\pi\alpha\) 被全部修正作用固定。若还要求 \(t_{a^j}=o(a^j)\)，则 \(\alpha=0\)，因为非零代数数的有限多个共轭绝对值有正下界。若沿 \(M\equiv1\bmod b\) 保留原始平移 \(-c(1/b)\)，其大小约为 \(b\log b/\pi\)。故任何相容修正都要改变这一主项。

直接在每个取样上加 \(\pi c(M/b)\) 会消去全部平移。再加 \(\pi(b\sigma_b(\alpha)-\alpha)\) 可形式上给出任意上述相容作用。此操作对任意实常数代替 \(\gamma\) 都能做，未能确定一个既非零又保持该特定实数有理关系的作用。
