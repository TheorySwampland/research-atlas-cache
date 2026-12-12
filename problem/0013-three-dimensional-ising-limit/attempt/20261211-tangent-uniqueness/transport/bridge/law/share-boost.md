# 虚推进内点的纵动量份额可双向延拓

Lacia，t16v，2026-12-12。采用[混合份额 (1)–(3)](share.md)、[记录 (1)–(3)](record.md)及 t16x [模群和两楔](../../../../20261211-ising-kac-fold/modular/wedge.md) 的候选前提。这里将一枚磁词腿置于严格虚推进内点，以半圈换腿取得纵动量份额两个符号的指数衰减。两次使用两常数定理，保留指数严格为正即可。

## 结论

$C,D$ 现在**都在严格右楔**，均为有界平移光滑局域元，允许随记录列变化，共同紧支撑及每个固定阶平移导数范数共同有界。$U_z$ 为实轴上 $(u,v,x)\mapsto(e^{-z}u,e^z v,x)$ 的推进，$D_z\Omega=U_z D\Omega$ 在 $0\le\Im z\le\pi$ 取真空腿的半圈延拓。写
$$
        Z_i=\chi(b) f(Y)v_i,\qquad
        \chi(B)=\exp[-(\log B-c)^2],\qquad c\in\mathbb R .
$$
$f$ 固定光滑紧支。任意固定宽度的对数 Gaussian 同样适用。采用份额稿 (1) 的乘子核，置
$$
   \begin{aligned}
     F_i(z;t,y)&=\langle b Z_i,C_t e^{iyb}U_z D\Omega\rangle,\\
     M_i(z;\xi)&=
          \big\langle\mathcal F_i(z),\,
                  \mathbf1_{\alpha,\beta>0}
                       \alpha^{n+i\xi}\beta^{n-i\xi}\big\rangle .
   \end{aligned}                                                    \tag{1}
$$
这里 $C_t$ 为纵移，$\mathcal F_i$ 在 $t,y$ 两实变量取 Fourier 系数，$n\ge6$。对每个紧集 $K\Subset\{0<\Im z<\pi\}$，存在 $d_K>0$ 使
$$
  \boxed{\qquad
     \limsup_i\ \sup_{z\in K}|M_i(z;\xi)|
          \ \le C_K(1+|\xi|)^N e^{-d_K |\xi|}
                         \qquad(\xi\in\mathbb R).
      \qquad}                                                       \tag{2}
$$
故严格内点上，$\log(\alpha/\beta)$ 的加权读数在实轴两侧均有开条带的延拓。原来[混合份额 (2)](share.md)只给一个方向。这里不声称 $d_K$ 可在 $K$ 逼近边界时一致取正。

## 图上盖及份额乘子

分解 $\chi$ 到 $B\asymp 2^j$ 的带上定义 (1)，靠共同的任意多项式衰减求和。各带也可把 $\alpha,\beta$ 的正半轴幂先除以 $(\alpha\pm i)^{2n}$、$(\beta\pm i)^{2n}$，把分母在测试端预先消去，见份额稿。只用限制在正支的逆核时两种符号都可。所用衰减只需二幂带的上确界，因为源的 $b$ 变量无须求导。特别，当将 $\chi(B)$ 改成 $\chi(e^{-s}B)$，$|\Im s|\le\pi$ 时，全部二幂带的费用至多增加 $C e^{N|\Re s|}$。在复参数的赋值中，请将所写的解析因子放在标量配对外或第二槽，第一槽用其共轭。

为说明下文的共同常数，在 $R^{-1}\le b\le R$ 带、实推进量模至多 $\log R$ 时，份额稿所用测试半范数至多付固定 $R$ 幂。实推进的平移导数与支撑直径有此上盖，$u$ 余量至少为常数乘 $R^{-1}$。[移频探测器 (2)](detector.md) 的类空分离阈值仅用几何支撑上盖和 $u$ 余量倒数的多项式，纵向小转移的费用同样如此。图插值与各二幂求和均保留固定多项式。对于任一平移光滑真空腿，$U_z D\Omega$ 及各固定阶动量图在闭条带至多按 $e^{N|\Re z|}$ 增长，可先作实推进 Gaussian 磨光后由两个边的普通正图取三线，见[零旋转 (1)–(2)](rotation.md)。于是
$$
            |M_i(z;\xi)|\le C(1+|\xi|)^N e^{N|\Re z|}
                                  \qquad (0\le\Im z\le\pi).         \tag{3}
$$
内部全纯，边上可取连续值。需要的所有核在平移导数后可用固定一次可积上盖，故下文的移线在点波配对中有效。

## 正向

对 $z=s+i\pi$，$U_{s+i\pi}D\Omega=U_s D^\sharp\Omega$，第二算子是对楔元，$D^\sharp=J D^* J$。由份额稿 (2)，在 $\xi>0$ 时有
$$
      \limsup_i |M_i(s+i\pi;\xi)|
          \le C (1+\xi)^N e^{N|s|} e^{-\pi(1-2\gamma)\xi}.
$$
在实边只用 (3)。将 $M_i$ 乘 $e^{-z^2}$，以两条边的调和测度给 $\log$ 上盖，先在每个固定 $\xi$ 送 $i$，用共同上界及反向 Fatou 即可。也可用平移导数及推进磨光后的一致估计。于是正向在内点至少保留 $(1-2\gamma)\Im z$ 的指数，中心依赖吸入常数。

## 反向的实区间

先假设存在一个有界实开区间 $I$，使 $C$ 与实推进后的 $D_s$ 在 $s\in I$ 时，支撑的每一对点都严格类空，且
$$
                          u_C>u_{D_s}.                             \tag{4}
$$
固定 $I_0\Subset I$，有非空内部。置 $\xi=-\lambda,\ \lambda\ge1$。对 $s\in I$，在 $C$ 使用份额稿的**下**半面乘子 $m^-_\lambda$，在 $D_s$ 使用**上**半面乘子 $m^+_\lambda$。分母仍用导数预消。把正支换成这两枚完整乘子，误差不超过 $C(1+\lambda)^N e^{-\pi\lambda}$，因两个负支各有该幂。由核支撑，只须 $t\le0,\ y\ge0$，故 (4) 保证 $C_t,D_{s,y}$ 依然类空，可以调换。把两枚完整乘子再换回原正支。于是
$$
   M_i(s;-\lambda)
       =M_i^{\mathrm{rev}}(s;-\lambda)
                       +O((1+\lambda)^N e^{-\pi\lambda}) ,
               \qquad s\in I.                                     \tag{5}
$$
右边以 $\langle bZ_i,D_{s,y} C_t\Omega\rangle$ 为输入，仍用同一对 $(\alpha,\beta)$ 权。这个右式对全实 $s$ 都有 (3) 型上盖。

取 $a>0$，$G_\lambda(w)=\sqrt{\lambda/(2\pi a)}\,e^{-\lambda w^2/(2a)}$。在 $s\in I_0$ 对 (5) 作 $G_\lambda$ 的实卷积，右端仍可积遍全轴，超出 $I$ 的误差至多
$C_a(1+\lambda)^N e^{-c_{I_0,I}\lambda/a}$。接着在反序读数中对每个实卷积点 $w$ 用共同实推进 $U_{-w}$。原来推进的 $D_w$ 回到 $D$，内侧真空腿变为 $U_{-w} C\Omega$。$U_{-w}$ 保持 $Y,v_i$，将源纵窗换为 $\chi(e^{-w} B)$，外面的 $b$ 多一个 $e^{-w}$。两个纵移量同时缩小为 $e^{-w}$ 倍，正支幂多出 $e^{-2nw}$。没有因 $\lambda$ 引入额外模因子。用 $\mathcal I_i(\,\cdot\,,\,\cdot\,;\chi)$ 表份额稿 (1) 正向读数，第一槽是外算子，第二槽可直接写内真空腿。故反序卷积等于
$$
 \int_{\mathbb R} G_\lambda(s-w)e^{-(2n+1)w}
       \mathcal I_i(D, U_{-w} C\Omega;\chi(e^{-w}\,\cdot))\,dw .
                                                                    \tag{6}
$$
这里的正向首频是 $\beta$，次频是 $\alpha$。将 $w$ 下移至 $\mathbb R-i\pi$。唯一需要移的算子腿 $U_{-w} C\Omega$ 在允许的上半条带中。纵窗及总因子在此带全纯，图增长由首节控制。$G_\lambda$ 的额外模因子为 $e^{\pi^2\lambda/(2a)}$。到达另一侧后内腿是 $U_{-\Re w} C^\sharp\Omega$，可用混合份额稿的正向估计。固定 $\lambda$ 后，(3) 给可积上盖，先送 $i$。取 $a$ 满足
$$
                   \pi^2/(2a)<\pi(1-2\gamma)
$$
就有某个 $c>0$ 使
$$
     \limsup_i \big|(G_\lambda*M_i)(s;-\lambda)\big|
                   \le C_a(1+\lambda)^N e^{-c\lambda},
                            \quad s\in I_0 .                        \tag{7}
$$
这里的主次选择重要。先固定足够大的 $a$ 支付半圈，实轴上破坏次序的尾仍然是严格指数。无需让未磨光的同一局域元在两楔都有有界代表。

## 移入内点并撤磨光

记卷积为 $J_i(z)$，在内点以 $M_i(z+t;-\lambda)$ 对 $G_\lambda(t)$ 积分。它在闭带有 (3) 型上盖，常数对 $\lambda\ge1$ 一致。在每个内紧集上，实边 $I_0$ 的调和测度有严格正下界。对 $e^{-z^2}J_i(z)$ 再用两常数定理，得每个内紧集 $K'$ 上
$$
         \limsup_i\sup_{z\in K'} |J_i(z)|
                    \le C_{K'}(1+\lambda)^N e^{-c_{K'}\lambda}
$$
其中 $c_{K'}>0$。这里与正向相同，可按固定 $\lambda$ 取内点正规子列，边界上盖用反向 Fatou 传入，再由内紧集的局部一致收敛取上确界。

取半径 $\rho>0$ 使 $K$ 的闭 $2\rho$ 邻域仍在条带中。则
$$
 \begin{split}
 \int_{-\rho}^{\rho}G_\lambda(v)J_i(z+iv)\,dv
  &=\int_{t^2+v^2<\rho^2}
           G_\lambda(t)G_\lambda(v) M_i(z+t+iv;-\lambda)\,dt\,dv\\
  &\quad +O\big(C_{K,a,\rho}(1+\lambda)^N
                                       e^{-\rho^2\lambda/(4a)}\big)\\
  &=(1-e^{-\rho^2\lambda/(2a)}) M_i(z;-\lambda)
        +O\big(C_{K,a,\rho}(1+\lambda)^N
                                       e^{-\rho^2\lambda/(4a)}\big).
 \end{split}
$$
末行是圆平均值性质。这样撤去磨光不会用到实轴上高阶导数增长的估计，证明了有 (4) 时的反向结论。

## 撤去几何条件

对任意给定 $C,D$，先取充分负的有界 $s$ 区间使第一坐标的严格次序成立。再将 $D$ 沿 $v$ 正移 $l$，取 $l$ 在足够大的一个固定闭区间，推进后的 $v$ 坐标都严格大于 $C$ 的，故 (4) 及其类空性成立。由前节，这个 $l$ 区间上已得反向估计，常数可共同取定。

令 $D=\tau_{v_0 e_v}(D_0)$，$v_0>0$ 小，$D_0$ 仍紧含右楔。推进内点上有
$$
    U_z D_l\Omega
        =e^{i e^z(l+v_0)b}U_zD_0\Omega .
$$
此处 $D_l$ 指原算子的物理纵移。实 $l\ge0$ 时上式由共轭关系及条带唯一性得到，右侧还对 $\Im(e^z(l+v_0))>0$ 的复 $l$ 全纯。对于 $z\in K$，可取含从 $0$ 到所选闭区间的共同小复邻域，指数是收缩且保持平移动量图。故 (3) 型上盖仍然成立。将已得严格指数的闭区间视为此邻域的一条内缝，用两常数从缝传至 $l=0$。若只取缝内一条更短闭段，$l=0$ 所见调和测度仍严格为正。由此得 (2)。

本页给谱份额的解析性。尚未证明推进本身能越过 $\Im z=\pi$，也未比较两个实轴混合读数。
