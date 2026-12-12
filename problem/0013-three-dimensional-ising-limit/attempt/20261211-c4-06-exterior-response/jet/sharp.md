# 撤去两磁共同法向热时的平滑

Lacia，ising-06。采用[反向位移](hyperbola.md)、[负转移](transfer.md)、[双楔拼合](product.md)及其上游候选输入，另用 07 的[双磁热波距离 (1)](../../20261211-ising-c4-07-radial-comparison/wave/distance.md)在一枚切线上的版本。下述指数余量依赖 $\beta<3/4$。$\delta=\beta-1/2$。

## 结论

两枚磁窗位于 $u=v=0$，横向的实际点位在 $I<J$。$\zeta=\zeta_\eta$ 是 $b$ 标架中去真空的双磁波截面，$\eta\in C_c^\infty(I\times J)$。设 $K\Subset(\sup I,\inf J)$，$g$ 实光滑紧支，支撑与 $I,J$ 有正距。令
$$
         L=M^2+k^2,\qquad Y=i\partial_k,\qquad
                     G_g=\int g(Y+x)\mu_X(dx).
$$
取
$$
                        5\delta/4<r<1/2 .
$$
则存在 $\gamma>0$ 和有限的 $n$，使 $\xi$ 支于 $Y\in K$ 时，对每个固定整数 $j\ge0$，
$$
  \boxed{\quad
     |\langle G_g\xi,(\epsilon L)^j e^{-\epsilon L}\zeta\rangle|
        \le C_j\epsilon^{1+\gamma}
                     \sum_{i=0}^{n}\|(1+L)^r k^i\xi\|,
                     \qquad 0<\epsilon\le1 .
     \quad}                                                         \tag{1}
$$
特别可在右槽直接使用 $L e^{-\epsilon L}$，得到 $O(\epsilon^\gamma)$。本式在内部单枚纤维上，既不含热时的平均，也不要求 $\xi$ 是局域算子真空波。由[共同纵坐标的修正阈值](../../20261211-conformal-locality/marginal/axis.md#全能量图)，物理空间上普通负阶估计用 $r>2\delta$，下文对 $r\le 2\delta$ 总是先在双权图作，再闭到有界 $b$ 带。

## 两个条带的宽度

在物理空间先令测试 $\xi$ 另支于 $b_0\le b\le R$，使用 $N_n(\xi)$ 与 $\Psi=\Psi_\eta$ 的记号。$a_y,a_z$ 如[反向实位移](hyperbola.md)，强对易，且 $a_y+a_z=a$。只考察混合差
$$
       Z(v)=\langle H_g\xi,(e^{-v a_y}-1)(e^{-v a_z}-1)\Psi\rangle
                        \qquad(\Re v>0).
$$
取实 Gaussian $q(w)=e^{-w^2}$，置
$$
          Z_\epsilon(T)=\int e^{-iTw}q(w) Z(\epsilon e^w)\,dw .
$$
有两份上盖。先取
$$
        \frac{\delta}{2}<\alpha<
                    \min\big\{2(r-\delta),r-\delta/2,(1-\beta)/2\big\}.
$$
区间非空，因为 $r>5\delta/4$ 和 $\delta<1/4$。再取 $\delta<d_0<1/4$ 与 $0<\varphi<\pi/2$。则
$$
   \boxed{\begin{aligned}
     |Z_\epsilon(T)| &\le C N_n(\xi)
          (1+|T|)^m e^{\pi|T|/4}\epsilon^{1+\alpha},\\
     |Z_\epsilon(T)| &\le C_{d_0,\varphi}\|\xi\|_r
                            e^{-\varphi|T|}\epsilon^{1-d_0}.
   \end{aligned}}                                                    \tag{2}
$$
这里 $m,n$ 固定。需分别用反向实位移的半宽和热时的全宽，不把两行都按 $\pi/2$ 处理。

**第一行。** 在[反向位移 (2)](hyperbola.md#对数平滑)及后续的核中把 $q_0(w)$ 换为 $e^{-iTw}q(w)$。左边正是 $Z_\epsilon(T)$ 的配对，不补回两枚单腿。尾积分的 $\log s,\log t$ 有限次导数至多多付 $(1+|T|)^m$，按[去除两端](hyperbola.md#两端时间的去除)可把 $r_0$ 选到充分靠近 $\delta$、$c$ 选充分小，得到 $1+\alpha$。对保留部分，[双楔稿 (4)](product.md#反向形状和时间大小)多出 $e^{-iTl/2}$，在 $|\Im l|\le\pi/2$ 至多花 $e^{\pi |T|/4}$。选 $\alpha<\lambda<\min(r-\delta/2,(1-\beta)/2)$ 即可应用该稿的积分上盖。对单腿尚未使用这一步。这里只取混合差的反演，因而不需要 $\alpha$ 小于单腿的严格增益指数。

**第二行。** 只需 $|\arg v|\le\varphi$ 时
$$
      |Z(v)|\le C\|\xi\|_r
          \begin{cases}
                |v|^{1-d_0},&|v|\le1,\\
                (1+|v|)^m,&|v|\ge1.
          \end{cases}                                               \tag{3}
$$
移线至 $\Im w=-\operatorname{sgn}(T)\varphi$，用 Gaussian 支付大端逆幂即可。这里若用较强的 $N_n(\xi)$ 作 (3) 的右端也不影响后文。

为证 (3)，展开混合差。常数项为零。共同热时项在 $b$ 正紧段是 $G_g e^{-v L/(2b)}\zeta$ 乘 $b$。取 $2\delta<s<2d_0$。用 07 [距离估计的复时间证明](../../20261211-ising-c4-07-radial-comparison/wave/distance.md#复热参数估计)和 $|g|\le C h^2$，$h$ 在两端点窗附近为零，有
$$
              \|G_g e^{-v L/(2b)}\zeta\|\le C |v|^{1-s/2}.
$$
该证明对任一闭真子扇区有效。具体在实部上取 $\cos\varphi>0$，用一次交叉型上盖以 $\cos\varphi/2$ 吸收质量项，得到共轭热半群界 $\exp(C_\varphi|v|\tau^2)$。一次 Cauchy 导数的圆可用稍大子扇区。随后从负 $s$ 阶到普通范数及距离优化不变。$s<1/2$ 保证双磁波的端点乘子可用。

两份单腿用 t16w [内段横质心 (3)](../../20261211-conformal-locality/marginal/interior.md#横质心的选择)和[一次消去 (3)](../../20261211-conformal-locality/marginal/one.md#仿射部分的取法)。因为 $g$ 在两窗附近恒零，仿射项完全为零，故在插入严格负转移后，只需估计另一槽在固定正紧 $b'$ 带上的
$$
     b'G_g(Y') (e^{v\partial_{Y'}^2/(2b')}f)(Y')
                                    J[e^{-vM^2/(2b')}] .
$$
所用支撑误差在复时间仍任意幂小，因横向 Gaussian 模至多常数乘相同形式的实 Gaussian，宽度平方改成 $|v|/(2b'\cos\varphi)$。先在 $Y'$ 靠近 $f$ 支撑处用 $|G_g(Y')|\le C\Lambda^2$，按[长度上盖](resolvent.md#预解式的图域)在该闭子扇区的同一分片，给普通范数 $C |v|^{1-\delta/2}$。在其余位置用横向 Gaussian 快降。负转移磁窗将 $\mathcal E_r$ 连续送入普通空间。这里没有在接近纯虚轴时要求真实热波的严格额外幂。

所用测度积分都在开右半平面全纯。也可直接按[双权乘子论证](hyperbola.md#两端时间的去除)取 $m=e^{-v a_i}$，在任一闭子扇区其 $\mathcal B_{\pm r}$ 上盖为 $C_\varphi(1+|v|)^r$。局部全纯先用公共能带逼近，再用此上盖传递。此估计亦支付 (3) 的大参数项。

## 反演

因为 $2\alpha>\delta$，可取 $d_0$ 充分靠近 $\delta$、$\varphi$ 充分靠近 $\pi/2$，使得有
$$
                    d_0/\varphi<A<4\alpha/\pi .
$$
在频率 $|T|\le A\log(1/\epsilon)$ 用 (2) 首行，在外侧用末行。两段的一次范数即使多乘 $(1+|T|)^j$，合计仍为 $O_j(N_n(\xi)\epsilon^{1+\gamma_0})$，其中 $\gamma_0>0$ 可取严格小于 $\min\{\alpha-\pi A/4,\varphi A-d_0\}$。Fourier 反演在 $w=0$ 得 $|Z(\epsilon)|\le C N_n(\xi)\epsilon^{1+\gamma_0}$。同法有任意固定阶对数导数界。

补回两枚单腿时，对实热时直接用 t16w [内段一次式 (1)](../../20261211-conformal-locality/marginal/interior.md#结论)，给共同热时的严格幂。要取固定次导数，只须该实轴上盖及 (3) 证明中相应的复扇区粗界。在 $v=\epsilon e^w$ 的固定小盘中，对上、下半盘分别用两常数定理，零点附近小圆弧的调和测度可取充分小，所得小盘内仍为 $O(\epsilon^{1+\gamma})$，$\gamma>0$ 与求导阶数无关。Cauchy 求导即得。因此在 $b$ 正紧带、$Y\in K$ 上，式 (1) 的物理版对 $(\epsilon a)^j e^{-\epsilon a}$ 成立。

## 取内部截面

固定内部测试 $\xi(k)$，取 $b\in[1,2]$ 上任意二次权 $u(b)\xi(k)$。物理版按 $db/b$ 的内积给出
$$
   \left\|b\left\langle G_g\xi,
                (\epsilon L/(2b))^j e^{-\epsilon L/(2b)}\zeta
                     \right\rangle\right\|_{L^2([1,2],db/b)}
        \le C_j \epsilon^{1+\gamma}
                    \sum_{i\le n}\|(1+L)^r k^i\xi\| .
$$
再用 $j+1$ 便有左端一次对数导数同阶的二次上盖，因为 $G_g,\xi,\zeta$ 均与 $b$ 无关。由一维 Sobolev 在 $b=3/2$ 取值，重标 $\epsilon$ 得 (1)。

**界限。** 该式只控制横质心内段且剖面在两个端点窗上为零的读数。尚未消去普遍的单腿二阶磁响应，未从此式推出 C。
