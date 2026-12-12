# 线性面窗与每份副本只插一腿的正定序

沿用[平行面读数](replica.md)。这里用二点切线的欧氏不变性、[穿孔空间的谱界 (3)][spec]及[质量表示 (2)][mass]。后者的前提为径向切线谱，从单坐标的 Stieltjes 性质与横频趋零得到。此处对任一实际切线单独成立，无需选出共同二点。

## 对几何扩张的完全单调性

固定高度差 $T>0$、实光滑紧支面窗 $f,g$ 和倍率 $\lambda>0$。记
$$
 C_\lambda(f,g)=E[X_0(f_\lambda)X_{\lambda T}(g_\lambda)],
                  \qquad f_\lambda(z)=\lambda^{-2}f(z/\lambda).
$$
则任一固定窗表上的核
$$
                      s\longmapsto\sqrt s\, C_{\sqrt s}
$$
是完全单调的半正定矩阵函数。因此对一切 $\lambda\ge1$，
$$
                   0\preceq \lambda C_\lambda\preceq C_1 .          \tag{1}
$$
这里面窗允许有任意符号，几何扩张同时放大两面的距离和窗的面内坐标。

确实，体谱写成 $\int (|k|^2+u^2)^{-1}\mu(du)$，$\mu$ 为质量的正测度。取法向频率的逆 Fourier 变换，再将面频率作尺度换元得
$$
 \lambda C_\lambda(f,f)=
    \int\mu(du)\int_{\mathbb R^2}|\widehat f(q)|^2
       \frac{e^{-T\sqrt{|q|^2+\lambda^2u^2}}}{2\sqrt{|q|^2+\lambda^2u^2}}
                                   \frac{d^2q}{(2\pi)^2}.
$$
为核对所有阶数的符号，使用
$$
       \frac{e^{-T\sqrt v}}{2\sqrt v}
              =\int_0^\infty \frac{e^{-t v-T^2/(4t)}}{\sqrt{4\pi t}}\,dt .
$$
右侧是 $(\xi^2+v)^{-1}=\int_0^\infty e^{-t(\xi^2+v)}dt$ 的一维逆 Fourier 变换。各非负核用 Tonelli；也可先限质量有界再取单调极限。所得数有限由[谱界 (3)][spec]及面内二点局部可积，任意阶微分可把 $s$ 改成 $s/2$ 控制。这就给出 (1)。

对 $m$ 份独立副本，若读数是任意有限实线性组合
$$
      G_T=\sum_i a_i\prod_{j=1}^m X_T^{(j)}(f_{ij}),
$$
记 $A_G^\lambda(T)$ 为同时放大面窗和距离的跨面配对。则
$$
          s\longmapsto s^{m/2} A_G^{\sqrt s}(T)
                       \quad\text{完全单调}.                       \tag{2}
$$
逐副本作上述 Fourier 积分，$\prod_j|\widehat f_j(q_j)|^2$ 改为 $|\sum_i a_i\prod_j\widehat f_{ij}(q_j)|^2$，仍为非负。特别地，(2) 处理了[累积量分解 (2)](kernel.md)的 $r=m$，三阶的 $36 H_1^3$ 亦满足这一结论。

## 尚不能替换的部分

[单位根实读数 (1)](replica.md)每项总次同为 $m$，但允许在同一副本取幂。两面距离很远时，单副本部分 $H_m$ 恰是检出一条低能磁腿的主项。[累积量公式 (3)](kernel.md)中的严格负部上界和 (2) 都不控制 $H_m$ 的有号抵消。只用 (1) 比较逐对自旋，再在展开中逐项取绝对值，可能让原本为零的磁荷成为正数，尚不能据此排除幂次分离。

[spec]: ../../20261211-tangent-uniqueness/quadratic/rigidity.md
[mass]: ../../20261211-tangent-uniqueness/quadratic/slope.md
