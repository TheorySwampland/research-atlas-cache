# 三枚面点和一枚远点的两条对边

ising-max-04（t180），Lacia。采用[热偶极 (1)](dipole.md)和[域标中转 (1)–(6)](relay.md)及所引候选前提，另用 10 [三标投影 (1)–(2)](../../20261211-ising-c4-10-replica-coupling/tilt/probe.md)、[三标权 (1)](../../20261211-ising-c4-10-replica-coupling/tilt/triple.md)（73b8db5a）和 09 [三标 (4)–(6)](../../20261211-ising-c4-09/bias/color.md)（c4023256）。对象为题定原格的任一实际切线。仍以 $K(1)=1$，$\Lambda$ 用固定体窗平方标定。所有比较对切线统一。以下是**零背景下正源的二次系数**，没有将实源不等式逐项微分。

## 结论

取互异面点 $x,y,z$，$r=|x-y|,\ d=\operatorname{diam}(x,y,z)$，法向记作 $e$，$k(r)=-K'(r)/r$。用普通磁荷 $\mathcal L$ 和过该面的磁偶极 $\mathcal D_e$，设
$$
 \begin{aligned}
  I(x,y;z)&=r^2\{k(r)-\mathcal L(T_xT_y X(z))\},\\
  H(x,y;z)&=K(r)-\mathcal D_e(T_z X(x)X(y)).
 \end{aligned}
$$
$I$ 是 $r^2 D_z J_0(x,y)$，$H$ 是 $-D_xD_y n_0(z)$。第一项用 $x,y$ 做镜奇对，第二项用另外两点 $z,\infty$ 做镜奇对，均扣去互不作用值后取负。记 $\eta_A(r)=r A'(r)/A(r)$。有
$$
 \boxed{\qquad
    I(x,y;z)\asymp H(x,y;z)\asymp
                         K(d)\frac{A(r)}{A(d)} .
       \qquad}                                                      \tag{1}
$$
在实现该切线的原格列 $R$ 上，右端量级可用 $K(r)P(\lfloor rR\rfloor,\lfloor dR\rfloor)$ 表示，指上下极限均与之可比。这一步由热荷 (4) 和热准乘 (2)，没有定义一条脱离格距列的 $P$ 的连续极限。比只留 $K(d)$ 的上盖在 $r/d\to0$ 时多一份严格幂。

当 $r/d$ 足够小，令 $t=|x-z|$，有某个 $\gamma>0$ 使
$$
 \boxed{\begin{aligned}
   I(x,y;z)&=A(r)\eta_A(r)B(t)[1+O((r/d)^\gamma)],\\
   H(x,y;z)&=A(r)D(t)[1+O((r/d)^\gamma)] .
 \end{aligned}}                                                      \tag{2}
$$
当 $s=\min(|z-x|,|z-y|)$ 满足 $s/d$ 足够小时，
$$
 \begin{aligned}
       I(x,y;z)&=-rK'(r)+O(K(d)(s/d)^\gamma),\\
       H(x,y;z)&=K(r)+O(K(d)(s/d)^\gamma).
 \end{aligned}                                                       \tag{3}
$$
$A,B,D$ 按热偶极稿。这里 $D$ 是负的镜奇响应取相反数，$D$ 不指空间距离或剂量导数。(2) 用到两个不同的正系数。

## 两处近碰撞

先按 $d$ 换回直径一。$I,H$ 同除以 $K(d)$，$A$ 只需同乘一份与半径无关的数，$B,D$ 同乘这份数的倒数再除 $K(d)$。以下取 $d=1$。若 $r$ 足够小，将近对
$$
       F_1=r^2(T_xT_y-k(r)),\qquad F_2=X(x)X(y)-K(r)
$$
分别送到固定小壳，壳到 $z$ 留固定正距。初始先投到半径为 $r$ 小倍数的两枚壳，范数至多 $C K(r)$。用热秩一 (1) 得在固定壳外
$$
              F_i=\Lambda(F_i)\varepsilon(x)
                       +O(A(r)r^\gamma),\qquad
       \Lambda(F_1)=-r A'(r),\quad \Lambda(F_2)=A(r).
$$
余项指壳预测范数，$K(r)P(\lfloor rR\rfloor,R)\asymp A(r)$。对法向腿先固定高度再下降，热系数由径向 $A$ 的两次法向导数得到。高度下降前统一上盖用单镜 (2) 分投两小壳。剩余 $X(z)$ 用普通远磁荷，$T_z$ 用磁偶极，余差均只付常数。于是 (2) 由热偶极 (1) 和 $0<c\le\eta_A\le1-c$ 给出。

若 $z$ 靠近 $x$，则 $T_x X(z)$ 和 $X(x) T_z$ 均为翻号偶且镜奇，在尺度 $s$ 有范数上盖 $C K(s)/s$。单镜 (2) 热行传到固定尺度再付 $C sP(\lfloor sR\rfloor,R)$，故两项都为 $O(A(s))=O(s^\gamma)$，其余远配对有界。$z$ 靠近 $y$ 相同。这给 (3)，其中首项有统一正下界，$-K'(r)$ 可用二点轴向凸性及固定大倍衰减下盖。

## 互相分离的紧集

现有全部距离在 $[a,1]$，$a>0$ 已固定。上盖由分离小壳直接得到。为证明严格下盖，以 $x$ 为原点，取面上 $p$ 满足 $|p|=L$，$L$ 为足够大的固定数，依赖 $a$。用域标中转 (6)，选两组 $F,G$。

* $F=T_xT_y,\ G=X(z)X(\mathbf o)/K(l)$。$E[F\varepsilon(p)]$ 的主项是 $-A'(r)/r$ 乘 $E[\varepsilon(x)\varepsilon(p)]$。确实把 $F$ 先投到固定壳，热秩一 (1) 送到 $p$ 的固定比例远径，另一端热键先投自己的 $L/8$ 壳，余项至多 $C_a L^{-\gamma}$ 乘热键二点的量级。两热键二点用两端乘积 (1) 下盖。故此热配对严格负。$E[G\varepsilon(p)]$ 在 $l\to\infty$ 后为 $B(|p-z|)>0$。
* $F=T_z T_{\mathbf o}/k(l),\ G=X(x) X(y)$。第一项热配对在 $l\to\infty$ 后为 $-D(|p-z|)<0$，用 (2) 的外端改为镜上远法向腿的版本。具体地，对合并内端在 $l/8$ 壳上作单镜首项替换，余项 $O_{a,L}(l^{-\gamma}g(l)/l)$，再乘远腿的 $O(g(l)/l)$，除以 $k(l)$ 即趋零。第二项热配对如上段，主项为 $A(r)$ 乘两热键二点，严格正。

两组的热余量对固定 $L$ 均有统一正下界。用域标中转 (2) 得两组的负协方差均严格正且有统一下界。按格宽、法向高度、远径的顺序取极限，正是 $I/r^2$ 和 $H$。中转只条件在一小片镜像域标，面上的 $G$ 不作任何域标条件之外的固定。由此得到 (1)。

## 接到单对计数

定义 $u_{f,2},q_{f,2}$ 为 09 [实源 (1)](../../20261211-ising-c4-09/bias/positive.md) 中 $u_{\lambda f},q_{\lambda f}=n_{\lambda f}-b_{\lambda f}$ 的 $\lambda^2$ 系数。固定根 $x$，对有界紧支非负面密度 $f$，
$$
 \begin{aligned}
    u_{f,2}(x)&=\tfrac12\iint f(y) f(z) I(x,y;z)\,dy\,dz,\\
    q_{f,2}(x)&=\iint f(y) f(z) H(x,y;z)\,dy\,dz .
 \end{aligned}                                                       \tag{4}
$$
首式直接展开，次式用 09 三标 (4) 的 $q_f(x)=-\int f(z) D_x n_f(z)\,dz$。取泰勒系数后两式也允许任意实 $f$。碰撞只需 $K(d)$ 的可积控制。这与[四个计数](../mirror/count.md)不同，此处两个方向给**同一枚交换前的标签 $y$ 和第三枚指定标签 $z$**。特别对于非负 $f$，可在两式里同时插入任意可测的非负权 $\chi(x,y,z)$，仍有双侧常数比较，只要两积分有限。不要求权在 $y,z$ 互换下对称。

尚缺 (4) 在位置积分或所需实源上的锐比较。对尺度律有 $\eta_A(r)$ 恒定，且 $\eta_A(r) B(t)=2\Delta D(t)$ 应由相应共形协变读出。仅有 (1) 没有此等号，也没有证明任一高阶项沿伸缩不变。
