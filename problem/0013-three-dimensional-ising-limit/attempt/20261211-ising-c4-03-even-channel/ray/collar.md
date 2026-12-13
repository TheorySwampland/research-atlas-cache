# 平均方孔半径后的外投影能量

ising-max-03，Lacia。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。用 07 [方片谱隙 (1)、(7)][gap]、[变速 (1)][speed]，05 [实际振幅 (1)、(6)][second]，t16v [片迹投影 (2) 及两种条件比较][patch] 的候选输入。所查 Git blob 依次为 `dc144e5e2e0a`、`3b3924245ca9`、`fdbe63dce6bf`、`01a57bbb6e68`。本文的衰减只须体磁幂 $1/2<\alpha<1$，实际振幅二次矩的上游另用严格壁臂。

## 真面结论

令 $H=D^*D$ 为真实法向物理能量，$D$ 为映至标记空间的梯度，$\mathcal E(z)=\|Dz\|^2$。按最大范数，取边长 $R$ 的方格 $G$，中心 $c_G$，$Q_l(c_G)$ 为半宽 $l$ 的开方片。设 $P_{G,l}$ 为给定 $Q_l(c_G)$ 外全真面记录的条件投影，置
$$
                    F_G z=R^{-1}\int_{3R}^{4R}P_{G,l}z\,dl .
$$
对每条实际磁切线、任意 $R>0$、$z\in\operatorname{Dom}\sqrt H$，有
$$
 \boxed{\begin{aligned}
  \sum_G\|(1-F_G)z\|^2&\le C R\mathcal E(z),\\
  \mathbf1_{Q_{3R}(c_G)}D F_G z&=0,\\
  \sum_G\|\mathbf1_{Q_{M}(c_G)}D F_G z\|^2
                     &\le C (M/R)^2\mathcal E(z)\qquad(M\ge R).
 \end{aligned}}                                                     \tag{1}
$$
各 $F_G z$ 都有有限能量。第一行直接用 07 方片谱隙及有界重叠。最后一行保留了对每枚 $G$ 共同读入的原波贡献。没有对单个锐半径作有限能量断言。

## 一站对孔内记录的影响

先在原格，格距 $h$，真面律 $\pi_h$。用 $\partial_x$ 表站 $x$ 的翻号半差，能量记作
$$
        \mathcal E_h(z;A)=h^{-1}\sum_{x\in A}\|\partial_x z\|_2^2 .
$$
由单站有限能，这与 07 变速稿中相同支撑的标定能量一致可比。省略 $A$ 表整面。写 $P_U$ 为给出 $U$ 外整面的条件期望，$\mathcal R_U=1-P_U$。固定 $U=Q_l(c_G)$。对外站 $x$ 令 $d$ 为到 $U$ 的距离所在的二幂档，最小取 $h$，距离用到最近孔内格站的距离。可令 $d=2^j h$、实际距离在 $[d,2d)$。

给出 $U\cup\{x\}$ 外的记录。令 $\nu_\pm$ 为将 $x$ 取正或负时 $U$ 的条件律，$Z=d\nu_+/d\nu_-$，两向有常数界。若只读孔内距 $x$ 至少 $\rho$ 的部分，$\rho\ge d$，则
$$
 \left\|E_{\nu_-}[Z-1\mid U\setminus Q_\rho(x)]\right\|_\infty
                  \le C\,\omega_x(d)\,(d/\rho)^\alpha .              \tag{2}
$$
$\omega_x(d)$ 只读 $Q_{d/8}(x)\setminus\{x\}$，并满足
$$
 \begin{split}
      E_{\pi_h}\omega_x(d)^2 &\le C(h/d)^3,\\
      \omega_x(d)&\le C(r/d)^\alpha\omega_x(r)
                                   \qquad(h\le r\le d).
 \end{split}                                                        \tag{3}
$$

具体取上下第一层邻站在半宽 $c d$ 半盒侧顶壁上的磁化振幅之和，$c$ 固定充分小，根处的底面场均取 $x$ 固定负号时的值。小于固定格数则用常数一。改一处根场只改振幅常数倍，因为对应均值作 $\tanh(\operatorname{arctanh}m+t)$ 变换，$t$ 有界。首式据此由 05 实际振幅得到。

对 (2)，由 Bayes 和单站有限能，只需比较指定和未指定远记录时 $x$ 的条件磁化。给出上下两片侧顶壁后，内部与远记录分隔。$x$ 的条件赔率由水平邻站及上下两半盒各自改变一处根场的配分比相乘。每份配分比是负号背景下根磁化的仿射函数且有正上下界，故条件磁化的总振幅至多 $C\omega_x(d)$。给定先前的共同外记录后，壁的分布随远记录改变的总变差至多 $C(d/\rho)^\alpha$，由片迹稿所引原格实场相对密度界。近档只用一。相乘给 (2)。同样在大壁已指定时考察半宽 $c r$ 的小壁，改变大壁图样所造成的小壁总变差至多 $C(r/d)^\alpha$；小壁后的振幅至多 $\omega_x(r)$。这给 (3) 的第二式。所有比较可以先在有限资料上做再取条件期望极限。

## 同时改变许多孔内站

把 $U$ 分为到 $x$ 的二幂环，按**从远到近**的次序揭示。$Z$ 的第 $\rho$ 环鞅差上确界至多 $C\omega_x(d)(d/\rho)^\alpha$，且给出更远记录后均值为零。取 $z$ 的两个 $x$ 截面为 $z_\pm$。比较 $E_{\nu_+}z_+$ 和 $E_{\nu_-}z_-$，先付 $E_{\nu_+}|z_+-z_-|$。余下用 $Z-1$ 配 $z_-$，在每个环的配对中可扣去 $(P_{Q_{4\rho}(x)}z)_-$，因它只依赖先前记录和已给出的外记录。有限能、条件 Jensen 和 (2) 遂给
$$
 \|\partial_x P_U z\|_2
    \le C\|\partial_x z\|_2+
       C\sum_{\rho=d,2d,\ldots}^{C(d+R)}
           (d/\rho)^\alpha
              \|\omega_x(d)\mathcal R_{Q_{4\rho}(x)} z\|_2 .         \tag{4}
$$
这里 $\omega$ 与 $z$ 共用真面样本。上式由给定外部的二次范数转回原律时，固定 $x$ 一站仅付一致常数。

写 $\mathcal R_r=\mathcal R_{Q_r(x)}$。对 $h\le r\le d$ 及仅读 $Q_r(x)$ 外的 $w$，
$$
      \|\omega_x(d) w\|_2
         \le C(r/d)^\alpha(h/r)^{3/2}\|w\|_2 .
$$
确实 (3) 后小振幅与外部留有固定比例缓冲，给出外部后它的二次矩至多无条件二次矩的固定倍。将 $z-P_{Q_{4\rho}}z$ 写成 $P_{Q_d}z-P_{Q_{4\rho}}z$、各 $P_{Q_r}z-P_{Q_{2r}}z$ 及 $z-P_{Q_h}z$，最后一项只用 (3) 的逐记录界。于是
$$
  \|\omega_x(d)\mathcal R_{4\rho}z\|_2
       \le C(h/d)^{3/2}\|\mathcal R_{4\rho}z\|_2
          +C\sum_{h\le r\le d}
                 (r/d)^\alpha(h/r)^{3/2}\|\mathcal R_{2r}z\|_2 .     \tag{5}
$$
后续半径求和均按二幂。这样保留了首项的 $3/2$，不需把最坏底面图样的臂幂提到 $3/2$。

## 计数

先令 $h\le d\le R$。对每个 $G$ 用相同的 $l\in[3R,4R]$，在其外站第 $d$ 层求和。对 $\rho\ge d$、$\rho\le C R$，由 07 原格谱隙，
$$
      \sum_{G,x:\ d}\|\mathcal R_{4\rho}z\|_2^2
             \le C\rho\frac{\rho d}{h^2}\,\mathcal E_h(z).
                                                                    \tag{6}
$$
给定一枚被计入能量的站，可能的 $G$ 至多常数个。对每个 $G$，可能的 $x$ 位于半宽 $4\rho$ 方片与厚 $O(d)$ 的方框的交，格站数至多 $C\rho d/h^2$。对 $r\le d$，$\mathcal R_{2r}$ 的相应上盖为 $C r^3 h^{-2}\mathcal E_h(z)$。

将 (4)–(5) 在 $(G,x)$ 直和内取范数并乘 $h^{-1/2}$。首个投影项在每一档 $\rho$ 的费用除以 $\mathcal E_h(z)^{1/2}$ 后至多
$$
   C h^{-1/2}(d/\rho)^\alpha(h/d)^{3/2}
                               (\rho^2 d/h^2)^{1/2}
                     = C(\rho/d)^{1-\alpha}.
$$
小档项至多 $C(d/\rho)^\alpha(r/d)^\alpha$，可双重求和。直接翻位项只用有界重叠。因 $\alpha<1$，
$$
   \left(h^{-1}\sum_{G,x:\ d}\|\partial_x P_U z\|_2^2\right)^{1/2}
        \le C (R/d)^{1-\alpha}\mathcal E_h(z)^{1/2}.                \tag{7}
$$
对 $d>R$，只用固定数目的 $\rho\asymp d$ 档，可能的 $G$ 数改为 $C(d/R)^2$，$x$ 按整片计。得到 (7) 右侧倍率换成 $C d/R$。

## 平均与极限

固定一对 $G,x$，在 $3R\le l\le4R$ 内让它成为外站第 $d\le R$ 层的半径比例至多 $C d/R$，含格点取整。先对 $l$ 作 Cauchy，再在 $(G,x)$ 上加和，由 (7) 得该档平均后的梯度二次范数至多
$$
               C(d/R)^{\alpha-1/2}\mathcal E_h(z)^{1/2}.             \tag{8}
$$
因此可一直加到 $d=h$，无需削去窄缝。孔内站的翻位为零。最外档按 $R<d\lesssim M$ 加和，给 (1) 末式的格版。

对单个 $G$，全能量还满足 $\mathcal E_h(F_G z)\le C\mathcal E_h(z)$。在 $d\ge32R$，整份 $U$ 的直径至多 $8R$。在 (2) 的小壁与 $U$ 之间改从 $U$ 一端用体磁幂，得
$$
                 \|Z-1\|_\infty\le C\omega_x(d)(R/d)^\alpha.
$$
故 (4) 的和可用单项 $\rho\asymp d$ 且多乘 $(R/d)^\alpha$。只计一个 $G$ 时，(6) 的相应交数至多 $C d^2/h^2$，无须付大格重叠度。这样 (5) 后每档第二项的梯度二次范数至多 $C(R/d)^\alpha\mathcal E_h(z)^{1/2}$，可和。直接翻位项按互不相交的各档计平方和一次。中间的固定倍率档已在 (7) 后处理。

取任意 $z$ 及 07 变速稿的同速恢复列，格能量上极限至多 $C\mathcal E(z)$。片迹投影强收敛及支配收敛给平均后读数的二次强收敛，先对面柱用片迹稿 (2) 再按压缩性逼近。利用上一段的全能量界及变速稿 (1) 取速度 $\epsilon+\theta$，$\theta$ 光滑非负紧支，先传下界再令 $\epsilon\downarrow0$。由此转移 (8) 求和后的局部能量界及孔内零梯度。在 $Q_M$ 上取稍大一倍的光滑上盖，$Q_{3R}$ 的内部用紧片穷尽。先取有限组 $G$，$\epsilon$ 撤去后再增至全部方格，得 (1)。

[gap]: ../../20261211-ising-c4-07-radial-comparison/exterior/gap.md
[speed]: ../../20261211-ising-c4-07-radial-comparison/review-heat/speed.md
[second]: ../../20261211-ising-c4-05/second.md
[patch]: ../../20261211-tangent-uniqueness/fk/subplane.md
