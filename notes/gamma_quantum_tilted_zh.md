# 改变插值阶数对末端的影响

对[分阶表示](gamma_quantum_stair_zh.md)，改取 \(h(J)\) 为满足
\[
 2^{\max(0,\lfloor 2\sqrt J\rfloor-8)} (J+h)!\le (J!)^2
\]
的最大非负整数 h。仍有相邻增量为 0 或 1，因为额外的权每次最多加倍，开始变化时 \(J\) 已超过 16。记 \(\rho=2\log2\)，则
\[
 \log(M/A)=\rho\sqrt J+O(\log J).
\]
仍可用每阶 \(1000j^5\) 的界。此时
\[
 \log(YZ)=-(\sqrt2-\rho+o(1))\sqrt J,\qquad
 \log(Y/M)=-(\sqrt2+\rho+o(1))\sqrt J .
\]
第一式的系数 \(\sqrt2-\rho>0\)，所以求和余项仍快于任何固定负幂。第二式使末端所需下标变小。按[长度证明](gamma_quantum_pathlength_zh.md)逐处代入，若 \(\gamma\) 无理，则
\[
 \frac1{(\sqrt2+\rho)^2}\le
 \liminf_{N\to\infty}\frac{K(N)}{N^2\log^2 N}
 \le\frac4{(\sqrt2+\rho)^2}.
\]
若 \(\gamma\) 有理，则 \(K(N)\) 最终为无穷。

[整数检验](verify_gamma_quantum_path.py)参数为
\(\texttt{--tilted 20,1000 24,1600 28,3000 32,4800 36,6500 40,9200}\)。
六组均通过逐项的整数上界和最后向量恒等式检查，系数绝对值均不超过 \(3.2j^5\)。
