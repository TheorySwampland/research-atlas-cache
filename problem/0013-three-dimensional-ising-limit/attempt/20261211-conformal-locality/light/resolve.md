# 实预解单腿的无权曲率项

Lacia。固定题定实际切线 $X$。采用[反轴分离 (1)–(5)](apart.md)、[内段曲率 (1)–(3)](../marginal/curvature.md)、[单腿配对 (3)–(5)](../marginal/one.md)、[负转移 (1)、(7)–(8)](../marginal/negative.md)、02 [环带迭代 (1)][feedback]、[质量型 (1)–(3)][form]及其候选前提。下文不需要非实预解的角上盖。

## 公式

$y\in I,\ z\in J,\ I<J$，$\eta\in C_c^\infty(I\times J)$。沿用[双磁曲率](both.md)的 $\Delta_f,c_i$，$\Psi_\eta$ 为两磁点去真空波。$a_z$ 只移动 $z$ 的法向位置，$P=H_{1-\chi_0}^{(b)}$ 只移动 $z$ 的 $v$ 位置。$\chi_0$ 光滑，在 $I$ 邻域为一，$J$ 邻域为零，取值在 $[0,1]$。$f$ 实光滑紧支。固定整数 $j\ge4$，
$$
   q_j(s)=(1+s)^{-j}\quad (s\ge0),\qquad
   d_j(R)=\tfrac12+\frac{R^2}{4j}\mathfrak c_X(Q V_{R,j}) ,
   \quad V_{R,j}=J_X q_j(M^2/R^2).
$$
取 $\xi$ 具有全部固定阶平移及保持 $a$ 的零旋转图，且 $1\le b\le2$。则
$$
 \boxed{\begin{split}
  \left\langle\xi,\frac{b\Delta_f}{j\epsilon}
                               q_j(\epsilon a_z)\Psi_\eta\right\rangle
   ={}&-\langle\xi,\Psi_{\partial_z(c_z\eta)}\rangle\\
      &+\left\langle\xi,d_j\big(\sqrt{2P/\epsilon}\big)
                                 \Psi_{f''(z)\eta}\right\rangle
                                +O(\epsilon^\gamma\mathfrak p(\xi)).
 \end{split}}                                                        \tag{1}
$$
$\gamma>0$，$\mathfrak p$ 只用有限个固定阶图范数。可把 $[1,2]$ 改为任一固定正紧带。第二项按 $P>0$ 分片读取，在 $0<P<d<1/4$ 的总费用至多 $C d^\gamma \mathfrak p(\xi)$，对 $\epsilon$ 一致。把系数换为一，按正轴求和恰得 $\langle\xi,\Psi_{f''(z)\eta}\rangle$。不先假设锐 $P$ 投影保持能量图。未要求横质心内段，也未乘端点多项式。

## 右磁槽

取 $\eta=i_0\otimes j_0$。左边用单腿稿 (3) 的读法，按
$$
    q_j(\epsilon a_z)=\int_0^\infty
        \frac{t^{j-1}e^{-t}}{\Gamma(j)}e^{-\epsilon t a_z}\,dt
$$
积分。每个 $t$ 的右槽用 $a$ 而非 $a_z$。先在 $t$ 的内紧段做，再用下文的上盖或单腿稿的 Gaussian 证明作积分。记右槽的纵动量为 $b'$，$R^2=2b'/\epsilon$，$Y'=i\partial_k$。$b'(Y'-z)c_z$ 一项如[单腿稿 (4)](../marginal/one.md#右端点的横向导数)，给
$-\langle\xi,q_{j+1}(\epsilon a_z)\Psi_{\partial_z(c_z\eta)}\rangle$，换成 (1) 首项由[共同纵坐标 (3)](../marginal/axis.md)付严格幂。

余下配对为 $\langle T\xi,\rho(P)W_\epsilon\rangle$，$T=\int\overline{i_0(y)}\phi(0,0,y)dy$，
$$
  W_\epsilon =
       \frac{R^2}{2j}\int j_0(z)
       \big(G_f(Y')-f(z)-(Y'-z)f'(z)\big)
               q_j(\epsilon a)\phi(0,0,z)\Omega\,dz .                \tag{2}
$$
$\rho(P)$ 为 $[0,2]$ 邻域恒一、支在 $(-1,3)$ 的光滑窗。在 $b'$ 任一紧带（包括低端）均可删除，因 $P$ 在外磁点上实施零位移，故 $T\xi$ 的 $P$ 支撑在 $[0,2]$。严格地，在点型的两槽先用 $P$ 的 Fourier 群交换，$b'$ 窗与该群强对易。

在 $b'>8$ 处保留 $\rho(P)$，费用有任意次快降。确实在 $J$ 的固定邻域 $G_{\chi_0}(Y')\le C Q$，且 $\rho(P)$ 强制 $G_{\chi_0}(Y')\ge1/2$。单磁波在此必须有 $\Lambda\ge c$。对 $V_{R,j}$ 的积分表示分片，或直接用 $q_j(m^2/R^2)$ 的余弦原像（指数乘多项式），长度尾有 $\exp(-c'R)$。这里也可对 $k$ 用实热核，在 $Y'$ 远离 $J$ 时有同阶上盖。具体将 $t$ 分在 $t\le R$ 和 $t>R$，前者热时 $t/R^2\le1/R$，后者有 $e^{-t}$。前者的长度及横向 Gaussian 尾有 $e^{-c R}$；未用尾前的半阶图由点型、单磁热波上盖及 $G_f$ 保图至多付 $C(1+R+b')^m(1+t^{-2})$，可以积分。插值到严格小于半阶，按[任意转移 (8)](../marginal/negative.md#任意转移的不同法向带)和 $b'$ 分段即得。

## 含一阶质量的余项

在 $b'$ 纤维用 $D_*=\sqrt{M^2+k^2}$，下列范数包含横变量。$R\ge1$ 时
$$
 \boxed{\quad
 \left\|(1+D_*/R)
       \left(W_\epsilon-\widehat{f''j_0}(k)B_R\right)\right\|
                  \le C_\sigma h_X(R)R^{-\sigma},\qquad
                              0<\sigma<1/2 ,
       \quad}                                                       \tag{3}
$$
其中 $B_R=R^2 QV_{R,j}/(4j)+V_{R,j+1}/2$，$\delta=\beta-1/2$。

先证明内部 Taylor 余项。将长度单位换成 $1/R$，$X$ 换成 $X_{1/R}$，提取磁因子 $h_X(R)$。新单位下设 $V=V_{1,j}$，$x$ 为内位置，
$$
   e_Y(x)=R^2(f(Y+x/R)-f(Y))-R x f'(Y)-x^2 f''(Y)/2 .
$$
则 $|e_Y(x)|\le C x^2\min(1,|x|/R)$，$|e_Y'(x)|\le C |x|\min(1,|x|/R)$，任意固定阶 $Y$ 微分同样。令 $F=\mu(e_Y)$。有
$$
              \|F V\|+\|M F V\|\le C_\sigma R^{-\sigma}.             \tag{4}
$$
确实 02 环带迭代 (1) 第二行给 $V$ 和 $M^2V=V_{1,j-1}-V_{1,j}$ 的位置二阶尾
$\langle v,\mu(x^2\mathbf1_{|x|\ge L})v\rangle\le C_{\sigma'}L^{-2\sigma'}$
于 $L\ge1,\ \sigma<\sigma'<1/2$。由概率的 Cauchy 不等式
$$
       F^2\le C Q\,\mu\big(x^2\min(1,|x|/R)^2\big) .
$$
对 $Q\le R^{\sigma'-\sigma}$ 用二幂求和，其余用长度指数尾，给普通范数。对实 $F$ 按质量型恒等式
$$
      \|M F V\|^2
        =\Re\langle F V,F M^2 V\rangle
                    +\langle V,\Gamma(F)V\rangle,\qquad
      \Gamma(F)\le\mu(|e'_Y|^2)
$$
得到 (4)。可先将 $e_Y$ 作大半径光滑截断，保留相同两份逐点上盖，再用闭性。原位置质心零，回到原单位时
$R^2(G_f(Y)-f(Y)-f''(Y)Q/2)$ 正对应 $F$。

在 (2) 第一部分 $G_f(Y')-f(Y')$ 中，先把右磁波换成 $j_0(Y')V_{R,j}$。为核实代价，保留 $k$ 频率时，所差的内部波为
$$
  -j\,\frac{k^2}{R^2}\int_0^1
      J_X\big[(1+m^2/R^2+v k^2/R^2)^{-j-1}\big]\,dv .
$$
在新单位 $1/R$ 下，乘 $R^2(G_f-f)$ 的位置函数扣去质心项后由 $C x^2$ 控制，导数由 $C|x|$ 控制。用 (4) 的型估计但不求小量，对参数 $1+v k^2/R^2\ge1$ 只有多项式费用，由余弦原像的长度矩及质量累计上盖即可。$k$ 的至多两次导数亦可如此。因此乘 $\widehat j_0(k)$ 后用一次 Fourier 积分和两次关于 $k$ 的分部，可在 $Y'$ 上留 $C(1+|Y'|)^{-2}$ 的上盖，费用 $C h_X(R)R^{-2}$，含一阶 $Y'$ 导数及 $M/R$。对换后的波用 (4)，即得 (3) 中的 $Q$ 项。

第二部分 $f(Y')-f(z)-(Y'-z)f'(z)$ 以 $Y'$ 为中心，二次项为 $(Y'-z)^2 f''(Y')/2$。用 $q_j$ 的实热积分，热时 $t/R^2$ 的横核二次矩是 $2t/R^2$，乘 $R^2/(2j)$ 后积分给 $V_{R,j+1}/2$。余项至多 $C h_X(R)/R$，因为三次绝对矩付 $C t^{3/2}/R^3$，$M/R$ 再付 $O(t^{-1/2})$，$Y'$ 导数在横向差变量固定后只作用于光滑系数。以上证明 (3)。

## 不接近零的中间纵动量

在 $1/8\le b'\le 8$ 的光滑窗上，取 $\delta<p<1/2-\delta$，再取 $p+\delta<\sigma<1/2$。由 (3) 插值，误差在 $\mathcal E_{p/2}$ 上至多 $C R^{\delta+p-\sigma}$，这里以 $R\asymp\epsilon^{-1/2}$ 计。$T\xi$ 在该带的 $\mathcal E_{-p/2}$ 图有界，由[负转移 (7)](../marginal/negative.md#任意转移的不同法向带)及输入的高能尾。因此可换成 $\widehat{f''j_0}B_R$，再按反轴分离 (1) 换成 $\widehat{f''j_0}d_j(R)\Phi$，每次只付幂误差。这里的反轴分离用于**任意**纵动量转移，特别包括转移恰近零。

## 中间纵动量的低端

在 $b'\le1/4$ 时外磁点从 $\xi$ 严格降低 $b$，可按[负转移 (1)](../marginal/negative.md)插入负窗，$T\xi$ 这一部分在 $\mathcal E_r$ 有界，任取
$$
              \delta/2<r<(1-\beta)/2 .
$$
在 $R\ge1$ 时对 $W_\epsilon$、$\widehat{f''j_0}B_R$ 和 $\widehat{f''j_0}d_j(R)\Phi$，固定 $b'$ 的 $E^{-r}$ 加权范数均有 $C (b')^\lambda$ 上盖，取任意充分小的 $\lambda>0$。对后两份用 $M\le L$ 的 $C h_X(L)$ 范数上盖，从 $L=\sqrt{b'}$ 向上按二幂段求和（$L\ge R$ 时预解部分用普通范数），再用 $\delta_->0$。对 (3) 的差在 $D_*\ge1$ 同样有 $O((b')^r)$，$D_*\le1$ 时只需关于 $k$ 的一致普通范数上盖，在 $|k|\le1$ 积分 $|k|^{-4r}$。这一上盖来自 (3) 的证明中 $Y'$ 一次范数的同一估计，因 $r<1/4$ 可先减小 $r$ 至此范围。

当 $R<1$ 时，对 (2) 直接以 $G_f,f,f'$ 有界和横热核的一阶绝对矩上盖估计。得到普通范数至多 $C R^{1+\delta_-}$。还有 $E^{-r}$ 加权上盖 $C\epsilon^\lambda R^{1+\delta_-}$，取 $\lambda>0$ 足够小。具体只用 $E\ge1+M^2/(2b')$ 不可直接穿过 $G_f$，改用 $E\ge1+k^2/(2b')$。按 $Y'$ 的一次范数仍有 $C R^{1+\delta_-}$（$|Y'-z|$ 的热核矩付 $1/R$），对 $|k|\le1$ 用一次范数和 $|k|^{-4r}$ 积分，其余用普通范数，得因子 $(b')^r\le C\epsilon^r$。这些界均可按 $db'/b'$ 二次可和。$\Phi$ 项此处继续用磁质量累计界，$d_j(R)$ 在全部 $R>0$ 有界。

于是 $b'\le\epsilon^\omega$ 的费用为 $O(\epsilon^\gamma)$，固定 $0<\omega<1$。在 $\epsilon^\omega\le b'\le1/4$，(3) 加[反轴分离 (4)](apart.md)与质量分段给
$$
      \|E^{-r}(W_\epsilon-\widehat{f''j_0}d_j(R)\Phi)\|
                          \le C R^{-\gamma'}
$$
于固定 $b'$ 纤维，$\gamma'>0$，用 $2r>\delta$。按 $db'/b'$ 积分只损对数。合并后，整个右槽的配对已经换为 $d_j(R)\Phi$。

## 识别 $P$ 上的系数

设 $h$ 支在正紧 $b'$ 带，光滑。则
$$
   \langle T\xi,\widehat j_0(k)h(b')\Phi\rangle
                        =\langle\xi,h(P)\Psi_\eta\rangle .           \tag{5}
$$
左边用反轴分离稿的绝对可和配对。为证 (5)，在[共同纵坐标 (2)](../marginal/axis.md)插 $h(P)$，右槽先是 $h(P)e^{-\tau a}\Xi_{j_0}$。可把 $h(P)$ 换成 $h(b')$ 再取 $\tau\downarrow0$。确实 $b'$ 远超该紧带时 $P$ 的截断与上文相同，$b'$ 太小时两项均零。中间紧带在 $J$ 邻域有 $|b'-P|\le C Q$，故差的普通范数至多 $C\tau^{1-\delta/2}$，邻域外用横向 Gaussian。半阶图粗界 $C\tau^{-1/2-\delta/2}$，插值到略高于 $\delta/2$ 的阶数仍有幂小量，可配 $T\xi$。最后去掉热因子，逐质量带用普通收敛。反轴分离 (5) 的可和支配仍成立，因为热因子在 $b'$ 变量上的一次对数导数一致有界，且 $k$ 变量的热因子与一之差及一次横平移差在紧 $k$ 及大质量段分别按 $\min(1,C\tau k^2)$ 和 $C\tau(1+|k|)$ 控制。更直接地，在第 $L$ 带把 $e^{-\tau k^2/(2b')}$ 换成一，普通误差 $C\tau e^{-c\tau L^2}h_X(L)$，对 $L\ge2$ 为 $O(L^{-2}h_X(L))$。余下即反轴分离稿的标量版本。

以 $h(b')=d_j(\sqrt{2b'/\epsilon})$ 乘正轴二幂分片使用 (5)，得到 (1)。以 $h=1$ 同样分片时，低端之和按上节的严格负转移有 $O(d^\gamma)$ 上盖，包括去热前的 $\widehat j_0(k)e^{-\tau a}\Phi$，因为 $E^{-r}$ 与热因子对易。高端由 $\rho(P)$ 的消去估计。因此对 $\xi$ 的这类配对没有额外 $P=0$ 项。换用 $f''j_0$、一般光滑张量求和同理。

[feedback]: ../../20261211-ising-c4-02-entropy/pencil/feedback.md
[form]: ../../20261211-ising-c4-02-entropy/review/internal.md
