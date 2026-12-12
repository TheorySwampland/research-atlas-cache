# 一份归一磁波的速度和真长度

Lacia，ising-c2-08。沿用[磁投影的两端 (1)–(5)](source.md)的三维临界 Ising 模型和候选前提。复参数采用[共轭虚度稿的恢复步骤](phase.md#正实读数的恢复)。下面的两份磁参数在复点取**同一个值**，故使用全纯双线性配对。实公式只涉及单位向量的一阶导数、真实位置方差和一枚磁预解波。

## 单次检验

用 $H=M^2$、$\partial=z\,d/dz$、$R_z(u)=(u^2+z)^{-1}$、$U_z=JR_z$、真实长度 $\Lambda=\sqrt\kappa$。对正实 $z$ 取单位波 $f_z=U_z/\|U_z\|$。有
$$
 \boxed{\qquad
         \|\Lambda f_1\|^2\ge8\|\left.\partial f_z\right|_{z=1}\|^2
             \quad\text{在每枚实际切线上成立}
            \quad\Longrightarrow\quad \text{完整 C}.
 \qquad}                                                            \tag{1}
$$
等价地，右侧是 $8$ 倍的 $H/(1+H)$ 在单位磁波 $f_1$ 上的方差。完整 C 成立时每条切线在 (1) 取等，见下文。因此只要求达到归一磁波的速度阈值。这里未证明实际模型达到此阈值。

写真实剪切矩 $A_X(z,s)=2\int r^{-2}d\Gamma_{z,s;X}(r)$，$P_z=\int R_z^2d\rho_X$，$N_z=\int R_z^3d\rho_X$，$Q_z=\int R_z^4d\rho_X$。定义
$$
      G_X(z)=z^2\left(\frac{Q_z}{P_z}-\frac{N_z^2}{P_z^2}\right),
       \qquad
      F_X(z)=G_X(z)-\frac{z A_X(z,z)}{8P_z}.
$$
在 $z>0$，$G_X(z)=\|\partial f_z\|^2$，因为 $\partial U_z=-z J R_z^2$，剔除在原单位波上的投影即得。同一表达式为 $u^2/(u^2+z)$ 在 $R_z^2d\rho_X/P_z$ 下的方差。由剪切二阶矩公式，$8F_X(z)=8\|\partial f_z\|^2-z\|\Lambda f_z\|^2$。对于任一固定 $0<\theta\le\pi/2$，还有充分条件
$$
       \boxed{\qquad
              \Re F_X(e^{i\theta})\le0
                   \qquad\text{在每枚实际切线上成立}.
              \qquad}                                               \tag{2}
$$
特别允许单点 $z=i$。取 $A_X(i,i)$ 时，左槽为 $U_{-i}$，不能改成 $U_i$ 的长度平方范数。正实的剪切矩资料已足够恢复此数。

## 严格正回归

记
$$
   R=\frac{zN_z}{P_z},\qquad p=2-2R,\qquad
   \delta=3+\partial\log N_z,\qquad
   r=\delta-2e,\qquad b=e-(\delta-p).
$$
这里 $R$ 没有下标，用于区别预解函数。$e,E,V$ 同[最佳比例稿](variance.md)。在每条切线上、每个正实 $z$ 有
$$
 \boxed{\begin{aligned}
     2F_X(z)&=R b
          =R(V+b^2)
                  +\partial\left(G_X(z)-\frac{z A_X(z,z)}{2P_z}\right),\\
     R(V+b^2)&=\frac z{16P_z}
       \big\|(H+z)^{1/2}
           \big(\kappa U_z+8H JR_z^3-4p J R_z^2\big)\big\|^2 .
 \end{aligned}}                                                     \tag{3}
$$
证明时 $\delta=3-3zQ_z/N_z$，$e=\delta/3-A_X(z,z)/(4N_z)$，代入给 $2F=Rb$。$p$ 与最佳比例 $\delta-e$ 的差为 $b$，所以第二行就是一次投影的勾股式。为证明第一行的余式，用 $D=\delta-p=\partial\log R$ 及 $\partial r=E-e$，得到
$$
 \begin{aligned}
       Rb&=RE-\partial(Rr)+(\partial R)r-\partial R ,\\
       (\partial R)r&=R D(\delta-2e)
                =R(b^2-e^2)+\partial(2R-R^2).
 \end{aligned}
$$
两式相加，$E-e^2=V$，原函数为 $R-R^2-Rr=G_X-z A_X(z,z)/(2P_z)$，即证。

若完整 C 失败，取 02 [普通回归压力](../../20261211-ising-c4-02-entropy/front/balance.md)的同一 $\mathfrak m$。$R$ 有共同正下盖且 $R\le1$。$b$ 绝对可积见磁投影稿 (2)，$V$ 可积见最佳比例稿 (2)，故 (3) 的有界连续原函数有可积导数。用 02 [端点平衡](../../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)，
$$
     2\int F_X(1)\,d\mathfrak m(X)
           =\int R(V+b^2)\,d\mathfrak m
           \ge c\int e_X(1)\,d\mathfrak m>0 .                        \tag{4}
$$
这里及下文只在已经相减的读数上使用无穷总量回归。式 (4) 证明 (1)。反之在整场尺度固定点，$e=0$，$\delta$ 为常数，$R$ 为常数，故 $b=0$，得到 (1) 的等号。

## 一个非实相位

$F_X(z)$ 的显式式子在 $z\ne0,\ |\arg z|\le\pi/2$ 上连续、内点全纯且有共同上盖。在单位圆的这一段，$Q_z,N_z$ 都有普通上盖；$A_X(z,z)$ 用共轭虚度稿的图上盖。要核对的是 $P_z$ 的下盖。写 $z=e^{i\psi}$，$0\le\psi\le\pi/2$，则
$$
    \Re\frac{e^{i\psi}}{(u^2+e^{i\psi})^2}
       =\frac{2u^2+(u^4+1)\cos\psi}{|u^2+e^{i\psi}|^4}.
$$
右端处处非负，在固定的磁质量正紧带上有正下盖。由磁谱的共同累计上下盖可选这样的带，使其中的磁质量有共同正下盖。负相位用复共轭。这一特定组合恰好不需要对 $N_z$ 除法。又
$$
         F_X(a z)=F_{X^{[\sqrt a]}}(z)\qquad(a>0)
$$
由正实换单位和全纯延拓成立，故得整个所用角域的共同上盖。

对任意给定 $X$，若 (2) 在全部切线上成立，则 $\Re F_X(e^w)$ 在 $|\Im w|=\theta$ 的两边均非正。由于有界，条带最大值原理给整个条带都非正。具体可在有限矩形先减去 $\epsilon\cosh(c\Re w)\cos(c\Im w)$，$0<c<\pi/(2\theta)$，再依次送矩形长度到无穷和 $\epsilon\downarrow0$。于是 (1) 的前件成立。这个证明不需要复点的中心积分本身存在。

若希望只在原格回归端比较相位，可在 (2) 省去逐点条件，改用
$$
    \int|\Re F_X(e^{i\theta})|d\mathfrak m(X)<\infty,\qquad
    \int\Re F_X(e^{i\theta})d\mathfrak m(X)\le0 .
$$
确实条带中线的 Poisson 公式、上下边的共轭性给
$$
       F_X(1)=\int_{\mathbb R}
             \frac{\operatorname{sech}(\pi v/(2\theta))}{2\theta}
                                     \Re F_X(e^{v+i\theta})\,dv .
$$
由相似换元与绝对可积性，左右在不变测度下积分相同，与 (4) 矛盾。若只有该相位的正部可积，先对两部分各用 Tonelli，并用 $F_X(1)\in L^1(\mathfrak m)$，即可知负部也可积。没有借用任意给定的磁权概率替代这份回归测度。

## 一条切线的严格反向界

只问给定切线 $X$ 自身是否伸缩固定，可以在一个尺度上直接判断。对每个 $z>0$ 有
$$
 \boxed{\quad
    z\|\Lambda f_z\|^2\ \le\
        2G_X(z)+3\int_0^\infty e^{-v/2}G_X(ze^v)\,dv .
    \quad}                                                          \tag{5}
$$
**任意一个** $z$ 取等，当且仅当这条切线的整场律固定。右侧只用磁二点，不需要知道磁维数。若二点已是纯幂，右侧正是 $8G_X(z)$。因此在二点纯幂、整场未固定的情形，每个尺度严格低于 (1) 的阈值。

事实上 (3) 中原函数为 $4F_X-3G_X$。令 $J_X(z)=R(V+b^2)$，则
$$
                \partial F_X-\tfrac12 F_X
                       =\tfrac34\partial G_X-\tfrac14 J_X .
$$
两函数在整个正轴有界。取以 $\log z$ 为起点的未来积分，边界项在无穷端消失，对 $G_X$ 的导数分部即得
$$
      2G_X(z)+3\int_0^\infty e^{-v/2}G_X(ze^v)\,dv
          -z\|\Lambda f_z\|^2
               =2\int_0^\infty e^{-v/2}J_X(ze^v)\,dv .
$$
右边为零则 $V$ 在未来整段为零，按[实轴刚性](variance.md#固定一条轨道)得固定。反之固定点的 $e=E=0$ 且 $R$ 恒定，故 $J_X$ 为零。尚未证明所有实际切线都在 (5) 取等。
