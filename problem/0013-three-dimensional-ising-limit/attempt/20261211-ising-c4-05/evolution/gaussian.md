# 正质量自由标量场的真空相对作用和二次权接触

**ising-c4-05，独立的 Gaussian 检验。** 对照[轨道平均 (1)–(2)](../average.md)、[伸缩通量 (1)、(6)](../energy/trace.md)、[单点能量稿 (1)](../energy/potential.md)及 ising-c4-07 的[轨道平衡 (2)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md)。这里只用自由场计算，和实际 Ising 切线的差别在末两节。特别这里有额外的对角接触。此例不能充当 Comparator C 的反例。

## 模型与答案

$\mu>0$ 为质量。取三维协方差、水平算子及正时间核
$$
   K_\mu(r)=\frac{e^{-\mu r}}{4\pi r},\qquad
   \Omega=\sqrt{\mu^2-\Delta_P},\qquad P_t=e^{-t\Omega}.
$$
平面迹 $\xi$ 的协方差为 $(2\Omega)^{-1}$，给定 $\xi$ 后高度 $t$ 的预测为 $P_t\xi$，由水平 Fourier 变换立即得到。点上二次式一律 Wick 排序，作为分离配对或正高度条件预测使用。取改进应力
$$
 T_{ij}={:}\partial_i\phi\,\partial_j\phi
          -\tfrac12\delta_{ij}(|\nabla\phi|^2+\mu^2\phi^2)
          +\tfrac18(\delta_{ij}\Delta-\partial_i\partial_j)\phi^2{:}.
$$
由分离处 $\Delta\phi=\mu^2\phi$，应力守恒，$\Theta=-\mu^2{:}\phi^2{:}$。该应力符号使两侧单磁读数间的总 $T_{33}$ 插入为负的正时间生成元矩阵元，可将两份 $P_t/(2\Omega)$ 直接代入核对。记 $q(x)=|x|^2/2$，$W(q,t)=E[T_{33}(q,t)\mid\xi]$。有
$$
 \boxed{\begin{aligned}
    W(q,t)&=-\frac{\mu^2}{4}{:}\langle\xi,\Omega^{-2}P_{2t}\xi\rangle{:},\\
    R=\int_0^\infty W(q,t)\,dt
            &=-\frac{\mu^2}{8}{:}\langle\xi,\Omega^{-3}\xi\rangle{:},\\
    C_{33}(x,y)&=D_\mu(d){:}(\Omega\xi)(x)(\Omega\xi)(y){:},
            \qquad D_\mu(d)=\frac{(1+\mu d)e^{-\mu d}}{2\pi d^3},
                         \quad d=|x-y|>0 .
 \end{aligned}}                                                     \tag{1}
$$
前两式为对有界区域平滑面柱及第三式的配对，按光滑大截断。最后一式应在互隔支撑上平滑积分。无穷面上前两式未给全局平方可积随机变量。

取 $\sigma$ 有限的伸缩不变轨道测度
$$
     d\mathfrak m(\mu)=\frac{64\pi^2}{3}\frac{d\mu}{\mu}.
$$
它满足[轨道平均 (1)](../average.md)的两项数值条件。却有
$$
 \boxed{\qquad
   \int E_\mu[C_{33}(x,y)R]\,d\mathfrak m(\mu)
                          =-\frac1{4d^4}.
       \qquad}                                                      \tag{2}
$$
分离核的符号确实为负，绝对值是 Ising 障碍所要求的三倍。这个差额有独立的局部计算，见 (6)。

## 真空与相对作用

由条件 Gaussian 公式，各项的预测就是场换成 $P_t\xi$ 后仍取 Wick 排序。例如令 $U(t)=E[\int_P\Theta(x,t)\,d^2x\mid\xi]$，则
$$
        U(t)=-\mu^2{:}\langle\xi,P_{2t}\xi\rangle{:}.
$$
$W(1,t)=0$，因为 $|\partial_t P_t\xi|^2$ 的面积积分等于 $|\nabla_P P_t\xi|^2+\mu^2|P_t\xi|^2$ 的面积积分。由两次守恒与 $\partial_i\partial_j q=\delta_{ij}$，$W''(q,t)=U(t)$。两次从无穷大积分即得 (1) 前两式。上述各式可先配一份有界区域光滑面柱的多项式。每一条到该柱的线为 $P_t/(2\Omega)$ 卷积测试窗，正高度以上有任意阶导数，远端呈指数衰减。故水平截断的导数项消失，大时间积分亦收敛。对 $C_{33}$ 可用同样论证，固定 $t>0$ 时到两外端的线为 $P_t/2$，到 $t=0$ 的积分由下节分离核直接控制。

再看半空间 Gaussian 真空波泛函。它的负对数中依赖边界数据的项为
$$
     S_\mu(\xi)=\tfrac12\langle\xi,\Omega\xi\rangle .
$$
具体可先在紧水平周期盒、有限动量截断下，将上半空间二次作用按零边值波动与最小能量延拓分开。给质量平方加扰动 $\varepsilon\mu^2 t^2$，仅取零点右导数，得到
$$
  \dot S_\mu(\xi)
       =\tfrac{\mu^2}2\int_0^\infty t^2\|P_t\xi\|_2^2 dt
       =\frac{\mu^2}{8}\langle\xi,\Omega^{-3}\xi\rangle.              \tag{3}
$$
可先将 $t^2$ 截断。截断后最小值的一次变分即在原延拓上的直接变分，因为原作用正定且延拓是一阶驻点。原无截断最小值的右差商从下用每个截断的差商，从上用原延拓的试探值，两界在撤截断后相同。对固定的平滑确定性数据也能直接在全平面如此计算。

所以**真空振幅的对数导数**在扣除与 $\xi$ 无关的量后为 $R$，负对数的相对作用导数为 $-R$。未中心化时 (3) 是正二次型，中心化的随机变量无逐样本定号。若在上下半空间作同一改动，真实面概率的对数导数为 $2R$，面协方差的导数为 $-\mu^2\Omega^{-5}/8$。这可由 Wick 配对或 $\dot\Omega=\mu^2\Omega^{-3}/4$ 核对。去体积、动量截断时在上述局部配对上读这些式子。

## 两枚分离法向通量

条件协方差核为
$$
 G_D(x,t;y,s)=K_\mu(\sqrt{d^2+(t-s)^2})-K_\mu(\sqrt{d^2+(t+s)^2}).
$$
在水平分离区，$t,s\downarrow0$ 时两端各取一次法向导数给 $-2K_\mu'(d)/d=D_\mu(d)$。只要一端没有法向导数，连同水平导数一起都趋零。条件 Wick 展开中只剩 $\tfrac12(\partial_3\phi)^2$ 对应的两种交叉项，
$$
       D_\mu(d)(\Omega\xi)(x)(\Omega\xi)(y)+D_\mu(d)^2/2 .
$$
$\Omega^{-1}(d)=e^{-\mu d}/(2\pi d)$，作用 $\mu^2-\Delta_P$ 得 $\Omega(d)=-D_\mu(d)$。而 $(\Omega\xi)$ 的协方差为 $\Omega/2$，故上式恰为 (1) 末行。极限在分离紧集光滑积分后的二次空间取。确实 $G_D$ 系数及其水平导数任意阶一致收敛，$P_t\xi$ 及其固定阶导数在水平平滑窗下的任意有限矩一致有界，可用两端 Fourier 级数传递。另可从给定 $\xi$ 的 OU 生成元推得同一式。其法向局部型为
$$
        e_x(F,G)=\tfrac12 E[(D_xu_F)(D_xu_G)]
$$
其中 $D_x$ 是相对于 $\xi$ 的函数导数。按有限 Fourier 模式的 Gaussian 分部积分，取全平面权一即生成 $P_t$ 的二次量子化。以分离支撑计算 $-L_f W(g,0)$，只有 $(\Omega\xi)^2$ 能把导数跨到另一端，给同样的 (1)。

按两次 Gaussian 分部积分，任一平滑面柱 $U$ 满足
$$
          E[C_{33}(x,y)U]=\tfrac14 D_\mu(d)\,E[D_xD_y U] .
$$
用于 $U(t)$ 和 $R$，得到
$$
 \begin{aligned}
    B_\mu(t,d)&=-\tfrac12\mu^2 D_\mu(d)P_{2t}(d),\\
    E[C_{33}(x,y)W(q,t)]&=-\tfrac18\mu^2 D_\mu(d)(\Omega^{-2}P_{2t})(d),\\
    E[C_{33}(x,y)R]&=-\tfrac1{16}\mu^2 D_\mu(d)\Omega^{-3}(d)
        =-\frac{\mu(1+\mu d)e^{-2\mu d}}{64\pi^2d^3}.               \tag{4}
 \end{aligned}
$$
这里 $P_t$ 非负，由 $P_t(d)=-\partial_t[e^{-\mu\sqrt{d^2+t^2}}/(2\pi\sqrt{d^2+t^2})]$。又 $\Omega^{-3}(d)=e^{-\mu d}/(2\pi\mu)$ 由 $\Omega^{-1}$ 的质量导数给出。因此 (4) 各项在分离处均严格负。积分第三行即 (2)，因为 $\int_0^\infty (1+x)e^{-2x}dx=3/4$。另一方面
$$
   b_\mu(r)=2\mu^4 K_\mu(r)^2
      =\frac{\mu^4 e^{-2\mu r}}{8\pi^2 r^2},\qquad
   \int b_\mu(r)\,d\mathfrak m(\mu)=r^{-6},\quad
   \int\sqrt{b_\mu(1)}\,d\mathfrak m(\mu)<\infty .
$$

## 二次权的接触差

直接计算 (4) 首行的二次矩。$d^2D_\mu(d)$ 的 Fourier 变换为 $\Delta_p\sqrt{\mu^2+|p|^2}=\omega^{-1}+\mu^2\omega^{-3}$，$\omega=\sqrt{\mu^2+|p|^2}$。在分布意义也无额外原点项，可对 $\Omega^{-1}(d)$ 作两次分部积分，乘 $d^2$ 后小圆边项消失。由极坐标，
$$
 \begin{aligned}
 -\int |y|^2 B_\mu(t,|y|)\,d^2y
     &=\frac{\mu^2}{4\pi}\int_\mu^\infty
                   (1+\mu^2/u^2)e^{-2tu}\,du\\
     &=\boxed{\ \frac{\mu^2 e^{-2\mu t}}{8\pi t}
            +4\pi\int_t^\infty (r-t)r b_\mu(r)\,dr\ } .            \tag{5}
 \end{aligned}
$$
第二项以 $u^{-2}$ 积分一次分部即得。这里与[伸缩通量 (6)](../energy/trace.md)相差第一项。

它正是应力的局部改进项。对 $q$ 和 $\xi$ 先光滑化，计算 $D_0 W(q,0)$ 时常数项和一次项 $q(0),\nabla q(0)$ 都为零。余下
$$
    \int q(y)\Omega(y)(\Omega\xi)(y)\,d^2y
                   +\tfrac14\Delta q(0)\xi(0).
$$
第二项由 $\tfrac18\Delta_P{:}\phi^2{:}$ 给出。对 $U(t)$ 有 $D_0 U(t)=-2\mu^2(P_{2t}\xi)(0)$。在 $2e_0(W(q,0),U(t))$ 中，额外项为
$$
     \boxed{\quad
      -\tfrac{\mu^2}{2}(\Omega^{-1}P_{2t})(0)
                    =-\frac{\mu^2e^{-2\mu t}}{8\pi t} .
         \quad}                                                     \tag{6}
$$
这里仅指平面函数二次型按该点取密度的配对，先取固定 $t>0$ 后撤另一端的光滑化，核均能如此取值。加回 (6) 恰好从 (5) 恢复迹的真值。按 $d\mathfrak m$ 平均，(6) 为 $-2\pi/(3t^3)$，所保留的迹项为 $\pi/(3t^3)$。这解释了 (2) 中的三倍。

## 与实际切线的间隔

* 自由标量的短距磁维数为 $1/2$，$\phi^2$ 具有恰好一次的短距量纲，二阶导数仍在应力阶。此例缺乏[镜奇消去](../energy/cancellation.md)使用的严格余量。直接套用其无接触伸缩式会漏掉 (6)。
* 按轴距一的二点作磁归一后，二点为 $e^{-\mu(r-1)}/r$，伸缩 $e^s$ 把 $\mu$ 送到 $e^s\mu$。质量测度确实伸缩不变。取两枚非零非负紧支光滑磁窗 $f,g$，使两支撑间距大于一，令 $G$ 是归一场这两个窗的二点矩。逐距离积分得到
$$
       \int\dot G\,d\mathfrak m
         =-\frac{64\pi^2}{3}
              \iint\frac{f(x)g(y)}{|x-y|}\,d^3x\,d^3y<0 .
$$
故 [07 的平衡 (2)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md)在一项分离磁矩上就失败。归一后的短距矩在大质量端还会发散，违背实际切线的紧性及统一滑动幂。应力表达在磁单位变动时相应除以磁振幅平方，所以 (1)–(6) 不受这个归一选择影响。

因此由正 OU 能量、真实平面条件独立和单纯的伸缩不变性，不能单独推出分离权的相反符号。额外接触的排除和跨轨道平衡仍有实质作用。
