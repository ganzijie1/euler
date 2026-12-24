# 保持整数核、输出格及误差主项的平移

沿用[四删列](gamma_bt_digits_zh.md)。给定任意实数 \(x\)，可以逐层同时平移全部插值值，使其极限为 \(x\)，同时保留下列数据。

* 同一层的全部列差、最小公分母和整数输出格。
* 所有权重和为零的整数关系，特别是[奇分母的振荡](gamma_bt_profile_zh.md)。
* 相对于新极限的误差主项，包括任意固定指数精度以内的修正项。

事实上写 \(s=\min S_I,\ D=\operatorname{lcm}_I\operatorname{den}S_I,\ \Delta=\gcd_I D(S_I-s)\)。取 \(h_n\) 为最接近 \((x-\gamma)D/\Delta\) 的整数，令
\[
 S'_I=S_I+h_n\Delta/D .
\]
最小公分母保持，因为 \(\gcd(D,Ds,\Delta)=1\) 不变。输出格的同余 \(DA\equiv bDs\bmod\Delta\) 也不变。由[删点公式](gamma_bt_exchange_zh.md)应用于任意固定的 \(n+1\) 点子族，知 \(\log D\ge Cn^2-O(n\log n)\)，且 \(\log\Delta=O(n\log n)\)，故
\[
 |(x-S'_I)-(\gamma-S_I)|\le \Delta/(2D)\le e^{-Cn^2+O(n\log n)}.
\]
所有原误差至少为 \(e^{-\lambda n+o(n)}\)，平移后的误差最终仍为正。若要避开取最近整数的边界判定，可用可计算目标 \(x\) 和[有理误差区间](gamma_bt_direction_zh.md)将位移近似至 \(\Delta/(2D)\) 再取整，使上界只扩大一倍。

取 \(x\) 为有理数时，平移后的正权重总和至少为 \(e^{\lambda n+o(n)}\)。取无理数时，[补列判据](gamma_bt_digits_zh.md)的证明仍适用，因其取整步骤只依赖公共核及输出格，故存在任意大的连续区间具有较小正解。这样，单独使用上述几类数据不能决定无理性。构造改变了完整插值的精确值及跨层差值，后续需要使用这些未保留的信息。
