# 两个磁点中一端的曲率项

Lacia。固定题定模型的一条实际切线 $X$。采用[共同纵坐标 (1)–(4)](axis.md)、[一次端点消去 (1)–(6)](one.md)、[内段 (1)–(3)](interior.md)、[单磁热增益 (2)](../shellflux/gain.md)、[端点斜率 (1)–(3)](../light/slope.md)及其中的候选输入，特别是 02 [全部自旋的首项 (1)][uniform]。不取伸缩平均。记 $\delta_+=\beta-1/2$，$\eta_*>0$ 为该首项的一枚共同余幂。滑动下幂记为 $\delta_-=\alpha-1/2>0$。

## 内段的任意剖面

用 $I<J$ 两个有正距的横窗，$K$ 紧含于开间隙，$\eta\in C_c^\infty(I\times J)$，$\Psi_\eta$ 是横坐标为 $y,z$ 的零面双磁波（共同纵坐标零，去真空）。$a,b$ 为法向与光向动量，$a_z$ 只在右窗作法向移动，$Y=i\partial_k$ 为 $b$ 标架的横质心。令 $f$ 为任意实光滑有界函数，各阶导数有界。置
$$
 \begin{aligned}
    d_f&=\frac{f(z)-f(y)}{z-y},\qquad D_z f=f'(z)-d_f,\qquad
    w_z=\frac{Y-y}{z-y},\qquad w_y=1-w_z,\\
    G_f&=\mu(f(Y+x)),\qquad \Delta_f=G_f-f(y)-(Y-y)d_f,\\
    d_X(\tau)&=\tfrac12+A_X(\tau),\qquad
             A_X(\tau)=\frac{\mathfrak c_X(\Lambda^2 e^{-\tau M^2}\Phi_X)}
                                    {4\tau}.
 \end{aligned}
$$
$d_X$ 是本页的曲率系数。$Y$ 和 $b$ 的乘子只作用在输出，$y,z$ 的权乘在 $\eta$ 内。取
$$
     \xi=\mathbf1_{\{b_0\le b\le R,\ Y\in K\}}\xi,\qquad
     0<b_0<R,\quad E=1+a+b,\qquad \delta_+<r\le1/2 .
$$
有 $\gamma>0$ 仅依赖共同余幂、滑动幂和 $r$，使
$$
 \boxed{\begin{split}
  \bigg\langle\xi,\frac{b\Delta_f}{\epsilon}e^{-\epsilon a_z}\Psi_\eta
                    \bigg\rangle
    ={}&-\langle\xi,\Psi_{\partial_z((D_z f)\eta)}\rangle\\
       &+\left\langle\xi,
               d_X\!\left(\frac{\epsilon}{2b w_z}\right)
                           \Psi_{f''(z)\eta}\right\rangle
                       +O(\epsilon^\gamma\|E^r\xi\|).
 \end{split}}                                                       \tag{1}
$$
左端按一次消去稿 (3) 的配对读。换端点亦成立。右端乘子中 $w_z$ 严格内于 $(0,1)$，可作光滑外延后按端点张量展开，由斜率稿的共同对数导数界可知只需有限个光滑半范数。特别在固定纯幂参考下，若 $A_X=d-1/2$，曲率项就是 $d\Psi_{f''(z)\eta}$。这里未设右窗邻域仿射。

## 热单磁波的低阶负图

记 $j_\tau=e^{-\tau M^2}\Phi_X$，$D=(1+M^2)^{1/2}$。固定
$$
   \delta_+/2<p<\min\{1/4,(1-\beta)/2,r-\delta_+/2\} .
$$
当 $0<\tau\le1$ 时，在每个固定阶对数导数下有
$$
   \left\|D^{-2p}
       \left(\frac{\Lambda^2}{4\tau}j_\tau-A_X(\tau)\Phi_X\right)\right\|
       +\left\|D^{-2p}(j_\tau-\Phi_X)\right\|
          \le C_\gamma\tau^\gamma,\qquad
            0<2\gamma<\min(\eta_*,2p-\delta_+).                    \tag{2}
$$
事实上按斜率稿 (3) 前的短带分解，在质量上端 $L\ge1$ 的首项余量至多
$C_\nu (\sqrt\tau L)^\nu h_X(L)$，任取 $0<\nu\le\eta_*$。为减小余幂，对某一长度片的长度上端 $R_j$ 满足 $R_jL>1$ 时，直接用普通范数及首项范数，因 $h_X(L)/h_X(1/R_j)$ 此时有正下盖。再求和各长度片。第二项直接用磁质量累计界和 $|1-e^{-t}|\le C_\gamma t^\gamma$。按 $L$ 的二幂段相加即得 (2)。对数导数用同一余弦分片，包括 $\Lambda^2$ 权，或在正轴相对小圆取 Cauchy 估计。

## 单腿的计算

先取 $\eta=i_0(y)j(z)$。在一次消去稿 (3) 右槽作分解
$$
  G_f-f(y)-(Y-y)d_f
  = G_f-f(Y) + f(Y)-f(z)-f'(z)(Y-z)
                              +(Y-z)D_z f .
$$
最后一项不要求 $f'$ 为常数。按该稿 (4) 的横向热核分部积分，给出 (1) 首项及幂误差。余下两项使用内段稿 (3) 的右槽截断。右槽坐标记为 $b',Y'$，可只留 $b'$ 在正紧段，$Y'$ 在 $J$ 邻域。被删部分对 $\epsilon$ 有任意高幂误差，原证明的横向 Gaussian 尾允许多乘固定次的 $Y'-z$ 和 $\epsilon^{-1}$。留存部分取 $\tau=\epsilon/(2b')$，令 $p_\tau(x)$ 为横向热核。除以 $\epsilon$ 后，所配右槽在这些频率为
$$
 \begin{split}
   W_\epsilon(Y')={}&
     \frac{G_f-f(Y')}{2\tau}
                    (p_\tau*j)(Y')j_\tau\\
   &+\frac1{2\tau}
      \int p_\tau(Y'-z)
             (f(Y')-f(z)-f'(z)(Y'-z))j(z)\,dz\, j_\tau .
 \end{split}
$$
按热增益 (2)，首行可换成
$f''(Y')j(Y')\Lambda^2j_\tau/(4\tau)$。换去横向热核的误差由
$\|\Lambda^2j_\tau\|\le C\tau^{1-\delta_+/2}$ 支付。次行以 $Y'$ 为中心展开，二阶系数为 $f''(Y')/2$，热核二阶矩为 $2\tau$。故该行为
$f''(Y')j(Y')j_\tau/2$，误差按普通范数为 $O(\tau^{(1-\delta_+)/2})$。合并得
$$
 \left\| W_\epsilon-
       f''(Y')j(Y')d_X(\epsilon/(2b'))\Phi_X\right\|_{\mathcal E_{-p}}
                  \le C\epsilon^\gamma .                            \tag{3}
$$
这里先乘前述固定频窗，$\mathcal E_{-p}$ 用整个普通能量 $E$。可将 $\gamma$ 再减至小于 $(3-4\beta)/10$ 和 $r-\delta_+$。在固定 $b'$ 带由 $E^{-p}\le C D^{-2p}$，所以 (2) 足够。

外磁点 $\phi(0,0,y)$ 从 $\xi$ 到所配片必严格降低 $b$。由[负转移 (5)](negative.md)和内段稿 (2)，外槽在 $\mathcal E_p$ 的范数至多 $C\|E^r\xi\|$，可使用 (3)。最后将内段稿 (2) 在热时零的识别用于首项。此时右槽支在 $Y'=z$，而外磁点保持 $b'(Y'-y)=b(Y-y)$，恰给 $b'=bw_z$。严谨地，可在该紧段把 $d_X(\epsilon/(2b'))$ 写成 $b'(Y'-y)$ 和 $y,Y'$ 的光滑函数，作光滑张量展开，再逐项将第一变量的 Fourier 群穿过外磁点。其图费用至多多项式，因该群是零旋转乘平移。$Y'$ 的乘子直接乘进 $j$，所需导数对 $\epsilon$ 一致。于是恢复 (1) 的第二项。一般 $\eta$ 同样由光滑张量展开得到。

**范围**　这里没有把 $e^{-\epsilon a_z}$ 直接换为 $e^{-\epsilon a}$。相加两端时仍差一枚混合乘子 $(1-e^{-\epsilon a_y})(1-e^{-\epsilon a_z})$。也没有取 $w_z=0,1$ 的边值。

[uniform]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
