# 一枚复步长下消去全部未知比例

ising-max-10，Lacia。接[投影的一次有限相位](compress.md)及[对数角宽](direction.md#复对数的实部)（41b9c1b0）与其候选前提。下面是**逐条切线**的结论。不作回归平均，磁质量初始允许奇异。

## 共轭相遇

取任意 $c$ 在第一象限，$0<\beta=\arg c<\beta_0$，其中 $\beta_0$ 是方向稿中 $\log n(e^w)$ 的共同无零半角宽，取到小于 $\pi/2$。固定
$$
          \alpha=\arg(1+c),\quad
          \theta=(1+c)^{-1},\quad
          D=|1+c|^2-1,\qquad 0<\alpha<\beta .
$$
定义单切线两个标量
$$
 \begin{aligned}
       L_c(u)&=\|e^{-Q/(8u)}U_{cu}\|^2,\\
       R_c(u)&=\frac{n(cu)\,n(D\theta u)}{n(c\theta u)},
                                   \qquad u>0 .
 \end{aligned}                                                       \tag{1}
$$
$L_c$ 显然正实，只含真长度的一次谱测量。$R_c$ 只含二点，所有分母非零。以下等价。

1. 该条切线整场伸缩固定。
2. 对有正内聚点的一组 $t>0$，
   $$
         \Pi e^{-cQ/(4t)}U_t\in\mathbb C U_{\theta t} .
                                                                    \tag{2}
   $$
   比例可逐次任取。
3. 在有正内聚点的一组 $u>0$ 上 $R_c(u)$ 为实，并且存在任一 $u_0>0$ 使 $L_c(u_0)\le R_c(u_0)$。这里在实性延拓后读不等号。

特别只需 $L_c(u)=R_c(u)$ 在一组有正内聚点的 $u$ 上成立。若在全部实际切线取同一枚 $c$，则由换单位只须在每条上取同一枚 $u$ 的单数等号，或 (2) 中同一枚 $t$ 的方向条件。没有要求原来的切线保持换单位不变。

由固定参考长度公式，第一条给第二条。按有限相位稿的全纯性，(2) 的外积为零可延至 $\Re t>0,\ \Re(\theta t)>0$，因输入的衰减余量条件为 $\Re((1+c)/t)>0$，与次项条件等价。取 $t=cu$，点源配对给比例 $n(cu)/n(c\theta u)$。再与 $U_{cu}$ 配对，利用
$$
              \bar c+\theta c=D\theta
$$
得到 (1) 的两值相等。这里左侧是同一波的正实二次型，右侧两个磁热积分相乘后除以第三个。以下只需后者的实性即可先认定二点。

## 三个不同角度

令 $F(w)=\log n(e^w)$，在实轴取实值。记
$$
          a=\log|c|,\qquad b=\log(D|\theta|),\qquad
          d=\log|c\theta|.
$$
由实解析唯一性，$R_c$ 处处实且不为零，所以
$$
      \Im\big(F(x+a+i\beta)+F(x+b-i\alpha)
                             -F(x+d+i(\beta-\alpha))\big)
$$
为常数。取一次导数，以有界函数 $f=F'$ 在实轴作 Fourier 变换，核为 $e^{-i\xi x}$。由 $f(\bar w)=\overline{f(w)}$ 得
$$
 \left(e^{ia\xi}\sinh(\beta\xi)-e^{ib\xi}\sinh(\alpha\xi)
             -e^{id\xi}\sinh((\beta-\alpha)\xi)\right)\widehat f(\xi)=0 .
                                                                    \tag{3}
$$
该式只在频率紧段读。把虚平移高度记为 $v$，Cauchy–Riemann 式给 Fourier 变换的导数为 $-\xi$ 乘原变换，故虚移乘子为 $e^{-v\xi}$，不需要全频指数权。

对每个 $\xi\ne0$，
$$
       \sinh(\beta|\xi|)>
          \sinh(\alpha|\xi|)+\sinh((\beta-\alpha)|\xi|) .
$$
第一项模严格大于另两项模的和，故 (3) 只许零频。于是 $f$ 为有界多项式，必常数。从而
$$
           n(t)=n(1)t^{-\delta},\qquad
           \delta_-\le\delta\le\delta_+,\qquad R_c(u)=n(Du).
$$
第一象限的严格内角在此处重要，不能把这一步直接用于正实 $c$ 或纯虚 $c$。

## 一个长度谱数

在这枚已知二点纯幂的切线上，用有限相位稿 (4) 的 $I,v_t$，不作周期平均。取 $t=c u_0$，$p=1/(4u_0)>0$，则
$$
          L_c(u_0)\ge\langle v_t,e^{-p r^2}v_t\rangle=n(Du_0).
$$
等号给每个 $R>0$ 上
$\mathbf1_{\Lambda>R}I v_t= I\mathbf1_{r>R}v_t$。因参考 Gaussian 波 $v_t$ 在半轴无零点，上述区间向量的复张成稠密。再乘任一门槛投影，即得整个参考长度空间的交织。所以
$$
               Q U_s=(4\delta s-4s^2H)U_s\qquad(s>0).
$$
由 02 [热圆盘取等](../../20261211-ising-c4-02-entropy/glancing/disk.md#一个内点的取等)所用的热方程选择，或直接使用参考长度配对的圆盘零损失，得整场固定。

由此第三条给第一条。在已知纯幂时所检验的 *一个* 上盖是紧的，非固定即在所有 $u>0$ 严格反向。仍未证明实际模型上的实性及上盖。对题面量词沿用[全格距归约](../predict/single.md#对题面量词)。
