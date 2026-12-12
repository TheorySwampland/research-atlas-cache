# 仅保留内部长度的双向强极限

本端 ising-c4-07，Lacia。采用[径向投影 (1)](projection.md)、[单轴临界通道 (4)](channel-limit.md)、[严格内部 (3)–(4)](channel.md)、[角束变换 (2)–(3)](beam.md)和[高端无逃逸 (2)–(5)](escape.md)及各自候选前提。固定同一实际切线，取 $0<x<y$。下面的输入允许来自全内部空间，不要求其在单磁波内。

## 极限

沿用前稿的等距 $\mathcal K_{h,x},\mathcal G_x$。记
$$
    L_h(y,x)=\mathcal K_{h,y} R_{\frac12\log(y/x)}^h\mathcal K_{h,x}^*,
       \qquad L(y,x)=\mathcal G_y e^{-(y-x)b\Lambda^2/2}\mathcal G_x^* .
$$
则
$$
 \boxed{\qquad
       L_h(y,x)\longrightarrow L(y,x),\qquad
       L_h(y,x)^*\longrightarrow L(y,x)^*
                     \quad\text{强算子收敛}.
       \qquad}                                                      \tag{1}
$$
极限只含内部长度和两端的归一横向 Gaussian。特别任意弱收敛输入的正向像也弱收敛到相应的极限像。此处没有得到算子范数收敛，不能对仅弱收敛的输入直接传递平方范数。

## 单轴的正反向

置 $\epsilon_u=h/(\sqrt2 u)$，
$$
      S_h(y,x)=U_{\epsilon_y}T_{\frac12\log(y/x)}^h U_{\epsilon_x}^*,
           \qquad S(y,x)=e^{-(y-x)\mathcal Q/2} .
$$
由[闭端通道 (4)](channel-limit.md)有 $S_h(y,x)\to S(y,x)$ 强。同样有 $S_h(y,x)^*\to S(y,x)$ 强，说明反向证明中改变的部分。

单轴抵达闭端时 $T_t^{\eta,h}$ 的伴随就是把 $P$ 换为 $-P$ 的同一演化，由紧水平谱带输入输出的配对和收缩扩展。严格内部的反向方程由[推进坐标 (2)–(3)](channel.md)将 $J$ 项反号，推进参数从 $\epsilon_y$ 增大，时长为 $\log(y/u)/(2\eta)$，$u$ 从 $y$ 减至 $x$。此时 $dU_{\epsilon_u}/dt=-2i\eta J U_{\epsilon_u}$ 恰消去反号后的一次项，方程和耗散为
$$
  \partial_u\langle\psi,Z_h(u)\rangle
     =\frac1{2\eta}(C_{\epsilon_u}+\kappa E_{\epsilon_u})(\psi,Z_h(u)),
   \quad
    \|Z_h(x)\|^2+\frac1\eta\int_x^y
             (C_{\epsilon_u}+\kappa E_{\epsilon_u})[Z_h(u)]\,du
             \le\|Z_h(y)\|^2 .
$$
同一弱图核、能量下半连续和极限能量等式给 $\kappa>0$ 的强极限 $e^{-(y-x)(\mathcal Q+\kappa b)/2}$。比较 $\kappa=0$ 与 $\kappa=1$ 时，按[闭端稿 (4) 证明](channel-limit.md#从任一固定正时刻出发)把初端乘子换为 $e^{y L_{\epsilon_y}/(1+\eta)}$，末端为 $e^{-x L_{\epsilon_x}/(1+\eta)}$，$L_\epsilon=b-\epsilon^2a$。两者在固定 $|L_\epsilon|$ 截断内有界，且 $e^{-xb/2}e^{-(y-x)b/2}e^{y b/2}=1$。相同时长的比较坐标改为 $u'=y(u/y)^\eta$，其导数仍为 $\eta\epsilon_u/\epsilon_{u'}$。其余能量截断不变。故伴随也有上述强极限。

两向另有以下局部结论。若输入强收敛且在初端满足 $|L_\epsilon|\le C$ 的谱支撑条件，则在任一方向、沿对应时间段，输出 $W_h^{\rm ax}(u)$ 满足
$$
    E_{\epsilon_u}^{1/2}\chi(hp_{\epsilon_u}) W_h^{\rm ax}(u)
          \longrightarrow b^{1/2}\chi(ub) W^{\rm ax}(u)
                     \quad\text{于 }L^2([x,y];\mathcal H)          \tag{2}
$$
对任意紧支连续窗 $\chi$ 成立。这是[无逃逸 (2) 的证明](escape.md#正-x-起步的局部能量)去掉 $\sqrt{\alpha_h}$ 乘子后的结论，严格比较波初端有界乘子和 $E_{\epsilon'}$ 能量取等两步均适用于任意这样的输入。上段的时间反向不改变两项能量各自取等的论证。

## 归一化和投影

记 $A_{h,u}=\sqrt{\alpha_h(hp_{\epsilon_u})}$，极限乘子为 $A_u=(4\pi u b)^{1/4}$。$\Pi_{h,u}=\mathcal K_{h,u}\mathcal K_{h,u}^*$ 是用归一角权后的正交投影，因而与 $p_{\epsilon_u}, E_{\epsilon_u}$ 谱对易。确实搬回原物理坐标，后两个算子为水平动量模和能量的固定倍，均与旋转及角权对易。由[角束变换 (2)](beam.md)，
$$
 \begin{aligned}
        L_h(y,x)&=A_{h,y} S_h(y,x) A_{h,x}^{-1}\Pi_{h,x},\\
        L_h(y,x)^*&=\Pi_{h,x}A_{h,x}^{-1} S_h(y,x)^* A_{h,y}.
 \end{aligned}                                                       \tag{3}
$$
首式按等距定义，第二式先用于紧 $h p_{\epsilon_y}$ 窗。初值先取 $a,b,|k|$ 在固定有界段且 $b$ 一致离零的任意向量 $F$，这是稠密条件。其初端 $h p_\epsilon$ 在正紧段且 $|L_\epsilon|$ 有界。故两式中入口的 $A_{h,x}^{-1}\Pi_{h,x} F$ 或 $A_{h,y}F$ 均有正紧段支撑及强极限，并满足 (2) 所用初值条件。前者使用[投影极限 (1)](projection.md)和 $\Pi_{h,x}$ 保持 $h p_{\epsilon_x}$ 支撑；只需 $u|L_\epsilon|\le hp_\epsilon$，不要求它保持单轴动量。

在末端乘任意 $\chi(hp_\epsilon)$，$\chi$ 光滑紧支于 $(0,\infty)$。则所有归一乘子都在紧段内一致有界并强收敛，(3) 给正反两个方向的截断后强极限。相应的全时间 $E_{\epsilon_u}^{1/2}$ 局部强极限由 (2) 得到，因为投影也和该乘子谱对易。各时间的 $\Pi_{h,u}$ 在时间二次空间强趋 $\Pi_u$，由逐时刻强收敛及支配收敛即可。

说明截断后的极限就是所需算子。由 Gaussian 卷积，
$$
    S(y,x)\mathcal G_x f
              =(x/y)^{1/4}\mathcal G_y e^{-(y-x)b\Lambda^2/2}f .
$$
故 $A_y S(y,x)A_x^{-1}\Pi_x=L(y,x)$，反向由同一等式的伴随，读作 $\Pi_x A_x^{-1}S(y,x)A_y=L(y,x)^*$。整个计算可先在固定正紧 $b$ 段上进行。于是沿正向、反向的局部极限轨道分别为
$$
   \mathcal G_u e^{-(u-x)b\Lambda^2/2}\mathcal G_x^* F,\qquad
   \mathcal G_u e^{-(y-u)b\Lambda^2/2}\mathcal G_y^* F .
$$

## 去截断

原径向收缩 $R_t^h$ 与其伴随均有[无逃逸 (3)](escape.md)的耗散上盖。对伴随把径向实指数反号，因初始可取固定 $h p$ 紧段，按同一封顶和局部 Fourier 梯度极限即可。反向的积分在 $u$ 从 $y$ 到 $x$ 时取正向长度。初始范数平方是 $\|\Pi_{h,x}F\|^2$ 或 $\|\Pi_{h,y}F\|^2$，已收敛到所列极限轨道的初始范数平方。

按[无逃逸 (4)–(5)](escape.md)将能量先乘 $\chi(hp_\epsilon)$。所需的局部 $E_{\epsilon_u}^{1/2}$ 像强收敛已由 (2)、(3) 证明，故角倾斜的平方代价仍收敛为 $1/(2u)$ 乘局部范数平方，恰抵消极限 Gaussian 的横向导数。在两个方向上，内部长度热流的积分耗散都等于各自初末范数平方之差。可取同一 $\chi$ 在全部 $u b$ 的极限支撑上为一，因 $F$ 的 $b$ 支撑是正紧段。故两份末端范数的上极限均不超过对应极限的范数。配合紧段强收敛取得无截断强收敛。最后用收缩将 $F$ 扩展至全空间，证 (1)。
