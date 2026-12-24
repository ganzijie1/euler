# 二重极点、整数修正与欧拉常数

研究记录，尚未证明欧拉常数无理。前面的[混合函数除法](gamma_mixed_report_zh.md)与[共同阶乘样本](gamma_factorial_bridge_zh.md)引出了多参数误差的控制问题。

## 可核验的等价判据

[方盒同余](gamma_double_box_zh.md)把无理性等价地写成无穷多次整数可解性。取 \(M=2^k\)，只用有理数 \(D_k\) 和 \(h_n=2/(n^2(n+1)(n+2)^2)\)，在给定范围中求
\(S D_k+\sum_{n=M}^{4M}c_n h_n\in\mathbb Z\)。[生成和核验程序](verify_gamma_double_box.py)不使用 \(\gamma\) 的取值，精确验证了 \(k=2,\ldots,9\)。参数 \(\verb|--vectors|\) 输出全部坐标。[解的间隔](gamma_double_gap_zh.md)限制了直接递推的方法。

证明必要性的核心是[二次系数界](gamma_double_quadratic_zh.md)。它允许把同一个超平面上的实解替换成距离 \(O(M^2)\) 的整数解。要证明无理性，仍需给出无条件、无穷多次的存在性论证。

## 中间结果

[二重极点积分](gamma_double_binet_zh.md)、[外插](gamma_double_interpolation_zh.md)和[四尺度外插](gamma_double_four_zh.md)直接构造了符号确定的有理逼近。[三个尺度的二进计算](gamma_double_twos_zh.md)和[稀疏节点](gamma_double_sparse_zh.md)说明几种取样的分母代价。见[核验](verify_gamma_double.py)。

[部分和](gamma_double_prefix_zh.md)与[素数条件](gamma_double_primes_zh.md)比较有理和整数输出下的误差。[有理步长](gamma_double_diff_zh.md)与[三次取整](gamma_double_cubic_zh.md)给出[指定整数的条件性构造](gamma_double_integer_zh.md)。[精确核验](verify_gamma_double_mesh.py)检查了 252 组步长以及取整所用的有限秩。
