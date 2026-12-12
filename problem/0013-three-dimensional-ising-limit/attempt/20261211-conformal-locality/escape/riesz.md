# 整体相关变形的反演检验

固定一条有尺度律的实际切线 $Q$，$Y$ 是能量 $3/2<d<3$ 的翻号偶标量初级态，$a=3-d$。采用[短距稿](limit.md)中的点插入 $O_Y$，不必有趋近轨道。记
$$
     H_{\mathbf x}(z)=
           \langle O_Y(z)\textstyle\prod_i Q(x_i)\rangle_Q,\qquad
     L_Y(\mathbf x)=\int H_{\mathbf x}(z)\,d^3z
$$
其中 $\mathbf x$ 互异。则
$$
                   L_Y=0\text{ 在所有阶全部互异点成立}
                                      \quad\Longrightarrow\quad Y=0. \tag{1}
$$
这与[能量三的整体单射](../choice/variation/injective.md)适用范围不同。这里反演会产生真变化的权，而能量三时该权恒为一。

在每个磁点附近有 $|H_{\mathbf x}(z)|\le C |z-x_i|^{-d}$，同[磁矩一次稿 (3)](variation.md)的奇混合估计，或按 $Q$ 的径向传递先合并一枚磁腿再付最低奇能量。无穷远由反演得到 $O(|z|^{-2d})$，因为反演中心可避开全部磁点，像点与无穷远的像有正距。故 $H_{\mathbf x}\in L^1$。取反演中心为任一 $w\notin\{x_i\}$，用 $L_Y$ 在变换后构形为零，并除去固定磁腿的非零因子，得
$$
                \int |z-w|^{-2a} H_{\mathbf x}(z)\,d^3z=0.          \tag{2}
$$
体积贡献 $|z-w|^{-6}$，插入贡献 $|z-w|^{2d}$。因 $0<2a<3$，卷积左侧局部可积，故也作为分布为零。

为核实单射，在远离零的任意紧频带测试。由
$$
            |z|^{-2a}=\frac1{\Gamma(a)}
                     \int_0^\infty s^{a-1}e^{-s|z|^2}\,ds
$$
与高斯 Fourier 变换，卷积乘子为严格正的常数乘 $|k|^{2a-3}$。先将 $s$ 限在紧正区间再放开，位置侧按 $H_{\mathbf x}\in L^1$ 和 Schwartz 测试与该局部可积核的卷积有界作支配，频率侧在所取频带按 $s^{a-5/2}e^{-|k|^2/(4s)}$ 积分。故 $\widehat H_{\mathbf x}$ 在原点外处处为零，再由连续性在原点也为零。分离配对全部消失。

在单位球外的一枚开薄壳，$Y$ 自身是 $O_Y(0)$ 的球面代表。互异磁点配对为零即推出与壳上全部磁多项式正交。可将磁窗按小格分割，舍去任意一对落在相同或相邻小格的项，二次误差由 Wick 可积上盖趋零。其余各项支撑分离，用上面的核零值。磁矩的指数界给多项式在该壳资料中二次稠密，$Y$ 可读自该壳，故 $Y=0$。

## 两磁点与单位换算

设
$$
        \langle O_Y(z)Q(x)Q(y)\rangle
          =c_Y\,\frac{|x-y|^{d-2\Delta}}
                          {|x-z|^d |y-z|^d}
$$
按[两磁系数](../choice/drift/coefficient.md)的同一初级性论证。则
$$
      L_Y(x,y)=c_Y I_d\,|x-y|^{a-2\Delta},
           \qquad I_d=\int |z|^{-d}|z-e_1|^{-d}d^3z\in(0,\infty).
$$
若 $c_Y=0$，(1) 仍保证更高磁矩能检出非零的 $Y$。

对[磁矩一次稿 (2)](variation.md)的情形，写 $C_Q(\mathbf x)=\langle\prod_i Q(x_i)\rangle$，$L_0$ 是双窗 $u_0,v_0$ 对 $L_Y$ 的积分，参考二点双窗值为一。按每个长度重定单位后的磁矩一次系数是
$$
          \frac1a\left(L_Y(\mathbf x)-\tfrac n2 L_0 C_Q(\mathbf x)\right).
$$
它们不会全部消失。若 $L_0\ne0$，将双窗再一起放大二倍，$L_Y$ 比相应 $C_Q$ 多乘 $2^a$，已能检出；若 $L_0=0$ 则直接用 (1)。由分离核的连续性，可固定有限组光滑分离窗检出该能量的整个有限维态空间。
