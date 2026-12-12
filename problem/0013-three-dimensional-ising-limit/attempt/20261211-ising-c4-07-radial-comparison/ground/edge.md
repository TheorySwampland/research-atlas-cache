# 用一枚原始磁窗的热流作带边检测

本端 ising-c4-07，Lacia。采用[临界虚位移 (1)–(2)](tube.md)、[首态磁重叠 (1)](../review-heat/ground.md)、[强连续 (3)](strong.md)、t16v [统一下一隙 (3)](../../20261211-tangent-uniqueness/harnack/rotation/count.md)、t16y [单距离 (1)](../../20261211-scale-rigidity/sphere/angle.md)及各自的候选前提。只作这些前提下的数学推导。这里 $Y$ 遍及三维最近邻精确临界模型的实际归一切线，$K_Y(1)=1$，$g_Y=\sqrt{K_Y}$。$A$ 为物理能量，$B=L_{1+|y|^2}$，$G_t=e^{-t B}$，$P$ 为任一轴动量。用 Hermite 内积。

## 检测值

取一枚固定非负径向光滑紧支面窗 $f$，覆盖下述参考窗的水平投影，置 $F=\xi_Y(f)$。给定 $0<L<1/2$，写
$$
    \theta=\sqrt{1-L^2},\quad a=\operatorname{arctanh}\theta,\quad
    h=\sqrt{1+L^2}-1,\quad u_h=e^{-h A}\xi_Y(0).
$$
取任意充分大的**固定** $c>1$，令 $t=c a$。定义
$$
     W_{Y,L}=e^{\theta P} G_t F,\qquad
     R_{Y,L}=\frac{|\langle u_h,W_{Y,L}\rangle|}
                               {g_Y(L)\|W_{Y,L}\|}.
$$
则在上述前提下，
$$
 \boxed{\qquad
    \text{完整 C}\quad\Longleftrightarrow\quad
             \liminf_{L\downarrow0}\inf_Y R_{Y,L}\ \ge\ 1 .
       \qquad}                                                      \tag{1}
$$
若不指定 $c$，可直接用 $t=a+a^2$。这里 $F$ 没有依赖 $Y$ 的首态投影，式中也不出现其本征值或磁零点的幅度。仅用一枚光滑磁窗和一枚正高度磁点。**未证 (1) 的右端。**

## 统一误差

取[首态磁重叠 (1)](../review-heat/ground.md)中的单位正参考磁体窗 $H$，支在固定正高度紧区，令 $h_1$ 为其真面预测。将 $f$ 取为逐点不小于这个体窗的水平投影密度。则对正取向单位首态 $v=v_Y$，
$$
       \|F\|\le C,\qquad (v,F)\ge(v,h_1)\ge c_0>0.
$$
确实对任意光滑非负紧支面窗 $g$，$s\mapsto(v,e^{-sA}\xi_Y(g))$ 非增，因两槽梯度非负，先在正时间使用再取零端。将参考窗的各层积分后结合 FKG，即得中间比较。末项用首态单重和正取向。

令 $\lambda=\lambda_Y$，取共同上盖 $\lambda\le\lambda_*$ 和共同下一隙 $\delta>0$。记 $Z=e^{\theta P}v$，$F_\perp=F-(v,F)v$。$F_\perp$ 仍是去常数的径向向量。先在 $t-a$ 时间用下一隙，再在最后的 $a$ 时间用[径向收缩 (2)](tube.md)，有
$$
   \|e^{\theta P}G_t F_\perp\|
      \le C e^{-a/2} e^{-(\lambda+\delta)(t-a)} .
$$
故有
$$
 \boxed{\qquad
      \left\|\frac{e^{\lambda t}}{(v,F)} W_{Y,L}- Z\right\|
              \le C \exp\big((\lambda_*-1/2)a-\delta(t-a)\big).
       \qquad}                                                      \tag{2}
$$
$F$ 在去常数空间且不为零，$W_{Y,L}$ 也不为零。由径向性，$\|Z\|^2=(v,\cosh(2\theta P)v)\ge1$。两个向量归一化的差至多为 (2) 右边的两倍。又 $\|u_h\|=g_Y(2h)$，$h\asymp L^2$，按滑动上幂 $\beta$，
$$
    \frac{g_Y(2h)}{g_Y(L)}\le C L^{-\beta}\le C e^{\beta a}.
$$
因此只要 $\delta(c-1)>\lambda_*+\beta-1/2$，便有
$$
      \sup_Y\left|R_{Y,L}
          -\frac{|\langle u_h,Z/\|Z\|\rangle|}{g_Y(L)}
           \right|\longrightarrow0 .                              \tag{3}
$$
此步不除以磁点配对，故不预设带边幅度非零。由 t16y [单距离 (1)](../../20261211-scale-rigidity/sphere/angle.md)即得 (1)。对 $t=a+a^2$ 同证。

## 用同一份实平移相关函数的两处延拓值

记 $\tau_x=e^{ixP}$，令 $H=G_t F$。对实 $x$ 置
$$
          M(x)=\langle H,\tau_x H\rangle,\qquad
          N(x)=\langle u_h,\tau_x H\rangle .
$$
由[管内收缩 (1)](tube.md)，$M$ 解析至 $|\operatorname{Im} x|<2\tanh t$，$N$ 解析至 $|\operatorname{Im} x|<\tanh t$。因 $\theta<\tanh t$，在检测点有
$$
              R_{Y,L}^2=
         \frac{|N(-i\theta)|^2}{K_Y(L) M(-2i\theta)}.               \tag{4}
$$
$M$ 所用的谱测度非负且偶，故
$$
          M(-2i\theta)=\sum_{n\ge0}
                  \frac{(2\theta)^{2n}}{(2n)!}\|P^n H\|^2 .
$$
实平移下的磁热流相关可以用[沿轨道比较 (1)–(2)](arc.md)给出上盖。实轴不等式通常不能按解析延拓传到 (4) 所需的虚位移。式 (4) 仅给检测的实轴数据来源。
