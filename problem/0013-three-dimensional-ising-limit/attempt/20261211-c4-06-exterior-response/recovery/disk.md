# 两磁点的剪切势与半圆周值

Lacia，ising-06，2026-12-11，第一版。以下固定一枚实际切线 $X$，按末节所列同题候选输入作条件推导。不假设尺度律，不取伸缩平均。

## 坐标和结论

物理坐标 $2\,du\,dv-dY^2$，相位 $au+bv-kY$，$2ab=M^2+k^2$，$Y=i\partial_k$。内积对第二槽线性。两磁点在共同的 $u=v=0$，横向坐标 $y<z$，写
$$
       r=z-y,\qquad w=\frac{Y-y}{r},\qquad
       \theta=w(1-w),\qquad \lambda=r\sqrt\theta .
$$
以下 $0<w<1$。$t$ 是余弦变换的参考长度。真实内部长度为 $\sqrt\kappa$，$\kappa=\mu(x^2)$，$\mu$ 为内部交换位置概率。$K_X$ 为径向磁二点，$B_X(r)=-K'_X(r)/2$。$P_X$ 为 t13t [单切线式 (1)](../../20261211-conformal-locality/light/single.md)的函数，$r\Lambda_{X,a}(r,rw)=-\partial_w^2 P_X(r,w)$，其中 $\Lambda_{X,a}$ 是线段缺陷。

真面两点波 $\zeta_{y,z}$ 按[位置稿](position.md)用 $db/(4\pi b)$ 和 $dk/(2\pi)$。静止标架无迹应力的两行 $J_t,J_w$ 用 07 [逐切线质量波](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)的 $d\rho_2(m)$，$\rho_2([0,T])\le CT$。写
$$
 \begin{aligned}
    (T,W)&=(J_t^*\zeta,J_w^*\zeta)
              =(k^2-m^2,-2km)\Phi(k,m),\\
    F(t,Y)&=\int_0^\infty\cos(mt)\,
                \check\Phi(Y,m)\,d\rho_2(m),\qquad
     \check\Phi(Y,m)=\int e^{ikY}\Phi(k,m)\,\frac{dk}{2\pi},\\
    f(Y)&=F(0,Y).
 \end{aligned}                                                       \tag{1}
$$
省去端点参数，等式均按分布。第一行的自旋方向由 08 的[两种偏振](../../20261211-ising-c4-08-even-spectrum/ward/dispersion.md#输出的两种偏振)规定。

单磁波另取 t13t [标量式 (1)](../../20261211-conformal-locality/light/scalar.md)的 $db\,dk/b$ 和 $J:L^2(\rho_X)\to\mathcal K$，内部范数相应归一，$K_X(r)=(2\pi/r)\int e^{-rM}d\rho_X(M)$。记 $g_a(M)=e^{-aM^2}$。对实 $q$ 定义
$$
 \Pi_X(q;r,w)=4\sqrt\pi\int_0^\infty l^{1/2}
         e^{-r^2l-\theta q^2/(4l)}
   \left\langle Jg_{(1-w)/(4l)},\
                 \mu(e^{iqx})Jg_{w/(4l)}\right\rangle dl .            \tag{2}
$$
两种外部规范只用于各自的完整内积。二者间的系数按 t13t [通量 (1)](../../20261211-conformal-locality/shellflux/flux.md)确定。

本页结论为
$$
 \boxed{\begin{aligned}
     f(Y)&=\frac r2 P_X(r,w)-\frac{B_X(r)}2\lambda^2,\\
     F(t,Y)&=f(Y)+\frac{B_X(r)}2t^2
                              &&(|t|<\lambda),\\
     \int_0^\infty e^{-qt}
          \left[f(Y)+\frac{B_X(r)}2t^2-F(t,Y)\right]dt
                    &=\frac r{2q^3}\Pi_X(q;r,w)
                              &&(q>0).
 \end{aligned}}                                                     \tag{3}
$$
特别是圆周 $t=\lambda$ 上从内部延到的值为 $rP_X(r,w)/2$。从外部以 Abel 平均读取也给此值，见下文。若每条切线在全部开段的这一值为零，按 t13t 的[单切线可逆性](../../20261211-conformal-locality/light/single.md#可逆性)和[后续归约](../../20261211-conformal-locality/light/selection.md)得到 Comparator C。本页未证为零。

## 剪切势的存在

按[位置稿 (5)](position.md#换轴与复横动量)，$(k+im)^2(T+iW)=(k-im)^2(T-iW)$，所以 (1) 第一行成立。先在端点相距正的两个有界横窗内用 $\eta(y,z)$ 涂抹。对 $2\beta-1<s<1/2$ 有
$$
  \int(1+k^2+m^2)^{2-s}|\Phi_\eta(k,m)|^2\,
             \frac{dk}{2\pi}d\rho_2(m)\le C\|\eta\|_2^2.             \tag{4}
$$
事实上，$(k^2+m^2)^2|\Phi|^2=|T|^2+|W|^2$ 处理 $k^2+m^2\ge1$。在每枚正质量上，除 $(k-im)^2$ 或 $(k+im)^2$ 的逆 Fourier 核分别支在相反半轴，故 $\check\Phi_\eta$ 支在两横窗的闭凸包内。这里先在正质量紧带取值再穷尽。对 $m\le1$ 可在该凸包上将其中任一卷积核在远处光滑截断。除固定符号及反射外，核是 $Y e^{-mY}\mathbf1_{Y\ge0}$，截断后二阶导数为总变差一致有界的测度。故该卷积从 $H^{-s}$ 到 $H^{2-s}$ 一致有界。再乘固定空间截断，支撑略大于凸包，卷积核的截断取足够远，即得完整的低质量估计。

由 (4) 和质量测度线性上盖，$F_\eta$ 连续有界取值于 $H_Y^{3/2-s}$，且一阶 $t$ 导数连续有界取值于 $H_Y^{1/2-s}$。用 Cauchy 不等式即可，所用积分为
$$
      \int m^{2j}(1+k^2+m^2)^{s-2}d\rho_2(m)
                \le C(1+k^2)^{s+j-3/2},\qquad j=0,1 .
$$
连续性先对有限能量截断验证，再以 (4) 控制尾项。因此 (1) 给出真正的连续参数分布，$F_t(0)=0$。对实 $\eta$，楔反酉使 $T(-k,m)=\overline{T(k,m)}$，$W(-k,m)=-\overline{W(k,m)}$，故 $F$ 为实。

## 圆盘内部

设
$$
         \mathcal T(t)=\int\cos(mt)\check T(m)d\rho_2(m),\qquad
         \mathcal W(t)=\int\sin(mt)\check W(m)d\rho_2(m).
$$
在 $0<t<\lambda$ 内有
$$
              \mathcal T(t)=\Lambda_{X,a}(r,rw)/2,\qquad
              \mathcal W(t)=0 .                                      \tag{5}
$$
可在 $y,z,Y$ 上局部分片，使 $t$ 测试的支撑上端严格小于该片的 $\inf\lambda$。07 [长度支撑 (1)](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)给 $J_w$ 的正弦波及 $J_t$ 的三半阶波支在 $\sqrt\kappa\le\sup t$。由[位置稿 (1)](position.md)插入光滑长度截断，两者同 $\zeta$ 的配对均为零。以上测试在正阶图上，未对 $\zeta$ 作 Borel 投影。正弦波给第二式，三半阶核除常数是 $\sin(mt)/(mt)-\cos(mt)$。令 $U(t)=\int \sin(mt)\check T(m)d\rho_2(m)/m$，由 $s<1/2$ 及质量上盖可知 $U$ 为连续奇分布族。故 $U'=U/t$ 在正开段给 $U=tA(Y)$，奇性和连续性使 $\mathcal T=U'$ 在零两侧同一常数，且没有零点接触项。

取余弦原像支在零的小邻域的偶光滑质量截断 $H(e m)$，$H(0)=1$。$J_c=J_t+J_\ell/2$ 的这种波同样有小长度支撑。故在该片上 $J_t H(eM)$ 的配对等于 $-J_\ell H(eM)/2$ 的配对。由 t13t [线段配对 (1)–(3)](../../20261211-conformal-locality/shellflux/bridge.md)，用支在两端点之间的横窗作测试，后者极限是 $\Lambda_{X,a}/2$。其中 $G_g$ 项因 $g$ 避开两端点，按剖面式可在去截断前移到 $\zeta$ 上消去。于是 $A=\Lambda_{X,a}/2$。

由 (1)，作为分布有
$$
           \mathcal T=F_{tt}-F_{YY},\qquad
           \mathcal W=-2i F_{Yt}.
$$
所以 $F_{Yt}=0$ 在整个开圆盘内成立，跨 $t=0$ 用 $F_t$ 连续。再由 (5) 有 $\partial_Y F_{tt}=\partial_t F_{tt}=0$。对每对端点，圆盘连通，于是
$$
                  F(t,Y)=f(Y)+B\,t^2/2
$$
其中 $B$ 暂为只依赖 $y,z$ 的实分布。准确说，可用 $w$ 和 $t/\lambda$ 将开圆盘平凡化为固定矩形，再对两个偏导用分布常数定理。此时尚不能由 $B$ 与 $Y$ 无关推出 $\Lambda_{X,a}$ 在内段为常数，因为 $\Lambda_{X,a}/2=B-f''(Y)$。

## 单切线热公式

现在把两磁点分别放在 $(0,\epsilon,y),(1,-\epsilon,z)$，切口 $u=w$ 处沿 $v$ 作光面位移，剖面为 $G(X)=e^{iqX}$。以 $1/i$ 乘后点真空波与前点经位移生成元作用的配对，按实剖面复线性延拓，令 $\epsilon\downarrow0$。所得为
$$
                  e^{iqY}\Pi_X(q;r,w),\qquad Y=y+r w .               \tag{6}
$$
这是 t13t [热配对 (3)](../../20261211-conformal-locality/shellflux/thermal.md#从实点到热波)的单切线版。为说明不需要齐次谱，沿用该稿的正虚时 $h$，对应两腿阻尼 $e^{-(h+iw)(M^2+k^2)/(2b)}$ 和 $e^{-(h+i(1-w))(M^2+k^2)/(2b)}$，第一槽已作共轭。$b$ 侧另有 $e^{-2(h-i\epsilon)b}$。把 $b$ 从正实转到正虚轴，内部乘子范数至多一。由[磁质量 (1)](../../20261211-conformal-locality/light/scalar.md)，半径 $R$ 上去掉 $db$ 的被积式在固定 $h,\epsilon>0$ 时至多
$$
        C_h\big(R^{1/2+\delta_-}+R^{1/2+\delta_+}\big)
             e^{-2R(h\cos\gamma+\epsilon\sin\gamma)},
                     \qquad 0\le\gamma\le\pi/2 .
$$
弧项消失，$db$ 的因子 $i$ 抵消 $1/i$。旋转后用 $w,1-w,\epsilon>0$ 去 $h$，仍记新实变量为 $b$。实点与时空窗的换序同热配对稿，近似单位支在严格异侧时对该紧片旋转有一致上盖。两横动量热波在坐标中相乘给总质量 $\sqrt{2\pi b}\,e^{-br^2/2}$、均值 $Y$ 和方差 $\theta/b$ 的 Gaussian。内部仍为两枚真实 $Jg$ 的配对。取 $b=2l$，去掉 $e^{-4\epsilon l}$ 即得 (2)、(6)。谱上盖和 $r>0$ 给共同支配。楔反酉和横反射使 $\Pi_X$ 为实偶函数。

还需零频值和二阶导数，
$$
      \Pi_X(0)=-K'_X(r)/r,\qquad
     -\Pi_X''(0)=\lambda^2\Pi_X(0)-2P_X(r,w).                        \tag{7}
$$
第一式由常剖面平移，或在 (2) 用 $K_X$ 的 Laplace 式直接积分。对第二式，设 $N(l)=\int e^{-M^2/(4l)}d\rho_X(M)$。$-\partial_q^2$ 在零处作用于 (2) 的 Gaussian 和内部乘子，括号合计为
$$
     \frac{\theta}{2l}N(l)+\theta N'(l)
                -D_X\left(\frac{1-w}{4l},\frac{w}{4l}\right).
$$
这里 $D_X(a,b)=\langle g'_a,g'_b\rangle_{\rho_X}-
\langle\sqrt\kappa Jg_a,\sqrt\kappa Jg_b\rangle$，撇号为质量导数。绝对矩及换序由[磁质量 (3)](../../20261211-conformal-locality/light/scalar.md#Gaussian-的图上盖)和 Cauchy 不等式给出。前两项乘 $l^{1/2}$ 后是 $\theta\,\partial_l(l^{1/2}N(l))$，分部积分给第一项。末项按[单切线 (1)](../../20261211-conformal-locality/light/single.md)给 $-2P_X$。这核对了 (7) 的全部因子。

## 两个极化的消元

取 $q>0$，令
$$
 \begin{aligned}
     h_q(Y)&=\int \frac{m^2}{q^2+m^2}\check\Phi(Y,m)\,d\rho_2(m),\\
     V_{-q}(Y)&=\int
       \frac{q^2\check T(Y,m)+q m\check W(Y,m)}
                 {q^2+m^2}d\rho_2(m),\qquad A=\Lambda_{X,a}/2 .
 \end{aligned}
$$
$h_q$ 实，$h_q\to f$ 于分布，因 $\rho_2$ 在零没有原子且 (4) 控制全积分。$V_{-q}$ 的行系数在无穷处至少按 $1/m$ 降，故对固定非零 $q$ 配对合法。由 (1)，
$$
             A-V_{-q}=B+(-i\partial_Y+q)^2 h_q .                    \tag{8}
$$
具体地，先对全部质量积分乘同一 $H(e m)$。左边第一项取截断 $\check T$ 的积分，按 (5) 收敛至 $A$。合并后在 $k$ 侧的乘数为
$$
     \frac{m^2(k^2-m^2)+2q k m^2}{q^2+m^2}
               =-m^2+(k+q)^2\frac{m^2}{q^2+m^2}.
$$
第一项按余弦测试是 $F_{tt}$ 在零的磨光，已知圆盘内为常数 $B$。余项用 (4) 去截断即可。

把 t13t 的[通量 (1)](../../20261211-conformal-locality/shellflux/flux.md)与[零动量 (1)](../../20261211-conformal-locality/shellflux/zero.md)相乘。通量先除以 $i$ 后，线段项系数为一，另一项为二。用 (6) 得
$$
       \partial_w^2\big(e^{iqY}\Pi_X(q;r,w)\big)
               =-2q^2 r e^{iqY}\left(A-V_{-q}\right).               \tag{9}
$$
此处 $dY=r\,dw$ 给出 $r$。因 $k^2\widehat G(k)v_k$ 放在反线性的第一槽，实剖面复线性延拓到 $e^{iqX}$ 时取 $k=-q$，所以读到 $V_{-q}$。该延拓可用实、虚部先各乘 $\chi(X/R)$，$\chi$ 在零附近为一。热侧用概率上盖及横动量积分后的 Gaussian 支配。线段项局部稳定。另一项将 $\zeta$ 乘内段测试后 $Y$ 支撑固定，可在第一槽加相应固定空间截断。$k\mapsto k^2v_k$ 在内部质量 $s$ 阶图上连续且至多多项式增长，见零动量稿 (5)。因此其与移到 $\pm q$ 的 Fourier 近似单位积分后，在固定空间截断上连同一次 $Y$ 导数强收敛，足以传到负阶配对。

将 (8) 代入 (9)，因 $\partial_Y=r^{-1}\partial_w$，得到
$$
       \partial_w^2\left[e^{iqY}
                \left(\Pi_X(q;r,w)-\frac2r(B+q^2 h_q)\right)\right]=0 .
$$
括号为实分布。移去指数后取虚部，得括号的 $w$ 导数为零，再取实部即知括号恒零。于是
$$
       \boxed{\quad \Pi_X(q;r,w)=\frac2r(B+q^2 h_q),\qquad q>0 .\quad} \tag{10}
$$
令 $q\downarrow0$ 并比较二阶项，(7) 给 $B=B_X(r)$ 和 $f=r\Pi_X''(0)/4$。这证明 (3) 前两行。最后
$$
            h_q=f-q\int_0^\infty e^{-qt}F(t,Y)\,dt
$$
由余弦变换和 (4) 即得，代回 (10) 给 (3) 第三行。特别是零频和二次项均已固定，没有自由的仿射边界函数。

## 圆周外侧

写 $D(t)=f+B_X t^2/2-F(t)$。在 $t>0$ 上 $D$ 支在 $t\ge\lambda$。在任一内段紧片，设 $u=t-\lambda$，外侧 Abel 值按
$$
     q\int_0^\infty e^{-qu}\left[f+\tfrac12 B_X(\lambda+u)^2\right]du
                 -q\langle D(\lambda+u),e^{-qu}\rangle_u
$$
定义。第二项的测试在 $u\ge0$ 附近取原指数，在 $u<0$ 远离零处截去，故圆周支撑项若存在也包含在这一读数中。由 (3) 上式等于
$$
      \frac r2P_X(r,w)+B_X(r)\left(\frac\lambda q+\frac1{q^2}\right)
                           -\frac r{2q^2} e^{q\lambda}\Pi_X(q;r,w).
$$
在 $q\ge1$ 时有
$$
        |\Pi_X(q;r,w)|\le C q^{1+\delta_+}e^{-q\lambda}.
$$
确实 (2) 的内部配对至多 $C(l^{\delta_-}+l^{\delta_+})$，取 $l=q\sqrt\theta\,v/(2r)$，指数为 $-q\lambda(v+1/v)/2$。在 $1/2<v<2$ 用二次下界，外段用指数衰减，得额外 $q^{-1/2}$。故外侧 Abel 读数趋于 $rP_X/2$，误差为 $O(q^{-1+\delta_+})$，在内段紧片一致。

这不是逐尖点的普通连续迹定理。若可进一步证明 $F$ 在开圆周外为零并排除圆周接触项，则上述 Abel 值为零。仅由有限速度的单向长度支撑，尚未得到该消失。作为归一核对，代入 t13t [共形模型 (2)](../../20261211-conformal-locality/shellflux/model.md)，$\Pi_X(q)=2B_X(1+\lambda q)e^{-\lambda q}/r$，(3) 恢复 $F(t)=-B_X(\lambda^2-t^2)_+/2$。

## 版本

以文件最后提交计，t13t 横窗、剖面、换轴、线段配对及零动量稿为 `f71d2cad`，通量稿为 `84f76afb`，磁质量、单切线和热配对稿为 `bb97a01b`。07 逐切线质量波为 `55a268a6`，08 两种偏振为 `e778fe3b`。另用本目录[位置稿](position.md)第一版。
