# 单跳差分报告的剩余磁化率有限

用[磁差恢复 (1)–(3)](contrast.md)的三维版本，$p=3-2\Delta$，报告为 $Y_\epsilon=(I-\tau)X+\epsilon^{p/2}W$，其中 $\tau X(x)=X(x+\epsilon e)$。令 $B_\epsilon$ 为给定全空间报告后的**平均**条件协方差，
$$
       B_\epsilon(f,g)
         = E\!\left[\operatorname{Cov}(X(f),X(g)\mid Y_\epsilon)\right] .
$$
另外采用[原格报告传递 (5)][density]、[普通白噪声下盖 (2)][trace]和各自前件。则 $B_\epsilon$ 是一个非负有限测度给出的卷积型，有
$$
    \boxed{\displaystyle
      \frac{c}{\epsilon^{-p}+|\xi|^p}
           \ \le\ \widehat B_\epsilon(\xi)\
            \le\ \frac{C}{\epsilon^{-p}+|\xi|^p}
                                     \quad(\xi\in\mathbb R^3).}     \tag{1}
$$
特别剩余磁化率 $\int B_\epsilon(dx)$ 与 $\epsilon^p$ 同阶。测度的非负指位置空间，(1) 的下盖指频率空间。此处没有对每个报告值作一致比较。

## 上下界

平移不变性给出卷积型。由全方差和[三次恢复 (2)](contrast.md)，有
$$
       0\le\widehat B_\epsilon(\xi)
         \le \min\{ C\epsilon^p,k_3|\xi|^{-p}\}
$$
几乎处处。这里可先用二次型及 $L^2$ 上的有界平移不变算子。给一份更精确的报告 $Z=X+\frac12\epsilon^{p/2} W_1$。对 $Z$ 取差，再加独立中心高斯噪声，协方差取
$$
     \epsilon^p\big[I-(I-\tau)(I-\tau)^*/4\big]\succeq0 ,
$$
即得 $Y_\epsilon$ 的联合实验。因此剩余协方差下盖为 $Z$ 的剩余协方差。用[普通报告谱下盖][trace]的单位强度式及伸缩，得到 (1) 的下盖，先按几乎处处理解。由支配收敛，每个固定非零光滑紧支窗在 $\epsilon\downarrow0$ 时，最优均方误差确与 $\epsilon^p\|f\|_2^2$ 同阶。

## 位置非负

在原格上用整数跳向量 $v_R/R\to\epsilon e$。只在有界盒报告格胞常值磁场的差，噪声按格胞 $L^2$ 单位坐标取。给定这些数据，在原格指数中新加的一项二次相互作用来自
$$
      -\frac{\epsilon^{-p}}{2R^3 g_R^2}
                       (\sigma_i-\sigma_{i+v_R})^2 .
$$
它为常数加**正**的跨跳铁磁键，其余变化只是实场。于是条件协方差对任意两枚非负磁窗均非负。先在包含报告的有限自由宿主上做，再送到无限体积。

说明此项为何传到连续报告。只要有限观测盒，令 $K$ 是包含它及平移副本的一个较大有界盒。以 $D_R$ 记从 $K$ 上源场到报告的线性部分，包含截断、差分及 $\epsilon^{-p/2}$，并在边界按完整格胞取整。$D_R$ 共同有界且强收敛到相应连续算子 $D$。以单位白噪声为参照，报告密度第 $n$ 次 Hermite 核就是未作差的 $n$ 腿矩核经 $D_R^{\otimes n}$ 变换并按阶乘归一。用[报告传递][density]的逐阶二次收敛，任意固定倍精度时的密度平方和界在此仍控制尾，因为 $\|D_R\|\le2\epsilon^{-p/2}$。附加一枚或两枚固定磁窗的分子同理，可先把两个额外磁窗置于 $K$ 内，按未作差的高两阶矩核收缩，阶乘多项式用更高的固定强度吸收。

记三类分子为 $p_f,p_g,p_{fg}$，密度为 $p$。非负性的等价形式 $p_{fg}p-p_f p_g\ge0$ 因二次收敛成立到极限。取真输入，即得几乎处处条件非负，无须分母负矩。最后送报告盒到全空间，条件期望的鞅收敛保留这一结论。

因此卷积核对两枚非负测试的配对非负。取其中一枚趋近单位点质量即知该核是非负 Radon 测度。用 $e^{-|x|^2/L^2}$ 测试，频率上是平均，总质量不超过 $C\epsilon^p$，再令 $L\to\infty$。核有限，故 Fourier 变换连续，(1) 延至每一点。

## 可付与不可付的远距误差

由换尺 $\widehat B_\epsilon(\xi)=\epsilon^p\widehat B_1(\epsilon\xi)$。对任意固定 $b>0$，
$$
     \int_{|x|>b}B_\epsilon(dx)=o(\epsilon^p).
$$
在一份紧支目标上可以按普通均方误差恢复磁场，同一份真报告也有可积的远距剩余协方差。无穷远三次泛函的局部代表要另付支撑半径的三次幂。上式本身不控制三阶矩，也未允许在无限体有号积分中无代价换序。

[density]: ../../20261211-conformal-locality/field/base.md
[trace]: ../../20261211-c4-06-exterior-response/filter/trace.md
