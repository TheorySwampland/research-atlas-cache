# 二次时钟对易子在原始面磁指数上的伸缩读数

本端 ising-c4-07，Lacia。采用[物理速度的半阶以上 (1)](half.md)、[全权对易子 (2)](half.md)、[梯度轻微高矩 (1)](slope.md)、t16v [二次位置图 (1)](../../20261211-tangent-uniqueness/harnack/rotation/radial.md)、[封顶强图 (1)–(3)](../../20261211-tangent-uniqueness/shell/stationary/cap.md)、[通量高矩 (5)](../../20261211-tangent-uniqueness/harnack/rotation/flux.md)、t16x [逐槽强入口 (1)](../../20261211-ising-kac-fold/generator/strong.md)、[伸缩导子 (3)–(4)](../../20261211-ising-kac-fold/generator/velocity.md)及各自候选输入。本端[热流上确界 (1)](../exterior/ultracontract.md)给首态有界。以下固定一条实际切线，用双线性配对 $(u,z)=E[uz]$，复数按线性延拓。$A$ 为物理时间生成元，$B=D^*wD$，$w_y=1+|y|^2$，$Bv=\lambda v$，$v$ 为单位首态。写 $b=(A-a)v$，$a=(v,Av)$。

## 结论

取任意实光滑紧支面窗 $f$，令 $X_t=P_t\xi(f)$，$P_t=e^{-tA}$，$E_t=\exp(iX_t)$，$E_0=\exp(i\xi(f))$。$\mathcal B f=-\operatorname{div}(x f)$。有

$$
 \boxed{\begin{aligned}
   \lim_{t\downarrow0}\frac1{2t}\int_0^t
       \big((B-\lambda)E_s, b\big)\,ds
     &=(v,\mathsf D E_0),\\
       \mathsf D E_0
     &= i E_0\big(\xi(\mathcal B f)+V(f)\big).
 \end{aligned}}                                                     \tag{1}
$$

积分按零端的反常积分解释。因此若 $H b=2b$，$H=B-\lambda$，则必有

$$
                 (v,\mathsf D E_0)=(b,E_0)
                      \qquad\text{对全部 } f .                     \tag{2}
$$

这给出单频误差在磁指数上的读数，$E_0$ 无须有二次时钟能量。由[单插槽 (2)](slot.md)，右端中的 $(Av,E_0)$ 也可写成 $i\mathcal T_v(f;E_0)$，先对 Taylor 多项式，再按[强迹 (1)、(5)](trace.md)和指数矩取极限。本文不从 (2) 推回单频。

## 反对称型和一次链式法则

对 $U,Z\in\operatorname{Dom}B$，记

$$
  \mathcal C(U,Z)=(BU,AZ)-(AU,BZ).
$$

有

$$
  \mathcal C(U,Z)=
       \int k(y,z)(w_z-w_y)
        (D_yU D_z Z-D_z U D_y Z)d\nu .                            \tag{3}
$$

说明一般算子图上的合法性。由二次位置图，$\sqrt w D U,\sqrt w D Z$ 均在标记型域 $\mathscr V$。按[封顶强图 (2)](../../20261211-tangent-uniqueness/shell/stationary/cap.md)的证明，$a_y=\sqrt{w_y}$ 时，右侧提出两份加权梯度后的系数为 $a_z/a_y-a_y/a_z$。两半径相差大倍数时用[尺度比矩 (3)](../../20261211-tangent-uniqueness/harnack/rotation/radial.md)的严格超过一次的比值矩。其余位置系数至多 $C\min(1,|y-z|)$，一份位置差配原跳差，另一份用[跳率 (1)](../../20261211-tangent-uniqueness/harnack/rotation/rate.md)。故在反对称差合并后，绝对积分由两加权梯度的标记型范数积上盖。对封顶和未封顶权均如此。用该封顶稿 (1) 作两份预解近似，先对封顶的联合型按[交换子 (3)](frequency.md)计算，再按强图收敛传递；固定两份标记输入时可直接用上述绝对积分支配。得 (3)。

在 $s>0$ 固定时，$X_s,E_s,U_s=i E_s v$ 都在 $\operatorname{Dom}B$。其中 $X_s$ 是正高度紧支预测，有界壳代表和[通量高矩 (5)](../../20261211-tangent-uniqueness/harnack/rotation/flux.md)给 $E_s$ 的链式法则。乘上 $v$ 后还出现混合能量
$\int w D X_s D v\,dM$。按[交换子 (4)](frequency.md)的轻微重权，$v$ 的加权环上梯度平方乘任意一致高矩的记录量后期望至多为 $R^\epsilon$。而 $\int_{J_R} w|DX_s|^2dM$ 的各阶范数至多 $C_{s,j}R^{1-2p}$，由[通量高矩 (5) 的证明](../../20261211-tangent-uniqueness/harnack/rotation/flux.md)逐环估计，$p>1$。两份相乘求和即给所需二次性。故可用有界乘积链式法则对型域测试，识别其生成元。

于是 (3) 和 $DE_s=i E_s D X_s$ 给精确等式

$$
  ((B-\lambda)E_s,b)=\mathcal C(E_s,v)
                              =\mathcal C(X_s,U_s).                 \tag{4}
$$

首步用 $Bv=\lambda v$，且 $v$ 的 $a v$ 部分不贡献。次步在同一记录两位置的反对称差上逐点计算。$D U_s=i E_s Dv-v E_s DX_s$ 的后项与第一槽的 $DX_s$ 相消，故无需对 $A B E_s$ 或 $B A E_s$ 要求乘积域。

## 正高度的一次余项

置
$$
           R(s)=B X_s-A P_s\xi(w f).
$$
根据[传递初值 (5)](../review-heat/profile.md)所用的仿射刚体式及 t16x [逐槽强入口](../../20261211-ising-kac-fold/generator/strong.md)，

$$
    R(s)= 2s P_s\xi(\mathcal B f)
               +\int f(x)L_{|y-x|^2} u_s^x\,d^2x,\qquad
    R(s)/(2s)\ \longrightarrow\ \xi(\mathcal B f)+V(f)
                        \quad\text{于二次空间}.                    \tag{5}
$$

这里 $u_s^x$ 为正高度磁点预测。在每个离零的紧时间区间，$X_s$ 在 $B$ 图中可微。具体可在支撑正高度附近用共同分离壳的点预测代表，任一固定次数高度导数仍为壳上有界函数，差商余项在该上确界内一致趋零，见 t16w [点插入](../../20261211-conformal-locality/local/point.md)。由[强通量 (1)、(4)](../../20261211-tangent-uniqueness/harnack/rotation/flux.md)及固定近区通量上盖，$B$ 对支撑有共同正高度和紧区的这些预测有按输入上确界的二次上盖。因此可传递 $B$ 图导数，$X_s'=-A X_s$。也可以先仅在每个固定的 $U_s\in\operatorname{Dom}B$ 上把 $B$ 移到该槽。

代入 (4) 并对固定正高度求导，

$$
   \mathcal C(X_s,U_s)
       =(R(s),A U_s)+(R'(s),U_s).
                                                                    \tag{6}
$$

确实 $R'(s)=-B A X_s+A^2 P_s\xi(w f)$，后一项正与 $(B X_s,A U_s)$ 展开时出现的相应项配平。下文只使用乘积 $(R(s),U_s)$ 的导数，不需 $R'(s)$ 在零处的极限。


## 时间积分

有某个 $\theta<1$ 使

$$
             \|A U_s\|+\|U_s'\|\le C_{f,\theta}s^{-\theta}
                                  \qquad(0<s\le1).                 \tag{7}
$$

给出无权估计。由两张面磁差的谱上盖（[单插槽稿 (4) 后](slot.md#原记录与正高度坐标)），$\|A X_s\|\le C g_X(s)\le C s^{-\beta}$。因为 $s^2 a^2 e^{-2s a}\le C(1-e^{-2s a})$ 于 $a\ge0$，该估计只用磁窗增量的二次范数。另有

$$
       \left\|\int |DX_s|^2dM\right\|_{L^j(\pi)}
                           \le C_{j,f} s\, g_X(s)^2,\qquad j\ge1 .
$$

与[单插槽稿末段](slot.md)相同，$s$ 网格每格用当地正磁窗参考，在格内 $|D X_s|\le C_f s^2g_X(s)b_{s,i}$，当地质量预算 $O_j(1/s)$。在所有网格上，$s^2g_X(s)$ 还需乘确定因子
$C_f\sum_{k} (1+|i-k|)^{-2p}\mathbf1_{\{\operatorname{cell}_k\cap\operatorname{supp} f\ne\varnothing\}}$，
其中 $i,k$ 是单位格号，$p>1$。该因子的平方和至多 $C_f s^{-2}$，由离散卷积上盖。因此上述各阶界在全平面成立。由[梯度轻微高矩 (1)](slope.md)及 $M(P)$ 各阶矩，$\int|Dv|^2dM$ 在记录上有某个略大于一的矩。混合能量 $\int D X_s D v\,dM$ 二次范数因而至多 $C_f\sqrt s\,g_X(s)$。结合 $v$ 有界、$Av$ 二次可积，按乘积链式法则得到 (7)，可取 $\theta=\beta$。

在 $0<\epsilon<t$ 上积分 (6)，得

$$
 \int_\epsilon^t\mathcal C(X_s,U_s)ds
   =(R(t),U_t)-(R(\epsilon),U_\epsilon)
           +\int_\epsilon^t (R(s),A U_s-U_s')\,ds .
$$

由 (5)、(7)，末项绝对值为 $O(t^{2-\beta})$；$U_s\to i E_0 v$ 在二次中成立。送 $\epsilon\downarrow0$，除以 $2t$ 再送 $t\downarrow0$，用 (4) 即得 (1)。若 $Hb=2b$，左侧改用 $(E_s,b)$ 的时间平均即证 (2)。

## 一条图域内的推论

对任意有界 $z\in\operatorname{Dom}B$，若 $D z\in L^{2+\eta}(\mu)$，$\sqrt w D z$ 在各环有[交换子 (4)](frequency.md)所述的轻微重权上盖，则以上证明在 (4) 以后只用把 $v$ 换成 $z$，得到

$$
  \lim_{t\downarrow0}\frac1{2t}\int_0^t\mathcal C(E_s,z)\,ds
                                    =(z,\mathsf D E_0).
                                                                    \tag{8}
$$

尤其对固定正高度紧支有界预测可用，所需上盖由[全局梯度比较](../shell/form.md#有界性和稠密性)及[通量稿 (5)](../../20261211-tangent-uniqueness/harnack/rotation/flux.md)得到。也可用于任一有界 $B$ 谱段向量，由[热流上确界 (1)](../exterior/ultracontract.md)、[物理梯度 (1)](slope.md)和[轻微加权 (4)](frequency.md)的同一证明。式 (8) 只是两种不同稠密测试之间的弱桥梁，没有断言 $\mathsf D$ 在这些 $z$ 上有闭图延拓或本质反自伴。


## 直接平移面指数

在 (1) 中可以把 $E_s=\exp(iP_s\xi(f))$ 换成 $P_s E_0$，即把整枚原始指数置于正高度。更准确地，

$$
       \boxed{\qquad
    \|(1+B)^{1/2}(P_t E_0-E_t)\|
                         \le C_f t^{3/2-2\beta}\quad(0<t\le1).
              \qquad}                                               \tag{9}
$$

这是严格正幂，因为 $\beta<3/4$。在无权物理型中，链式法则给

$$
       P_t E_0-E_t=-\int_0^t P_{t-s}
             \left(E_s \int |D X_s|^2dM\right)ds .
$$

符号来自 $\partial_s E_s+A E_s=E_s\int|DX_s|^2dM$。先从任意正时间下界积分再送零。按 (7) 所用的各阶上盖及 $\|D P_{t-s}\|\le C(t-s)^{-1/2}$，原二次范数至多 $C t^{2-2\beta}$，无权梯度范数至多 $C t^{3/2-2\beta}$。故只需在位置远处处理附加权。

取固定紧支光滑 $f_*\ge |f|$，以 $X_s^*=P_s\xi(f_*)$ 记。逐点有
$$
      |D_y E_t|+|D_y P_t E_0|\le C D_y X_t^* .
$$

前项由磁线性性及正性，后项因 $\xi(f_*)\pm\cos(\xi(f))$、$\xi(f_*)\pm\sin(\xi(f))$ 都在递增二次闭包中。先用格上递增逼近及物理预测的梯度保正，原面无界输入在二次偏序内截断逼近，固定 $t$ 用 $D P_t$ 二次连续性。若递增定义只取各坐标上的递增函数，可用 $(f_*\pm f)/2$ 两枚非负窗的和及差来写这四个函数。

半径 $R$ 远大于 $f_*$ 的支撑半径和一时，有
$$
      D_y X_t^*\le C_f\,g_X(t)(t/R)^p b_R(y)
                                    \qquad (y\in J_R).
$$
其中 $b_R$ 为高度 $R$ 的正磁窗梯度，$p>1$ 是严格壁幂。这是[通量高矩 (5) 的证明](../../20261211-tangent-uniqueness/harnack/rotation/flux.md)中一端为高度 $t$ 的点时，先除其磁单位再从 $t$ 付严格壁臂至 $R$。只用这条逐面界会给带权梯度范数 $O(t^{p-\beta})$，已有 $p-\beta>3/2-2\beta$。事实上 $\int_{J_R} w b_R^2d\mu\le C R$，故二幂上 $\sum_R R^{1-2p}<\infty$。得 (9)。

由[半阶 (1)](half.md)，$b$ 属于 $B$ 型域。因此 (9) 使 $\big((B-\lambda)(P_s E_0-E_s),b\big)$ 趋零；这里 $P_s E_0$ 是有界正高度紧支预测，也可直接按型配对。结合 (1) 得到

$$
  \lim_{t\downarrow0}\frac1{2t}\int_0^t
       \big((B-\lambda)P_s E_0,b\big)\,ds
                            =(v,\mathsf D E_0).
                                                                    \tag{10}
$$

(9) 与对易子计算分别进行。特别不能用它把 (8) 右边的每个 $z$ 自动换成第一槽直接平移的版本，因为若 $A z$ 只有二次可积，则 (9) 给的型误差还不足以配对 $A z$ 的 $B$ 型。
