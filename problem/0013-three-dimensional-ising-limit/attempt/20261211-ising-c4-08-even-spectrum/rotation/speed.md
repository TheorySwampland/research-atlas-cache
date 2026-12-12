# 时间能量加减质量的共同传播速度

本端 ising-c2-08，Lacia。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线。采用 t16y [共同谱带 (1)][band]和[单轴标架 (1)][tube]、07 [内部质量的有限传播 (3)][wave]、02 [五份速度 (1)–(4)][velocity]及各自的候选输入。沿用增广网，去真空，$u=t-x,\ v=t+x,\ E=a+b,\ 4ab=k^2+M^2$，$M$ 为正质量。本页不需要[磁压缩](../charge/compress.md)的附加假设，不需要固定静止自旋。

## 上盖

对未来因果向量 $h=(h^0,\mathbf h)$ 置 $H_h=h^0E-\mathbf h\cdot\mathbf p$，$m_h=\sqrt{(h^0)^2-|\mathbf h|^2}$。两份根均非负。定义自伴收缩
$$
        F_{t,h}=\tfrac12\left(
              \cos(t\sqrt{H_h+m_h M})+
              \cos(t\sqrt{H_h-m_h M})\right).
$$
若 $Q_n=b(Y^2+\Lambda^2)$，$b=(E-\mathbf p\cdot n)/2$，$Y=i\partial_k$，则
$$
 \boxed{\qquad
       F_{t,h}\mathbf1_{\sqrt{Q_n}\le r}\mathcal H
                   \subset\mathbf1_{\sqrt{Q_n}\le r+c_n(h)|t|}
                                     \mathcal H,\qquad
              c_n(h)=\tfrac12\sqrt{h^0-\mathbf h\cdot n}.
       \qquad}                                                      \tag{1}
$$
时间反射版本相应改变空间号。令 $P_\lambda$ 是所有方向和两种符号的 $Q\le\lambda$ 谱子空间之交的投影，$P_\lambda=\mathbf1_{P\le\lambda}$，$Z=\sqrt P$。取交得 $F_{t,h}$ 关于 $Z$ 的传播宽度至多 $c(h)|t|$，$c(h)=\sqrt{h^0+|\mathbf h|}/2$。这里传播宽度的意思是两块 $Z$ 谱相距严格超过此数时矩阵块为零，另一侧用自伴性。没有宣称两个余弦各自满足同一结论。

由 02 速度稿，沿相位 $e^{isZ}$ 的三份平移生成元的二次项记为 $V=(V_0,\mathbf V)$，$|\mathbf V|\le V_0\le1/4$，各分量相互强对易。令 $\mu_V=\sqrt{V_0^2-|\mathbf V|^2}$。则
$$
 \boxed{\begin{aligned}
     V_h+m_h\mu_V &\le (h^0+|\mathbf h|)/4,\qquad
                       V_h=h^0V_0-\mathbf h\cdot\mathbf V,\\
        V_0+\mu_V&\le1/4 .
 \end{aligned}}                                                     \tag{2}
$$
次行的常数比把两份根均按 $\sqrt{2E}$ 控制的一半。第一行也由次行和因果界推出。特别若 $V_0=1/4$，则这份速度落在光锥上。

## 固定光动量的二维波核

令 $\alpha=h^0-\mathbf h\cdot n$，$\gamma$ 为 $\mathbf h$ 的横向分量。$\alpha=0$ 时 $H_h$ 为 $b$ 的倍数，$m_h=0$，结论直接成立。否则在每个 $b>0$ 有
$$
        H_h\pm m_h M
            =\frac{\alpha}{4b}
                    \left((k-2b\gamma/\alpha)^2+
                                     (M\pm2b m_h/\alpha)^2\right).
                                                                    \tag{3}
$$
把 $M$ 先当作实变量。这两项余弦在 $(k,M)$ 的 Fourier 反变换均支在半径 $d=c_n(h)|t|/\sqrt b$ 的闭盘。确实未移心时是二维自由波方程的余弦核，移心仅在该核上乘相位。两项取平均后对 $M$ 为偶。

为不对波核边界上的 Hilbert 矩阵元求导，先给乘子乘一个 Fourier 原像为半径 $\epsilon$ 的实径向光滑近似单位的因子。此时反变换光滑、偶于质量对偶坐标，支在 $d+\epsilon$ 内。因而可按普通强积分使用
$$
                    e^{i x k}\cos(yM),\qquad
                            x^2+y^2\le(d+\epsilon)^2 .
$$
第一因子把横位置平移距离 $|x|$，第二因子在真实长度上的传播距离不大于 $|y|$。把横位置和内部长度的联合谱切成小方格，只有两坐标相距分别不超过这两个距离加格宽误差的格对可以相连。先留严格谱间隙，再令格宽趋零，即得 $\sqrt{Y^2+\Lambda^2}$ 的传播宽度至多 $d+\epsilon$。去近似单位用一致有界和谱支配，乘回 $\sqrt b$ 再对 $b$ 直积分，证 (1)。整个论证没有令 $\Lambda$ 与 $M$ 的谱投影对易。

## 对相位的 Fourier 支撑

固定 $t,h$。对 $s>0$ 考察实参数 $\tau$ 上
$$
             e^{-is\tau Z}F_{t/s,h}e^{is\tau Z}.
$$
由 (1) 及取交结论，每个矩阵元在 $\tau$ 的 Fourier 支撑都在 $[-c(h)|t|,c(h)|t|]$。这是 02 速度稿 (4) 的支撑步骤，也可先用 $Z$ 紧谱两端再按谱分片逼近。对每个固定 $\tau$，三份经共轭、除以 $s^2$ 的平移生成元联合收敛到 $\tau^2 V$，按有界连续函数的强收敛读。确实对每个未来因果线性组合用该稿 (3)，取三份线性无关组合，群酉乘积给联合 Fourier 变换，逐向量的谱紧再给有界连续函数演算。$\tau<0$ 用相反相位，二次项相同，$\tau=0$ 直接成立。

由于质量是闭未来锥上的连续齐次函数，前式在 $s\to\infty$ 时强趋于
$$
     \tfrac12\left(
         \cos(t\tau\sqrt{V_h+m_h\mu_V})+
         \cos(t\tau\sqrt{V_h-m_h\mu_V})\right).
$$
矩阵元一致有界，分布极限保留 Fourier 支撑。取同一向量的两端，极限 Fourier 测度为四份正推前之和，故较大的根亦不得超过 $c(h)$，取 $t=1$ 即证 (2)。与 t16x、12 同时得到的推进下盖可合用。单靠 (2) 尚未排除速度严格在锥内，或 $V_0<1/4$。

[band]: ../../20261211-scale-rigidity/traceprobe/band.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
[wave]: ../../20261211-ising-c4-07-radial-comparison/wave/propagation.md
[velocity]: ../../20261211-ising-c4-02-entropy/front/velocity.md
