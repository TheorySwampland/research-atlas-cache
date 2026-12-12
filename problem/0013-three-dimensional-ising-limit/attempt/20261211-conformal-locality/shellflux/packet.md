# 双楔测试中的应力波与同频调和波

采用[双楔代表 (1)–(9)](twin.md)、[双磁软输出 (1)](../light/vertex.md)、08 的[实时间应力 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/operator.md)、[三类质量波 (5)](../../20261211-ising-c4-08-even-spectrum/parabola.md#三类独立的质量波)和 02 的[单纤维归一](../../20261211-ising-c4-02-entropy/balance/ward.md#有界质量嵌入)为候选输入。在一枚实际切线上工作。$Z$ 仍指原点横轴上的中心化双磁波，调和波另记 $Z_k$。

## 同频测试

取 $0<\nu<1/2$，在割面 $\mathbb C\setminus(-\infty,0]$ 选主值，令
$$
     H(w)=\exp\!\left(-w^\nu\exp(-w^{-\nu})\right),\qquad H(0)=1,
       \qquad q_d(x)=(4\pi d)^{-1/2}e^{-x^2/(4d)},\quad d>0.
$$
用 $a,b,k$ 表两零轴和横轴动量，$D=2ab=M^2+k^2$。在 $b$ 标架取 $d,e>0,\ x_0\in\mathbb R$，$\varphi\in\mathcal S(\mathbb R)$，且先设 $\operatorname{supp}\varphi\subset\{|k|\ge c\}$，$c>0$。设
$$
 \begin{aligned}
    Z_k&=J_t\!\left[\frac{M^2}{M^2+k^2}\right]
             +J_w\!\left[\frac{kM}{M^2+k^2}\right],\\
    \xi_e(b,k)&=q_d(\log b-x_0)\,\varphi(k)\,H(e^2D)\, Z_k .
 \end{aligned}                                                       \tag{1}
$$
$H(e^2D)$ 乘在两份质量函数内。$\xi_e$ 是普通能量任意阶图向量。各 $\rho_j([0,L])\le C L$，高阶图用正实轴上的快降及 $\log b$ 的 Gaussian 即可。未截断的 $Z_k$ 单独只用作系数。

若 $g$ 避开两枚横窗，则对某个 $\gamma>0$，
$$
       \boxed{\quad
       |\langle \xi_e,H_g e^{-\epsilon a} Z\rangle|
                          \le C_e\epsilon^{1+\gamma},
                           \qquad 0<\epsilon\le1 .
        \quad}                                                       \tag{2}
$$
允许在 $k$ 上过零时，先在 (1) 另乘 $1-H(D/\tau)$，$\tau>0$ 固定，也有 (2)。式 (2) 的常数可按 $e^{-1}$ 的某个固定幂上盖，$0<e\le1$。未给出 $\epsilon$ 和 $e$ 任意共同趋零时的极限。这里的横向频率 $k$ 同时进入调和波，纵向取对数 Gaussian。下文给出更一般的楔内应力测试及 (1) 中下截断的去除。

## 从有界代表到应力柱

记 $U(t)$ 为纵向推进，$\mathcal S_{\overline W}$ 为 Schwartz 张量窗中支在 $\{u\le0,\ v\ge0\}$ 的闭子空间。对 $F\in\mathcal S_{\overline W}$ 和固定 $c_0>0$，定义
$$
       \xi(F)=\int_{\mathbb R} q_{c_0}(t) U(t)T(F)\Omega\,dt .
$$
则有某个 $\gamma_0>0$ 和一份固定 Schwartz 半范数 $p$，使
$$
       |\langle \xi(F), H_g e^{-\epsilon a} Z\rangle|
                             \le C p(F)\epsilon^{1+\gamma_0}.         \tag{3}
$$

先核对[双代表稿](twin.md#移动的两楔代表)中对有界测试 $A_*$ 的常数。设几何支撑在半径 $R$ 的盒内，距两楔面均至少 $R^{-1}$，$R\ge2$。该稿 (9) 对 $\delta\le c R^{-2}$ 的右端可取
$$
             C R^m\mathcal N_m(A_*)\delta^{1+\gamma_*}
$$
其中 $\mathcal N_m$ 同[软输出稿](../light/soft.md)，可增加 $m$，$\gamma_*>0$ 固定。确实截断后 $|t|\le\tfrac12\log(1/\delta)$，轴向余量至少 $\sqrt\delta/R-4\delta$，只须取 $c$ 小。各平移图的固定阶上盖由有限阶共轭导数给出，实推进带来的指数由 Gaussian 支付。在 02 [Tomita 图恢复 (9)–(12)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#tomita-图的恢复)中，任意阶的推进导数均落在卷积核或薄流上，所需的原始测试图阶数固定。为看清常数，可先除以 $\mathcal N_m(A_*)$，(11) 的常数对归一后的测试一致，因卷积后关于扩楔推进的共轭微分不落在 $A_*$ 上。原稿 (8) 及 (13a) 的超多项式误差只须取固定精度，涉及固定阶平移图。低动量 (2) 的几何损失由[双磁软输出 (1)](../light/vertex.md)给出。最后在[双代表稿 (9)](twin.md#去掉代表的平移和法向平均)的求和中，对 $\delta> c R^{-2}$ 的段用普通固定图上盖，合计至多 $C\mathcal N_m(A_*)\min(1,(C R^2\epsilon)^l)$。取 $l>1+\gamma_*$ 并增大 $m$，故有
$$
        |\langle \xi,H_g e^{-\epsilon a} Z\rangle|
                   \le C R^m\mathcal N_m(A_*)\epsilon^{1+\gamma_*}   \tag{4}
$$
对全部 $0<\epsilon\le1$。此处 $\xi$ 为 $A_*$ 的推进卷积真空向量。若几何余量前带固定常数，相应改变 (4) 的常数即可。

接下来先固定实 $F$。用光滑窗将其截到 $|u|,|v|,|y|\le R$、$-u,v\ge R^{-1}$，得 $F_R$。因 $F$ 在两轴的边缘全阶平坦，差在每一固定 Schwartz 半范数都是 $O_{F,N}(R^{-N})$。$F_R$ 的支撑可放在一枚紧含 $W$ 的有界区域内，允许由有限枚小菱形覆盖。$L_R=\overline{T(F_R)}$ 从属于该区域代数。对此若直接使用 08 的单菱形论证，可以取一枚大菱形紧含于 $W$，其零时球心在纵轴上足够远，使球的左端仍有 $c/R$ 余量。具体取球心 $x_0'=C R^3$、半径 $x_0'-c/R$，则 $|t|+\sqrt{(x-x_0')^2+y^2}<x_0'-c/R$，因为 $x-|t|\ge c'/R$ 且横向费用至多 $C_1R^2/x_0'$。只须增加几何上盖的幂。

该闭算子对称，不要求本质自伴。用 $P_R=\mathbf1_{[0,R]}(|L_R|)$，令
$$
                  B_R=\tfrac12(L_RP_R+(L_RP_R)^*).
$$
$B_R$ 为局部有界 Hermitian 算子，$\|B_R\|\le R$。在真空上
$$
             \|B_R\Omega-T(F_R)\Omega\|
                           \le C_{F,N} R^{-N}\quad(N\ge1).           \tag{5}
$$
确实 $\mathcal D_\infty$ 在 $L_R,L_R^*$ 上都由 $T(F_R)$ 作用且被保持。故 $\||L_R|^{2j}\Omega\|$ 与 $\||L_R|^{2j}T(F_R)\Omega\|$ 的上盖由实时间应力 (1) 迭代得到，对 $R$ 一致。$L_R(1-P_R)\Omega$ 及 $(1-P_R)L_R^*\Omega$ 都有 (5) 的上盖。

在 Poincaré 群单位元的固定坐标图对 $B_R$ 作半径 $R^{-6}$ 的实紧支核卷积，核积分一，并消去坐标矩至固定阶 $n$。这种核可用有限份缩放的同一近似单位按 Vandermonde 消矩，坐标积分相对于 Lebesgue 测度，换 Haar 测度时吸收光滑密度。再取翻号偶部并减真空期望，记为 $A_R$。几何余量仍至少 $c/R$，$\mathcal N_m(A_R)\le C_{m,n}R^{6m+1}$。对任意事先指定的 $j,N$，先取 $n$ 充分大便有
$$
            \|E^j(A_R\Omega-T(F)\Omega)\|
                              \le C_{F,j,N}R^{-N}.                   \tag{6}
$$
对 (5) 的余项用群平移卷积将输出的时间导数移到核上，只付 $R^{6j}$，可预先多取幂。对 $T(F_R)\Omega$ 的卷积用消矩和群参数 Taylor，各固定阶导数由张量协变性及 Schwartz 上盖给出。应力为翻号偶、真空均值零，故末步不影响估计。若 $F$ 复，分实虚两份处理。

由 (6) 取 $j=2$，经 Gaussian 卷积后仍在该图有同阶上盖。据[双代表稿 (3)](twin.md#未涂抹纵坐标)前后的图界，代入 (3) 时的误差至多 $C_{F,N}R^{-N}$。对 $A_R$ 用 (4) 的费用至多 $C_n R^{m'}\epsilon^{1+\gamma_*}$，其中 $m'$ 可与 $N,n$ 无关。令 $R=2\epsilon^{-\kappa}$，先取 $\kappa>0$ 充分小，再取 $N,n$ 充分大，即得 (3) 对每一 $F$ 的上盖，$\gamma_0$ 可取 $\gamma_*/2$。每个 $\epsilon>0$ 时左边去绝对值并除以 $\epsilon^{1+\gamma_0}$ 是 $\mathcal S_{\overline W}$ 上连续的反线性泛函。这个空间完备可度量，由一致有界原理得到 (3) 的固定有限半范数。

## 两个半平面内的构造

令 $w=2ab$，暂把 $a,b$ 取为独立 Fourier 变量，$\Im a<0,\ \Im b>0$。此时 $\arg a\in(-\pi,0),\ \arg b\in(0,\pi)$，$w$ 总在割面内。写
$$
        h_{e,\tau}(w)=H(e^2 w)\frac{1-H(w/\tau)}{w},
                         \qquad 0<e,\tau\le1.
$$
其两端的各阶导数在闭割面两岸分别为任意幂快降，包含零端。确实 $\Re w^{\pm\nu}\ge c_\nu |w|^{\pm\nu}$，在零端 $H(w)-1$ 有指数小量，大端 $H(w)$ 有指数小量，微分只需多付固定幂。在每个固定加权半范数，费用至多为 $(e\tau)^{-m}$ 乘常数。

取 $0<c_0<d$，令
$$
 \widehat F_0(a,b,k)= q_{d-c_0}(\log b-x_0)\,
                 \varphi(k) h_{e,\tau}(2ab),\qquad
      \widehat F=\int e^{i(au+bv-ky)}F(u,v,y)\,du\,dv\,dy.
$$
在实边界有 Schwartz 估计。因 $\log b$ 的虚部有界，Gaussian 可支付 $b,1/b$ 的任意幂；剩下的 $a,1/a$ 的幂可用 $w,1/w,b,1/b$ 支付。特别可将 $\widehat F_0$ 乘任意固定多项式及 $b^{-1}$ 的固定次幂，仍有 Schwartz 上盖，且每一固定半范数至多付 $C(e\tau)^{-m}$。在两个实轴的零点以零延拓。逆变换支在 $\overline W$。事实上对 $u>0$ 可把 $a$ 轮廓闭于下半平面，$v<0$ 时把 $b$ 闭于上半平面，所用估计在各闭半平面均成立，另一个变量可先取相应边界值。故逆窗及下列所有乘子给出的窗均可用于 (3)。

## 读出剪切波

取 $n=\partial_v$、$e_y=\partial_y$。按 08 的适配偏振，
$$
       T_{vv}=b^2(t+\ell/2),\qquad \Theta=-M^2\ell,\qquad
         b T_{vy}+k T_{vv}=b^2 M w_0 .
$$
此处 $t,\ell,w_0$ 依次为 $J_t,J_\ell,J_w$ 的波标号，均指真空腿。因此
$$
 \begin{aligned}
      M^2 t+kM w_0
          &=\frac{2ab}{b^2}T_{vv}
                         +\frac{k}{b}T_{vy}+\frac12\Theta .
 \end{aligned}                                                       \tag{7}
$$
用 $\widehat F_0$ 乘右边的三个系数作应力窗。推进只改变 $\log b$，其余 $k,M,2ab$ 保持不变。因此取 $q_{c_0}$ 卷积后即得 (1) 多乘 $1-H(D/\tau)$ 的测试。分别使用 $M^2 t=(2ab-k^2)T_{vv}/b^2+\Theta/2$ 和 $M w_0=(bT_{vy}+kT_{vv})/b^2$ 也允许两列单独读取。

这证明带下截断的 (2)，常数至多 $C(e\tau)^{-m}$。若 $|k|\ge c$，正壳上的 $D\ge c^2$，漏掉的 $H(D/\tau)$ 在每个固定能量图只付 $O_{c,N}(\tau^N)$，任意 $N$ 可取。用 $H_g:\mathcal E_{3/2}\to\mathcal E_{1/2}$ 即可在 (2) 中估该项。取 $\tau=\epsilon^\lambda$，先定 $\lambda>0$ 足够小再取 $N$ 足够大，得到撤下截断的 (2)。两种截断都允许虚移后的 Gaussian 窗或其任意固定阶导数，证明只多一个 $\log b$ 上的固定多项式或常数。

**范围**　$H$ 是本页选定的热测度乘子，不把它当成余弦变换的紧支长度窗。它在正实轴属于快速衰减的光滑函数，减去一后在零点全阶平坦。单独除以 $M^2$ 以取得 $\ell$ 的一般紧支质量窗，以及纵向直接取任意正紧带，均不在上述论证内。
