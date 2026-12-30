# 单个有界图投影的窄能量判据

ising-03，Lacia。版本 1，2026-12-12 UTC。使用[能量内函数 (1)–(3)](hardy.md)、[回归平均](cost.md#回归平均的版本)及其候选输入。固定三维最近邻、单位耦合、精确临界、零场无限体积自由态的[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。取单位距二点为一的任意实际磁切线 $X$，用磁场自身网。下面未证明需要的上盖。

## 判据

预先固定任意实 $g\in C_c^\infty(-1,1)$，$\int g=1$。令

$$
 \begin{gathered}
   f_\epsilon(E)=\epsilon^{-1}g(\log E/\epsilon),\qquad
       v_\epsilon=v_{f_\epsilon},\\
    W_X(E)=2\pi\int (E^2-m^2)_+^2\,d\rho_X(m),\qquad
    P_X(\epsilon)=
             \langle v_\epsilon,(2R_X-1)v_\epsilon\rangle .
 \end{gathered}
$$

沿用[能量稿](hardy.md)的时空动量，$v_\epsilon$ 是单磁波 $f_\epsilon(E)|\mathbf P|^2$，$R_X$ 为整个未来锥真空图第一块，$0\le R_X\le1$。对每个 $X$，$P_X=\lim_{\epsilon\downarrow0}P_X(\epsilon)$ 存在于 $\mathbb R\cup\{+\infty\}$，与 $g$ 无关。若

$$
                \boxed{\qquad P_X\le0
                  \quad\text{对每枚实际切线 }X,\qquad}              \tag{1}
$$

则完整 C 成立。只用 $\epsilon$ 的任意趋零子列即可，包括逐切线不同的子列。读数仅需 $R_X$ 本身。$\|v_\epsilon\|^2\sim\epsilon^{-1}W_X(1)\int g^2$，因此若在单位向量上读 $2R_X-1$，(1) 要求的是相对于 $\epsilon$ 的上极限非正。

等价地，以下对全部 $X$ 成立就足够。在每个 $X$ 上存在一列 $\epsilon\downarrow0$、沿该列趋零的数 $a_\epsilon\ge0$，对任意有限个未来锥内实时间面磁指数酉的词及其任意复线性组合 $A$，

$$
   2|\langle v_\epsilon,A\Omega\rangle|^2
       \le(\|v_\epsilon\|^2+a_\epsilon)
                       (\|A\Omega\|^2+\|A^*\Omega\|^2).
                                                                    \tag{2}
$$

这是[图变分 (2)](probe.md#变动切线上的图测试)取 $\lambda=1$。误差必须在所有词及系数上一致。

## 逐点极限

令 $W_{\rm s}$ 为标准部分的对应轴谱。若 $W_{\rm s}(1)<W_X(1)$，则 $P_X=+\infty$。若相等，$W_{\rm s}(1)>0$，以 $N$ 表[能量内函数](hardy.md)，则

$$
 \boxed{\displaystyle
   \frac{2\pi P_X}{W_X(1)}
      = (L\log W_{\rm s}(e^{\,\cdot}))(0)
             +\frac1\pi\int_{\mathbb R}
                      \frac{\|N(u)-N(1)\|^2}{(u-1)^2}du .}          \tag{3}
$$

$L$ 为符号 $\xi\tanh(\pi\xi/2)$ 的算子，物理侧按能量稿 (3) 读。特别地

$$
       \frac{2\pi P_X}{W_X(1)}
                     \ge (L\log W_X(e^{\,\cdot}))(0),              \tag{4}
$$

非固定切线一律严格。

证明先处理标准部分的平方差。若 $\rho_{\rm s}\ne0$，按能量稿 (1)，取 $F_\epsilon=f_\epsilon O$，负半轴补零。正时间投影的核为

$$
      \Pi F(u)=\tfrac12 F(u)+\frac{i}{2\pi}
                         \operatorname{pv}\int\frac{F(v)}{u-v}dv .
$$

用正时间频率积分加入 $e^{-\eta t}$ 再送 $\eta\downarrow0$ 可直接验证。对固定的 $u\ne0,1$，在充分小 $\epsilon$ 时 $u$ 离开 $F_\epsilon$ 的支撑，故

$$
       [\Pi,N]F_\epsilon(u)
                 \longrightarrow
          \frac{i O(1)}{2\pi}\frac{N(1)-N(u)}{u-1}.
$$

若 (3) 的积分无限，用 Fatou 即得平方差项趋于正无穷。若有限，写 $n=N-N(1)$，则

$$
      \|n F_\epsilon\|^2
         \le C\int_{|u-1|<C\epsilon}
                       \frac{\|n(u)\|^2}{(u-1)^2}du\to0 .
$$

所以 $\Pi(n F_\epsilon)$ 可略去。另有
$|\Pi F_\epsilon(u)|\le C/(|u-1|+\epsilon)$。
支撑的固定倍外用一次范数，固定倍内用 $F_\epsilon$ 的一致 $O(\epsilon^{-1})$ 上盖及导数 $O(\epsilon^{-2})$ 上盖，在对称长度 $C'\epsilon$ 内扣去 $F_\epsilon(u)$ 即可。对 $n\Pi F_\epsilon$ 支配收敛，得

$$
        2\|[\Pi,N] F_\epsilon\|^2
           \longrightarrow \frac{W_{\rm s}(1)}{2\pi^2}
                \int_{\mathbb R}\frac{\|N(u)-N(1)\|^2}{(u-1)^2}du .
$$

标量项由实 $g$ 给

$$
  \langle F_\epsilon,(2\Pi-1)F_\epsilon\rangle
   =\frac1\pi\iint f_\epsilon(u) f_\epsilon(v)
      |O(u) O(v)|\frac{\sin(\varphi(u)-\varphi(v))}{u-v}\,du\,dv ,
$$

其中 $\varphi=\arg O$。由[能量稿 (3)](hardy.md#上半平面解析延拓)，商在 $(1,1)$ 连续，故趋于 $W_{\rm s}(1)(L\log W_{\rm s}(e^{\,\cdot}))(0)/(2\pi)$。第一项若 $W_X(1)-W_{\rm s}(1)>0$，则为正的 $\epsilon^{-1}$ 阶。若为零，则标准外质量在 $(0,1)$ 为空，$W_X(E)-W_{\rm s}(E)=O((E-1)^2)$ 于单位能量邻域，故该项趋零。若 $\rho_{\rm s}=0$，则全部读数就是 $\|v_\epsilon\|^2$。合并即得 (3)。

若 $W_X(1)=W_{\rm s}(1)$，(3) 第一项比 (4) 右侧多出

$$
      \int_{\mathbb R}
         \frac{\cosh t}{\pi\sinh^2 t}
                         \log\frac{W_X(e^t)}{W_{\rm s}(e^t)}\,dt .
$$

非负，且只要标准外磁质量非零就严格正。若两份磁质量相同，(3) 的平方差积分为零则 $N$ 是常向量，按[能量稿末节](hardy.md#常向量的后果)即得整场尺度律。因此非固定点有 (4) 的严格性。

## 从一个能量到全体实际切线

令 $l_X(x)=\log W_X(e^x)$。由质量换元，

$$
      l_{\sigma_t X}(x)=l_X(x-t)+3t-\log G_X(e^t).
$$

由质量双侧幂和分部，$W_X(E)\asymp E^4 S_X(E)$，其中 $S_X(E)=2\pi\rho_X([0,E])$。下盖只须保留 $m<E/2$。$l_X'$ 一致有界且一致 Lipschitz。确实 $W_X$ 的 Euler 导数至两阶均由 $C E^4 S_X(E)$ 上盖，二阶按几乎处处读，一阶用紧支连续核，随切线在紧段连续。故 $(Ll_X)(0)$ 有界且随切线连续，近零取对称二阶差，远处用一致一阶界。按[整锥稿的原函数](cone.md#两端聚点)，它是 $X\mapsto (J*l_X')(0)$ 的轨道导数，$\widehat J(\xi)=\tanh(\pi\xi/2)/\xi$。对于仅有 $C^{1,1}$ 的 $l_X$，先在 $x$ 作光滑紧支近似单位，此式两端在紧段收敛且极限导数连续，故仍逐点成立。

若有非固定切线，取 02 [原格回归 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)的非零测度。由 (1)、(4) 该轨道导数在全部非固定点严格负，正部为零，按回归的单侧平衡其积分只能为零，矛盾。故每枚切线均已固定。按 07 [有限阶共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[题面量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)即得完整 C。
