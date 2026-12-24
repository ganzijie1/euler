# 任意长度分解的超越次数下界

设 \(K/\mathbb Q_p\) 有限且包含 \(\rho\)，\(k\) 为剩余域，\(h=(p-1)/2,\ p\ge5\)。允许任意有限个有界 Laurent 单位，只要满足
\[
 1-I(\rho X)^{-2}=DB+\sum_{i=1}^r c_i D\log V_i .
\]
记 \(v_i\in1+Xk[[X]]\) 为各单位归一化后的约化，则
\[
 \operatorname{trdeg}_{k(X)}k(X)(v_1,\ldots,v_r)\ge h .
\]

## 从任意分解中恢复显式单位的幂

记 \(u_d\) 为[显式单位](gamma_quantum_hasse_zh.md)的约化。沿用[最短分解](gamma_quantum_minimalunits_zh.md)中的 \(\Psi\) 映射，按 \(K_0\) 线性投影可得每个 \(\Psi(u_d)\) 都在 \(\Psi(v_i)\) 的 \(K_0\) 线性包中。实际上它们也在其 \(\mathbb Q_p\) 线性包中。因为若
\(\Psi(u_d)=\sum_i a_i\Psi(v_i)\)，则两边分别作 \(\tau\) 和 \(\mathcal C\)，利用 \(\tau\Psi=\mathcal C\Psi\) 并作系数上的 \(\tau^{-1}\)，可将全部 \(a_i\) 同时换为 \(\tau^{-1}a_i\)。取平均即得有理 p 进系数。

清去 p 分母再用单射性，存在固定 N 使各 \(u_d^{p^N}\) 都是 \(v_i\) 的 p 进幂次乘积。由[高阶导数计算](gamma_quantum_hasse_zh.md)，这些幂的全部 Hasse 导数比在 \(k(X)\) 上代数。

任意非零 \(\mathbb Z_p\) 行 b 给出的 \(\prod_d u_d^{p^N b_d}\) 的 \(\Psi\) 值在 Gauss 完备化上超越，由[不同旋转的独立性](gamma_quantum_dlogsharp_zh.md)可知。若该乘积是有限多个代数级数单位的 p 进幂次乘积，\(\Psi\) 的线性性及[代数约化检验](gamma_quantum_gaussfield_zh.md)则给出相反结论。因此满足[特征 p 下的超越次数引理](gamma_quantum_horizontal_zh.md)的全部条件，得证。
