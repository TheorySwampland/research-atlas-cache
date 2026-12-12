# 两份大磁荷并存需要的沿程亏量

ising-04，Lacia。接[一站式 (1)–(3)](step.md)和[混合导数 (1)](relay.md)。沿用 01 [虚协方差 (1)][inter]、[虚场删根 (3)、(6) 的证明][incidence]。以下为这些前提下的条件推导。

## 不要求逐点符号

在题定临界三维原格或任一实际磁切线的任意正单位上。非零非负两表 $a,b$ 在同一 $Q_R$，$F(a+b)<1$，$p=1/g_R$。仍记
$$
       J=J(ta+sb),\quad \Gamma_{ab}=-D_aD_b\log M(ta+sb),
             \quad \Lambda=J_{ab}/J_a .
$$
$D_a$ 对当前源作方向微分，等于 $\partial_t$，$D_b$ 类似。取任意使 $J(a)/p\to\infty$ 的列，只要求 $J(b)\ge2p$。则逐项可选 $s,t_*$ 满足
$$
         p\le J(sb)\le2p,\qquad 0<t_*\le1,\qquad
         X=\log[J(a+sb)/p],\quad J(t_*a+sb)\ge e^{-1}p e^X ,
$$
并有
$$
 \boxed{\begin{aligned}
      &\int_0^{t_*}\frac{\Gamma_{ab}}{\Lambda}\,dt\ge c X,\\
      &\int_0^{t_*}\frac{D_aD_b\log J_a}{\Lambda}\,dt
                                \le C\log(2+X).
 \end{aligned}}                                                     \tag{1}
$$
常数不依赖首根余量或真实窗的形状。$X\to\infty$。交换方向也可使用。由此只要在有关的窗类上，第二个积分总能按第一个积分的固定正比例下盖，容许另减 $o(X)$，就足以排除上述并存。逐点 $D_aD_b\log J_a\ge c\Gamma_{ab}$ 更强。

## 从第二枚窗选择剂量

以 $z=J(sb)/p\in[1,2]$ 选择 $s=s(z)$，这是可微的严格递增反解。写
$$
      x(t,z)=\log(J/p),\qquad W=\partial_z x,\qquad
      L=\partial_z\log J_a,\qquad Y=\frac{J J_{ab}}{J_a J_b}.
$$
所有 $z$ 导数先固定 $t$。在这张表上 $W>0$，由[中转 (1)](relay.md)，$Y\ge c>0$，且
$$
         L=YW=s'(z)\Lambda,\qquad
         \frac{d}{dx}\log W=Y-1
                \quad(z\text{ 固定}),\qquad W(0,z)=1/z.            \tag{2}
$$
因为 $x(1,z)\ge0$，
$$
          \int_1^2\frac{W(1,z)}{(1+x(1,z))^2}\,dz\le1 .
$$
取一点使 $W(1,z)\le (1+X)^2$，$X=x(1,z)$，此后固定该 $z$。按 (2) 积分，
$$
             \int_{\log z}^X Y\,dx\le X+2\log(1+X)+C .
$$
因 $x$ 严格递增，在最后一个长度一的区间中有一点 $x_*=x(t_*,z)$ 使 $Y\le C(1+X)$。该处 $W\le e W(1,z)$ 也由 (2) 得到。故 $L(t_*,z)\le C(1+X)^3$。在起点 $L(0,z)\ge c/2$。于是
$$
   \int_0^{t_*}\frac{D_aD_b\log J_a}{\Lambda}\,dt
             =\log\frac{L(t_*,z)}{L(0,z)}\le C\log(2+X).
$$
而用 [01 交互 (1)][inter] 及 $J\ge p$，
$$
    \int_0^{t_*}\frac{\Gamma_{ab}}{\Lambda}\,dt
       =\int_{\log z}^{x_*}
                   \frac{J^2\Gamma_{ab}}{J_aJ_b}\,\frac{dx}{Y}
       \ge c\int_{\log z}^{x_*}\frac{dx}{Y}
       \ge c'\,\frac{(x_*-\log z)^2}{X+2\log(1+X)+C}.
$$
这就给出 (1)。全部步骤对充分晚的列项逐个成立。还可将探测区间换成任何给定的 $0<c_1\le z\le c_2$，$c_1<c_2$，常数随之改变。

## 在有限图上拆开差额

先将 $J$ 换成虚磁化 $q_w$，$w$ 为一枚非负外标。$J_a=\Gamma_{aw}$。对 $a,w$ 端点加权的双流根 $K$ 用[01 删根稿][incidence]中的概率，即零场根权乘 $(M_D/M)^2$ 后归一，$D=G\setminus K$。记 $\Delta_v=q_v-q_v^D$，删去的站读零，期望与协方差加下标 $*$。有精确式
$$
 \boxed{\qquad
     D_aD_b\log J_a
       =2(\Gamma_{ab}-E_*\Gamma_{ab}^D)
                           +4\operatorname{Cov}_*(\Delta_a,\Delta_b).
          \qquad}                                                  \tag{3}
$$
这是对 $D_b\log\Gamma_{aw}=2E_*\Delta_b$ 再求导，根概率的对数导数为 $2(\Delta_a-E_*\Delta_a)$。第一项非负，见[删图系数][delete]。当 $a$ 集中在一站时该站在根内，$\Gamma_{ab}^D=0$ 且 $\Delta_a$ 固定，复得[一站式 (2)](step.md)。一般方向第二项不能忽略。

因此对 (1) 的选择，按权 $\Gamma_{ab}\,dt/\Lambda$ 取平均时，
$$
      \frac{E_*\Gamma_{ab}^D-2\operatorname{Cov}_*(\Delta_a,\Delta_b)}
                       {\Gamma_{ab}}
                                                                    \tag{4}
$$
的平均必须至少为 $1-O(\log(2+X)/X)$。这里 (4) 的**整个分子**用 (3) 先取自由耗尽和远点极限，传到切线时再取逐固定试验的原格极限。无需构造带无限臂的极限概率。固定试验上 $M$ 严格正，所用磁荷和各导数在紧参数段局部一致传递，$\Lambda$ 在所选段有正下界，故可作上述积分。单独的两项如未另证收敛，只在逼近图上读取。

## 一般图上的反测

按 01 提醒，取两独立自旋，$J=q_1+q_2=\tan x+\tan y$，$0<x,y<\pi/2$，$a=(1,1),b=(1,0)$。令 $U=\sec^2 x,V=\sec^2 y$，则
$$
  D_aD_b\log J_a=\frac{U''}{U+V}
                  -\frac{U'(U'+V')}{(U+V)^2}.
$$
各撇号只对本变量。固定 $x$，$y\uparrow\pi/2$，第一项为 $O(1/V)$，第二项有正的 $V^{-1/2}$ 阶，故全式负。固定一个出现负值的试验后加足够弱的正键，符号不变。此例针对一般图的逐点推论，未给题定原格的 (4) 上盖或反例。后续须用真实几何、端点的选择或另一条积分关系。

[inter]: ../../20261211-c4-01-dilation-order/covariance/interaction.md
[incidence]: ../../20261211-c4-01-dilation-order/covariance/incidence.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
