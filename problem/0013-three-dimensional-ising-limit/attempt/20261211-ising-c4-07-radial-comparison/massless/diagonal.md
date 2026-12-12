# 细分平方读数在放大子空间上严格不泄漏

采用[泄漏稿](leak.md)的压缩条件 (2)、(5)。在同一总 $b$ 正紧带上，另要求两份 $H'_f,H_f$ 各自是正的交换读数，即对 $f\in C_0(\mathbb R)$ 正且线性、$\|H_f\|,\|H'_f\|\le B\|f\|_\infty$，同侧所有读数相互交换。这里 $B$ 是总 $b$ 的上界。此条件在[能量有界序列实现](leak.md#能量有界序列中的实现)中自动满足，原空间的 Schwartz 读数及其伴随在共同带有界，且保持能量紧性，故其乘积和交换都传下去。再按一致范数延拓。

按每侧单独的交换谱，在各自谱点上以 $\mu,\mu'$ 表读数的有限正测度，总质量至多 $B$。大空间可以不可分。取可分含幺交换代数 $C^*(1,H'_f:f\in C_0)$ 的 Gelfand 谱即可，正泛函在 $C_0$ 上给次概率乘 $B$，沿谱定理作有界 Borel 演算。这里允许质量逃往空间无穷。小空间有旁观因子时，$\mu$ 只用物理因子的读数，$\mu(\mathbb R)=b_0$。

## 结论

以 $D_f,H_f^a$ 分别记测度 $\sum_x\mu(\{x\})^2\delta_x$ 及 $\sum_x\mu(\{x\})\delta_x$ 的读数，求和只遍历原子，带撇号同理。则对任意有界 Borel 窗，
$$
              \boxed{\quad D'_f V=V D_f,\qquad
                           H_f^{\prime a} V=V H_f^a .\quad}       \tag{1}
$$
第二式对原始读数先取超积、再取原子部分。不能交换这两步。也没有假定非原子部分与 $V$ 交织。

## 单个窗的泄漏

仍写 $K_g=H'_gV-VH_g$。对有界总能量输入 $w$，取 $L$ 大于其质量带上界。选实偶 Schwartz 函数 $h$ 使 $\widehat h$ 在 $[-L,L]$ 恒一。由[频率隔离 (3)](leak.md)及一致逼近，
$$
           K_g w=K_{h*g}w,\qquad
           \|K_g w\|\le 2B\|h\|_\infty\|g\|_1\|w\|
                       \quad (g\in C_c^\infty).                    \tag{2}
$$
因此在任何固定有界段上，对 $O(j)$ 份一致有界、各有长度 $O(1/j)$ 的光滑窗 $\chi_i$，有 $\sum_i\|K_{\chi_i}w\|^2\to0$。若 $\sum_i\chi_i^2\le1$ 且 $\chi_i$ 实，任意 $w$ 都有
$$
               \sum_i\|H_{\chi_i}w\|^2\le B^2\|w\|^2
$$
由谱上 Cauchy–Schwarz 直接得到，带撇号同理。因此上述泄漏平方和趋零也可按稠密性扩到整个 $b$ 带。

## 两次与三次压缩

取实 $f\in C_c^\infty$。在其支撑上取上述实窗使 $\sum_i\chi_i^2=1$，并使每个支撑直径 $O(1/j)$。例如在全直线上等距平移放缩同一枚光滑鼓包，除以所有平方和的平方根，再只留与支撑相交者。选 $x_i\in\operatorname{supp}\chi_i$，$f_i=f(x_i)$。则
$$
             \sum_i f_i H_{\chi_i}^2\ \longrightarrow\ D_f
                          \qquad\text{强收敛}                       \tag{3}
$$
带撇号亦然。因为 $\sum_i f_i\chi_i(x)\chi_i(y)$ 一致有界，逐点趋于 $f(x)\mathbf1_{\{x=y\}}$，按 $\mu(dx)\mu(dy)$ 积分，再按向量谱测度积分即可。

对任意 $g\in C_0$，有
$$
            V^*D'_fV=D_f,\qquad
            V^*H'_g D'_f V=H_g D_f .                              \tag{4}
$$
第二式用带撇的 (3)，将 $H'_g$ 放到两枚 $H'_{\chi_i}$ 中间。在两端各用一次 $H'_{\chi_i} Vw=V H_{\chi_i}w+K_{\chi_i}w$，含误差的各和由 (2) 后的平方和估计和 Cauchy–Schwarz 趋零。中间用 $V^*H'_g V=H_g$，再以 (3) 收尾。第一式把中间的算子改成单位即可。

令 $\mathcal E$ 为所有 $K_g$ 值域的闭线性张成。由 (4)，$D'_f V-V D_f$ 的像与 $\mathcal E$ 正交。另一方面，
$$
 \sum_i f_i\big((H'_{\chi_i})^2 V-V H_{\chi_i}^2\big)w
    =\sum_i f_i H'_{\chi_i} K_{\chi_i} w+
                       \sum_i f_i K_{\chi_i} H_{\chi_i} w .
$$
右端后和属于 $\mathcal E$，前和对任意单位向量的配对绝对值至多
$B\|f\|_\infty(\sum_i\|K_{\chi_i}w\|^2)^{1/2}$，一致趋零。由 (3) 得 $D'_f V-V D_f$ 的像也属于 $\mathcal E$，故为零。

## 反演

有界点态收敛给强收敛，故第一交织式延到所有有界 Borel 窗，也交织任意可数多份平方读数的联合有界 Borel 函数。由谱上的 $\nu=\sum_x\mu(\{x\})^2\delta_x$，可以恢复
$$
      H_f^a=\lim_{j\to\infty}
                 \int f(x)(\nu(\{x\})+1/j)^{-1/2}\,d\nu(x) .
$$
积分只需可数个有理端点区间读数，因为 $\nu(\{x\})$ 可用细化二进格段的质量取极限；对固定 $j$ 先取格段逼近，再取有理阶梯窗及单调类。所有谱点上上述积分的模至多 $B\|f\|_\infty$。得 (1) 第二式。
