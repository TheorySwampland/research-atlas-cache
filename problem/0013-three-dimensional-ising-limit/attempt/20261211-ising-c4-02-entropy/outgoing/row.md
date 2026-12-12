# 把光轴的调制换成整锥的质量投影

Lacia，ising-max-02。沿用[两端平移 (1)–(4)](shift.md)、[共同投影 (1)–(7)](common.md)、[单轴 (1)–(6)](axis.md)在题定实际切线上的候选前提。另用[四根标架](../front/hankel.md#适配标架中的四个复点)和 t16v [相干大角 (3)](../../20261211-tangent-uniqueness/shell/stationary/arrival-line.md)（502462a7）。只在同一增广网中操作。以下构造一枚上半面解析收缩，其两条实半轴上的乘积可直接由整锥给出。也给出第二支额外保留部分的精确位置。

## 两套平移

置 $n=e_1$。沿用平移稿的 $A,B,\alpha,\mathfrak L,\mathcal D_n,X_n$，其中 $\alpha=p_1/r-r$。用 $\mathfrak F=L^2(dr;\mathcal I)$ 表全部 $\pm F$ 输入，含 t16v [相位 (2)](../../20261211-tangent-uniqueness/shell/arrival/inner.md)。$\mathcal I$ 为实际内部正质量空间 $\mathcal K$ 乘普通角行。$\mathcal U:\mathfrak F\to\mathfrak L$ 为上半面内函数 $U(r)$ 的乘法等距。输入中的 $\alpha$ 表示为
$$
         \alpha_0=A_1(r)-r=B_0-r A_0 .
$$
这里 $A_1(r)$ 是 t16v 的输入横向第一分量，$A_0=1-\cos\theta$，$\cos\theta$ 在每个静止角上表示双边角移位和其逆的平均。记普通角为 $m$，静止角为 $j$，把 $e_l$ 标为 $l=m+j$，$Le_l=e_{l+1}$。取
$$
       K=(1-L)/\sqrt2,\qquad K K^*=A_0,\qquad
       (\mathcal D_0 h)(s)=
          \frac1{\sqrt{2\pi}}K^*\int e^{-is\alpha_0} h(r)\,dr .
$$
则 $\mathcal D_0$ 是从 $\mathfrak F$ 到 $L^2(ds;\mathcal I)$ 的酉，且把 $r$ 上的负频 Hardy 空间送到 $s>0$。

确实平移稿 (4) 的核计算对 $B_0,A_0,K$ 一样适用。负向极限由该稿第一支的相位分部直接得到。正向极限需要证明
$\bigcap_{k>0} e^{-ik\alpha_0}H_+\mathfrak F=0$。交空间属于 $H_+$，约化 $\alpha_0$ 与质量 $M$，因为此处 $M$ 在 $\mathcal I$ 内与角算子及 $r$ 的 Fourier 变换对易。切到 $M\le N$ 且 $\alpha_0\ge\delta>0$，由实边
$$
          2M=2r\alpha_0+\alpha_0^2+(p_2/r)^2
$$
知 $r\le N/\delta$。Hardy 唯一性给零。$\alpha_0\le-\delta$ 同理。$\alpha_0=0$ 无谱，逐质量、逐 $r$ 用角测度即知。又 $K^*$ 有稠密像，按该稿满射步骤证毕。

将 $s$ 表示用下列 Fourier 核换到实 $\lambda$，
$$
              (2\pi)^{-1/2}e^{i s\lambda} .
$$
$\mathcal D_n,\mathcal D_0$ 经此换元后记为 $\mathcal E_n,\mathcal E_0$。两者均把 $\alpha$ 或 $\alpha_0$ 交织为 $\lambda$。于是
$$
            \mathcal J=\mathcal E_0\mathcal U^*\mathcal E_n^*
                     :L^2(d\lambda;\mathcal O)
                         \longrightarrow L^2(d\lambda;\mathcal I)     \tag{1}
$$
是乘法 $J(\lambda)$。两套平移把 $r$ 的负频空间送到 $\lambda$ 的正频空间，$\mathcal U^*$ 保 $r$ 负频。因此 $J$ 在上半面是收缩全纯函数。具体对 $f/(\lambda+i)$ 取 Hardy 延拓再乘 $z+i$，实边有界性由先除以 $1-i\epsilon z$ 的 Hardy 上盖恢复。这里的 $\mathcal J$ 专指 (1)。

## 初空间缺口

有精确等式
$$
 \boxed{\quad
    \mathcal J\mathcal J^*
        =1-\mathcal E_0\mathcal U^* X_n\mathcal U\mathcal E_0^*,\qquad
    \mathcal E_n^*\ker\mathcal J
        =(\Gamma_+\ominus\Pi_-)\mathcal H
                       \ \oplus\  (\Gamma_-\ominus\Pi_+)\mathcal H .
       \quad}                                                        \tag{2}
$$
右式在共同投影稿的四支表示下读，投影差以 $\ominus$ 记。首式由 $\mathcal E_n^*\mathcal E_n=1-X_n$。次式先取 $G$ 子空间与 $X_n^\perp$ 的交。标准项在每根有号质量线上只占 $m_{\rm signed}>0$ 对应的 $G$ 区段，它按直线参数是 $r$ 的真半轴。在交内要求该区段的零延拓只含非正 Fourier 频率，故由 Hardy 唯一性只能为零。两条线分别对两份 $G$ 标准项如此做，得到恰为右侧。反向由定义直接成立。因而要使 $\Gamma_\mp=\Pi_\pm$，充要条件是 $J(\lambda)$ 对几乎每个实参数单射。

## 实轴的标架

内部质量为 $M>0$，$a=\sqrt{2M}$。设 $\Pi_\pm$ 是整未来、过去标准投影。沿用单轴稿的 $\mathcal B$，以
$$
    (P_-^{\rm st}v)(M)=(\mathcal B v)(-M),\qquad
    (P_+^{\rm st}v)(M)=(\mathcal B v)(M)
$$
表示两枚从 $\mathcal K$ 到 $L^2(dM;\mathcal N_+)$ 的余等距。负号坐标里保留负号和两份反酉。置 $P_{\pm}^{\rm mass}$ 为 $M>0$ 延零到整轴后、在核 $e^{-isM}$ 下取 $\pm s>0$、再压回正质量的算子。定义
$$
       W_+=1-(P_-^{\rm st})^*P_+^{\rm mass}P_-^{\rm st},
       \qquad W_-=1-(P_+^{\rm st})^*P_-^{\rm mass}P_+^{\rm st}.      \tag{3}
$$
在第二根线允许用楔共轭搬回的等价固定重数坐标。上述质量压缩与常重数酉交换，故不影响 $W_\pm$。它们在非标准部分为一，在相应标准部分为另一个频率符号的压缩。特别二者均单射，后者只需质量正半轴支撑与 Hardy 唯一性。模伸缩坐标下静止角由常重数表示给出，两者与静止角的酉交换。可直接用整锥模群平凡化时 $S$ 与其对易，$C_+$ 将静止角反号而 $C_W$ 保持静止角来核对。

写 $b=p_2/r$，$u=b/\lambda$，$\lambda=\alpha_0\ne0$，此处 $b$ 为横坐标。对 $l\in\mathbb Z$ 置
$$
     d_l(u)=\frac{-i}{\sqrt\pi}
       \begin{cases}
          (u-i)^{-1}((u+i)/(u-i))^l,&l\ge0,\\
          (u+i)^{-1}((u-i)/(u+i))^{-l-1},&l<0 .
       \end{cases}
$$
令 $\mathcal P:\mathcal I\to L^2(dx;\mathcal K)$ 把 $e_l$ 送到 $\widehat d_l(x)$，$u$ 的酉 Fourier 核为负号，内部重数保持原样。这是酉，因 $d_l=d_0 ((u+i)/(u-i))^l$，由圆周坐标的 Jacobian 可知全体行正交完备。令
$$
  \boxed{\qquad
     J_*(z)=\exp\!\left(-\frac{i\,a |x|}{z}\right)\mathcal P J(z)
                           \qquad(\Im z>0).
       \qquad}                                                       \tag{4}
$$
左乘子用正自伴乘法 $a|x|$，上半面模至多一。因此 $J_*$ 是上半面收缩。实轴上有
$$
 \boxed{\qquad
       J_*(\lambda)J_*(\lambda)^*
                =1_{L^2(dx)}\otimes W_{\operatorname{sgn}\lambda}
                                \quad\text{几乎处处}.
       \qquad}                                                       \tag{5}
$$
特别实轴的 $J(\lambda)$、$J_*(\lambda)$ 均有稠密像。没有从稠密像推出单射。

### 计算两次换元

先将 $\mathfrak F$ 在 $(r,M,\varphi)$ 还原成未吸收相位的实际波。记 $q=\mathbf p/r$，光坐标 $b_0=(E-p_1)/2$。逐质量
$$
 q=(r+\lambda,b),\quad M=r\lambda+(\lambda^2+b^2)/2,\quad
         d\lambda\,db=|\lambda|\,dr\,d\varphi,\qquad
                   4 b_0=\lambda^2+b^2 .
$$
因此测度 $dr\,d\varphi/(2\pi)$ 变成 $d\lambda\,du/(2\pi)$。从 $U$ 的相位坐标还原时，负 $r$ 有一枚 $i$；与单轴 (2) 的 $e^{i\operatorname{sgn}(r)\pi/4}$ 相乘，在第一条线给同一个常数。第二条线同时反号及反酉，负正两段之比仍消掉，只改共同常数。按第一根线在 $\lambda>0$ 读取 $P_-^{\rm st}$，$\lambda<0$ 在第二根线读取 $P_+^{\rm st}$。固定 $\lambda,b$ 时 $M$ 是 $r$ 的仿射函数，$\lambda$ 为斜率。故线的高频投影在 $F$ 上的压缩正是 (3) 中被扣掉的那一项。换 $b$ 为 $u$ 的标度只依赖 $\lambda$。

说明这个读数在 $\mathcal E_0$ 坐标中的矩阵。$\mathcal E_0^*$ 先将 $\lambda$ 的函数作逆 Fourier，再以 $\mathcal D_0^*$ 代回。对紧支平滑标量 $g$ 及 $e_l$，结果在 $r$ 中即 $g(\alpha_0)K e_l$，可先同紧支测试配对。省略内部质量重数向量。标架的角系数为
$$
       e^{-ij\vartheta} e^{i(j-m)\varphi} T_{m,j}(r)^*
        =\left(\frac{1+i u}{1-i u}\right)^j
                    \eta_{\lambda,\operatorname{sgn}(l)b}(M)^{|l|},
       \qquad
       \eta_{\lambda,b}(M)=\frac{a+b+i\lambda}{a+b-i\lambda}.
                                                                    \tag{6}
$$
零行幂取一。这里普通角 $m=l-j$。因
$$
      e^{-i\vartheta}
       =\frac{2b_0+M+i r b}{2b_0+M-i r b},\qquad
      2b_0+M+i r b=(\lambda+i b)(r+\lambda-i b),
$$
前因子来自 $e^{-ij\vartheta}e^{2ij\varphi}$。余下 $e^{-il\varphi} T^*$ 由相干大角稿 (3) 的同一代数，对 $\lambda$ 两种符号都成立。

将 (6) 的 $l$ 行减 $l+1$ 行，乘 $1/\sqrt2$ 及角测度 $1/\sqrt{2\pi}$。略去共同静止角酉，得到
$$
       \begin{cases}
           d_l(u+a/\lambda),& l\ge0,\\
           d_l(u-a/\lambda),& l<0 .
       \end{cases}
$$
前因子是 $u$ 的函数，逐 $u$ 和 $W_\pm$ 可交换，可在两槽同时消去。$d_l$ 在 $l\ge0$ 时 Fourier 支在 $x\le0$，在 $l<0$ 时支在 $x\ge0$，由半平面极点或直接积分可见。故这两种平移在 Fourier 侧恰都是乘 $e^{-ia|x|/\lambda}$。把 (2) 首式搬到此坐标即得 (5)。上述相位和外测度计算可以先在有限角、正紧质量和非零 $\lambda$ 紧段进行，两边均为有界算子，再撤限制。

## 一个物理投影的检验

若在 (4) 的 $x$ 坐标中，$J_*(\lambda)J_*(\lambda)^*$ 与 $1\otimes J_{\rm mag} J_{\rm mag}^*$ 在任一条半轴几乎处处对易，则相应整锥标准投影约化单磁空间，且其标准部分上的模伸缩也约化该单磁投影。这里 $J_{\rm mag}$ 是实际单磁嵌入。理由是 (3) 的标量质量投影在 $L^2(\mathbb R_+,dM)$ 的对数酉变量中为
$$
                 P_\pm^{\rm mass}
                       =(1+\exp(\mp 2\pi D_M))^{-1},
                   \qquad D_M=-i\partial_{\log M}.
$$
例如在 $P_+$ 的核 $\tfrac12\delta+i(2\pi)^{-1}\operatorname{pv}(M-M')^{-1}$ 上换对数坐标，主值项的 Fourier 乘子为 $\tfrac12\tanh(\pi\xi)$。也可用正轴 Mellin 变换对负频积分作 Gamma 积分，两个半轴的比例为 $e^{2\pi\xi}$。谱投影 $\mathbf1_{\{1\}}(W_\pm)$ 正是非标准部分，内部开区间逐点一一对应模生成元。单磁投影逐质量可分解，对易向真实内部伸缩传回。$P_-^{\rm st}$ 中若用反酉共轭搬回，至多改变生成元的号。

若再有单磁空间在整锥上无非标准部分，则由[单磁约化判据](../glide/reduce.md)、[增广网范围](../ray/graph.md)可接本端的固定点条件。此处的两份前提均未证。涉及[原格选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)时要求对所有实际切线成立。
