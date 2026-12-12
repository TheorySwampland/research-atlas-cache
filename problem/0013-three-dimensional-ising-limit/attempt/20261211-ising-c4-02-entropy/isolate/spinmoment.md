# 交叉抛物线荷给出的磁自旋图

ising-02（t17d），Lacia。用[偏心点 (1)](cap.md)、[三阶余量 (1)](cubic.md)、[有限截止 (1)](cut.md)的三维最近邻精确临界 Ising 模型、单条实际切线及候选上游。换轴使用 07 [内部标架](../../20261211-ising-c4-07-radial-comparison/global/angle.md#内部表示)中正质量的静止自旋相位，另用本端[奇扇区角尾 (1)](../front/angular.md)及[高质量壳 (2)](../pencil/annulus.md)的实际单磁实现。前三篇和 07 标架、质量壳的 Git blob 为 abb81122、6609c623、c7573c6b、ace32825、ad507f90。只需逐质量的标架公式，不用 07 偶扇区中的共同伸缩密度。

## 混合范数

用 $u=t-x,\ v=t+x,\ 4ab=k^2+M^2$，$k$ 为横动量。记 $M>0$ 为输出内部质量，$S$ 为整数静止自旋，$\kappa=\Lambda^2$，$m$ 为输入磁质量，$J$ 是单磁嵌入。置
$$
       \psi_d=\Psi(id e_0),\quad A=Q_+,\quad B=Q_-,\qquad
       f_t(m)=e^{-tm^2}.
$$
对 $0<\sigma\le1/2$，有下盖
$$
 \boxed{\begin{split}
       \|B^\sigma A\psi_d\|^2
         \ \ge\ C_\sigma\,d^{2-2\sigma}
          \int_0^\infty \frac{e^{-d^2/(2t)}}{t^{3-2\sigma}}\,
          \left\|\min(\sqrt M,t^{-1/4})\,|S|^{2\sigma}
                              \kappa J f_t\right\|^2dt .
 \end{split}}                                                       \tag{1}
$$
允许无穷值。$C_\sigma>0$ 与 $d,X$ 无关。此处只在右边读取正质量部分。

在正向标架写 $A=b(Y^2+\kappa)$，$Y=i\partial_k$，则
$$
       \psi_d(b,k)=e^{-db-dk^2/(4b)} J f_{d/(4b)} .
$$
作用 $A$ 后所有非零自旋行都等于
$$
            b e^{-db-dk^2/(4b)}
                        P_j\kappa J f_{d/(4b)},\qquad j\ne0 ,
                                                                    \tag{2}
$$
因为纯横导数部分只在磁自旋零行。换到反向坐标 $a,k$，令 $b=(M^2+k^2)/(4a)$。由空间反射交换两条光线和 07 标架公式，(2) 先换固定重数反射，再乘
$$
            R(k,M)^j,\qquad R(k,M)=\frac{k-iM}{k+iM}.
$$
允许 $j$ 整体变号，不影响以下估计。确实反侧由时间反射定义，也等于保持横坐标的纵空间反射作用于正侧，因为余下的楔模共轭保持 $A$。质量变量的谱可任意，$da\,dk/a$ 与 $db\,dk/b$ 正好一致。这里度量的两光坐标与常用 $2ab=M^2+k^2$ 差共同常数，转轴的静止角关于横动量 $k$ 的相位相同。

在反向标架，$B=a(Y_-^2+\kappa_-)$，其中 $Y_-=i\partial_k$ 在 $a$ 固定时微分，内部二阶矩与该微分强对易。因此可先在 $\|B^\sigma\cdot\|^2$ 中只留 $a^{2\sigma}|Y_-|^{4\sigma}$，再逐个质量及非零自旋读。固定 $a,M,j$ 时，(2) 在未乘 $R^j$ 以前是 $k$ 的偶函数 $F(k)$。当 $\sigma=1/2$，微分 $R^j F$ 并除去相位后，$F'$ 是奇函数，相位导数乘 $F$ 是偶函数，相位导数的模为 $2M|j|/(M^2+k^2)$。若总微分有限，这一步可先在质量及自旋紧带、$k$ 对称紧段内使用弱导数。故
$$
    \||Y_-|^{2\sigma}(R^j F)\|^2
      \ \ge\ C_\sigma (|j|/M)^{4\sigma}
                                      \int_{|k|\le M}\|F(k)\|^2dk .
                                                                    \tag{3}
$$

对于 $0<\sigma<1/2$，左边等于正常数乘
$$
       \iint\frac{\|R(k)^jF(k)-R(l)^jF(l)\|^2}
                         {|k-l|^{1+4\sigma}}\,dk\,dl .
$$
由平移的 Plancherel 等式及一维缩放即可，允许无穷。将 $(k,l)$ 同时换成 $(-k,-l)$ 后平均分子，利用偶性和 $R(-k)=\overline{R(k)}$，配方得下盖
$$
          \sin^2(j(\arg R(k)-\arg R(l)))\|F(k)\|^2 .
$$
在 $|k|\le M$，取 $l-k$ 在 $[c M/|j|,2c M/|j|]$，$c$ 为固定充分小的正数。由上面的相位导数公式，此正弦平方有共同正下界。对 $l$ 积分得 (3)。

将 (3) 乘 $a^{2\sigma}$，换回 $b$，在 $|k|\le M$ 有 $a^{2\sigma}/M^{4\sigma}\ge (4b)^{-2\sigma}$。故下盖为常数乘
$$
    \int_0^\infty b^{1-2\sigma}e^{-2db}
        \left\|\min(\sqrt M,(b/d)^{1/4})|S|^{2\sigma}
                                   \kappa J f_{d/(4b)}\right\|^2db ,
$$
因为在 $|k|\le M$ 上积分 $e^{-dk^2/(2b)}$ 与 $\min(M,\sqrt{b/d})$ 可比。现在用 $t=d/(4b)$，得到 (1)。

## 由盘的一个附加上盖取得临界图

按[三阶稿](cubic.md)记 $q_1,q_2$，取 $\eta=\psi_d$。若某个 $d>0$ 在一列 $c\downarrow0$ 上满足
$$
     \Gamma_{D_c}(d)
            \le K_X(2d)+2c q_1+2c^2 q_2+O_d(c^3),
$$
则由该稿 (1)，本稿 (1) 的右边在 $\sigma=1/2$ 有限。这里只得到正热时内紧段上的二次可积性，未由一枚固定 $d$ 的上盖直接去掉热时零端的指数。

另设某个 $\theta>5/7$ 使在所有实际切线上有共同的
$$
      \Gamma_{D_c}(1)
         \le K_X(2)+2c q_1+2c^2 q_2+C c^{2+\theta}
                                         \quad(0<c<c_0).           \tag{4}
$$
左边的点距仍是 $d=1$，盘直径为 $1/c$。则对每个 $z>0,\ j\ge1$ 得
$$
   \boxed{\qquad
       \left\||MS|^{1/2}\kappa J[(m^2+z)^{-j}]\right\|<\infty ,
       \qquad}                                                      \tag{5}
$$
常数可对 $X$ 和 $z$ 正紧段一致。证明时可先把 $\theta$ 减到小于一。固定 $5/14<\sigma<\theta/2$。由有限截止稿 (1) 后的分带结论，得到 $d=1$ 的 $\|B^\sigma A\psi_1\|^2$ 共同上盖。各单侧指数矩的共同性由偏心点稿 (1)–(2)。通过单位变换，任意 $d$ 有
$$
                 \|B^\sigma A\psi_d\|^2
                            \le C_\sigma d^{2+2\sigma}K_X(2d).
$$
两枚抛物线荷的量纲均为长度，亦可由实际单位更换 $c\mapsto cd$ 的截锥模包含得到。以 $d=\sqrt T$ 放入 (1)，读 $T\le t\le2T$，得到
$$
     \int_T^{2T}
         \|\min(\sqrt M,T^{-1/4})|S|^{2\sigma}\kappa J f_t\|^2dt
                                \le C T^3 K_X(2\sqrt T).
$$
用热积分表示预解式，在 $T\le1$ 段以 Cauchy 和 $\beta<3/4$ 求和，$T\ge1$ 段由 $e^{-zt}$ 支付。于是对 $u=\kappa J[(m^2+z)^{-j}]$ 有
$$
                   \|\min(\sqrt M,1)|S|^{2\sigma}u\|\le C_{z,j}.
$$
可以先取有界的联合质量、自旋投影，再放宽投影使用闭性。热积分在 $\kappa$ 图内成立，由单磁长度支撑的 Gaussian 分带。

在 $M\le1$，$|S|$ 为整数的绝对值，已够 (5)。在 $M\ge1$ 用本端高质量壳稿 (2)，有 $\|M^{1+a}u\|\le C_{a,z,j}$ 对每个 $0<a<2/3$。取 $a$ 充分接近 $2/3$，则
$$
                         \frac1{2(1+a)}+\frac1{4\sigma}<1 .
$$
联合谱上的 Hölder 即给 (5)。本页 (4) 是未证的充分条件，不由真实盘的一阶推出。也未证明单独的 (5) 足够给出 Comparator C。
