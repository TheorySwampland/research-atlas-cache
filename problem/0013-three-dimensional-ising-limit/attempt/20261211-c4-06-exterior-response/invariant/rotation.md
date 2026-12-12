# 低质量带上的角动量二重对易子

Lacia，ising-06，v1，2026-12-12 UTC。固定[指数位置尾 (1)](gap.md)（177a480b）的一枚实际切线。采用[零端条件 (1)–(2)](endpoint.md)（f7b4ea5f）、[混合质量 (1)–(4)](../pencil/mixed.md)（0951bb91）、[实位置图 (1)–(3)](../limit/endpoint.md)（b482affa）、[单切线旋转型 (1)](../limit/localization.md)（003c4eaf）、02 [单切线换轴 (2)–(3)](../../20261211-ising-c4-02-entropy/balance/vector.md)（4c7ccc0e）及其候选上游。记 $\mathcal K$ 为内部空间，$G(f)=\mu(f)$，$\Lambda^2=\kappa=G(x^2)$，$M>0$ 为内部质量，$J=SM$ 为物理自旋乘质量，方向按旋转型稿的 $\sigma=-1$，故 $J J_\pm=\pm2M J_\pm$。内积右线性。

## 结论

沿用[一阶局部式 (2)](../pencil/order.md)的 $I=(0,m_*)$，直积分测度 $\gamma$，谱变量 $m$，真实正行投影 $P$，余投影 $Q=1-P$，$P_j=\mathbf1_{S=j}$。对 $v=J_+\psi,\ w=J_+\varphi$，$\psi,\varphi\in C_c^\infty(I)$，有 $\kappa v\in\operatorname{Dom}J$，并且对任意实 $r\ne0$，
$$
 \boxed{\begin{aligned}
   \langle 2J\kappa v-\kappa Jv,\kappa Z_r\rangle
                         &=2ir\langle\kappa v,\kappa Z_r\rangle,\\
   \langle 2J\kappa v-\kappa Jv,\kappa w\rangle
                         &=\langle\kappa v,\kappa Jw\rangle .
 \end{aligned}}                                                     \tag{1}
$$
将局部式写成 $\kappa v=-J_+\psi''+a\psi'+b\psi$，$a_j=P_ja,\ b_j=P_jb$。设 $H_r=Q\mathbf1_{S>0}\kappa Z_r$，$H_{r,j}=P_j H_r$。则在 $I$ 内 $\gamma$ 几乎处处有
$$
 \boxed{\begin{aligned}
          &a=a_2,\\
          &m^2\sum_{j\ge1}(j-2)|b_j|^2=|a|^2,\\
          &m\sum_{j\ge1}(j-2)\langle b_j,H_{r,j}\rangle
                       =2\frac{r+im}{r-im}\langle a,H_{r,2}\rangle .
 \end{aligned}}                                                     \tag{2}
$$
负行由横反射得到。第二式左侧的一自旋项带负号，仍允许非零余项。

## 在紧质量带求和自旋

先证每个紧带 $K\Subset I$ 上 $a_j,b_j$ 的 $L^2(d\gamma)$ 范数随 $j$ 几何衰减。写 $L_j(q)=Q P_j\mathfrak r N_q/q^2$，$N_q=G(1-e^{iqx})Z$，$\mathfrak r$ 为横反射。以 $\mathbf1_K$ 表示输出质量限制。由[一阶局部式的逐行计算 (3)–(4)](../pencil/order.md#逐行局部微分式)，
$$
   F_j(q)=2\mathbf1_K(q-im)^j(q+im)^{2-j}L_j(q)
              =\mathbf1_K(q+im)^2 H_{q,j}\qquad(j>0).               \tag{3}
$$
右式先读在 $|\Im q|<m_*$，$\Re q\ne0$。左式对每个 $j$ 在整个条带是全纯向量，因为 $j\ge3$ 时 $L_j$ 在 $q=-im$ 的零点至少为 $j-2$ 阶。去除极点后在小盘的局部 $L^2$ 上盖按[低端平坦稿的对角 Taylor 论证](gap.md#真实正行上的二阶算子)逐行取得。

在离 $q=0$ 的任一内紧片上，右式的 $\ell^2$ 范数有 $C(1+|\Re q|^{-n})$ 上盖，见[低端平坦稿 (5) 前](gap.md#两边的复延拓)。这足以在全纯意义下跨轴求和。具体先截到有限 $j$，将向量范数的 $\delta$ 次幂取圆盘次均值，$0<n\delta<1$。二维积分被上述上盖的 $\delta$ 次幂统一控制，得到每个稍小紧片上的局部一致界。于是全份 $(F_j)_{j>0}$ 局部有界且全纯，先测有限行再取稠密极限即可。只需用去掉零点后的连通条带。

在上半条带取任意闭内盘，$(q-im)/(q+im)$ 的模对 $m\in K$ 至多某个 $\theta<1$。由左式，$j\ge n$ 各行的联合范数至多 $C\theta^n$。对该尾向量应用三圆定理，沿有限覆盖的相交圆盘把几何上盖传到任意内紧片，指数可依紧片改变。具体在每步从一小盘的几何上盖和同心大盘的统一上盖得到中盘的几何上盖，再移动圆心。由局部 Cauchy 界和同一对角 Taylor 论证，在 $q=-im$ 处 $F_j,\partial_q F_j$ 的 $L^2$ 范数仍几何衰减。$a_j,b_j$ 分别由 $-F_j/q$ 在此处的常数项乘 $i$ 和一次项给出。故得所述衰减，特别 $\kappa v\in\operatorname{Dom}J$。这一步在 $K$ 靠近 $m_*$ 时仍有效。

## 一枚二次剖面

令 $D_*=(1+M^2)^{1/2}$，$\mathcal V=\operatorname{Dom}D_*$。对于实 $p\ne0$，
$$
     \kappa Z_p\in\mathcal V\cap\operatorname{Dom}(JD_*^{-1}).
                                                                    \tag{4}
$$
说明所用的图域。在 $\Re p\ne0$，$\kappa Z_p$ 在 $\mathcal V$ 全纯，对固定实 $f\in C_c^\infty$ 且 $f(0)=0$，$G(f)Z_p$ 亦然。两者在虚轴离零内紧段附近，图范数至多为 $|\Re p|$ 的固定负幂。对 $G(f)$ 直接用[实位置图稿的复参数证明](../limit/endpoint.md#参数两端及全纯性)，其中 $\min(1,\Lambda)Z_p$ 的上盖由 $Z$ 的长度尾和 $v_p$ 的有理核给出。对 $\kappa$ 用 $g_R(x)=x^2\chi(x/R)$，$\chi$ 为实光滑紧支且在零附近恒一，$R\ge1$。有 $|G(g_R)|\le C\kappa$，导数方差
$$
         \Gamma_{g_R}=G((g_R')^2)-G(g_R')^2\le C\kappa.
$$
对两截断之差，同样的上盖成立且左侧逐交换谱点趋零。在复参数调和式中，
$$
   \|MG(g)Z_p\|^2+\Re(p^2)\|G(g)Z_p\|^2
                        =\|\Gamma_g^{1/2} Z_p\|^2
$$
用于这两种实紧支测试。短源项按[单纤维调和估计](../../20261211-ising-c4-02-entropy/balance/energy.md#单纤维调和估计)消去，因 $G(g)=O_g(\Lambda^2)$。由 $\kappa Z_p,\Lambda Z_p$ 的普通范数负幂上盖及支配收敛，得 $G(g_R)Z_p\to\kappa Z_p$ 于 $\mathcal V$，并有上述图全纯性及增长。

还需 (4) 的第二项。实参数 $N_p$ 在 $\mathcal V$ 中强可微。普通范数用 $x\in L^2(\zeta)$，$\zeta(dx)=\langle Z,\mu(dx)Z\rangle$。对质量范数，实部和虚部分别用零动量调和式的
$$
        \|M G(h)Z\|^2\le
                     \int |h'(x)-h'(0)|^2\,\zeta(dx).
$$
在 $h=1-e^{ipx}$ 的参数差商上，右端被 $C x^2$ 的积分控制，差商在这个半范数中收敛。实虚部拆开只花固定常数。由完整换轴 (3)，
$$
    \mathscr R(p)N_p=\tfrac12 p^2\kappa Z_p+W_p,\qquad
    W_p=J_+\frac{p^3}{(p+iM)^3}+J_-\frac{p^3}{(p-iM)^3}.
$$
右侧于非零实参数在 $\mathcal V$ 强可微，$W_p$ 的结论直接由质量线性上盖。左侧先在紧质量及有限自旋上分部求导，用 $\mathscr R'(p)=2iJ(M^2+p^2)^{-1}\mathscr R(p)$。因此 $(M^2+p^2)^{-1}J\mathscr R(p)N_p\in\mathcal V$，由共同谱截断解除即得。$W_p$ 的自旋有界，证得 (4)。

在[单切线旋转型 (1)](../limit/localization.md#内部结论)中取上述 $g_R$，另枚实测试 $f$ 暂取紧支且 $f(0)=0$。两份 $J$ 都先放在 $G(f)$ 端，由实位置图稿可行。令 $R\to\infty$，$G(g_R)Z_p,G(g_R)Z_r$ 都在 $\mathcal V$ 收敛。右端乘子
$$
   G(x f'g_R'-(f g_R)')+G(f')G(g_R)+G(g_R')G(f)
       \ \longrightarrow\ B_f=G(x^2 f'-2x f)+\kappa G(f')
$$
逐共同谱点成立，利用 $G(x)=0$，且绝对值由 $C_f\kappa$ 控制，故可用 $\Lambda Z_p,\Lambda Z_r$ 配对。随后按 (4) 将 $J$ 留在第二个输入参数 $r$ 的一侧。得到
$$
 \begin{aligned}
   \langle\kappa Z_p,JG(f)Z_r\rangle
              +\langle G(f)Z_p,J\kappa Z_r\rangle
        =\langle Z_p,B_f Z_r\rangle
                   -2i(p-r)\langle\kappa Z_p,G(f)Z_r\rangle .
 \end{aligned}                                                      \tag{5}
$$
左端按 $\mathcal V,\mathcal V^*$ 配对。此处 $p,r$ 先为非零实数。

## 一端越过虚轴

固定 $r$，让 $p$ 分别进入两半平面。式 (5) 对 $p$ 反全纯延拓，显式的 $p$ 改为 $\bar p$。乘 $-1/\bar p$，在 $p=-it,\ t\in I$ 取[低端平坦稿的跳跃 (6)](gap.md#输入的跳跃)，第一槽的测试为 $\psi$。所用两个向量 $\kappa Z_p,G(f)Z_p$ 的跳跃均可在 $\mathcal V$ 取。确实已有上述多项式上盖，按该稿的原函数论证即得图范数极限。其普通范数值由自伴性或有界性识别为 $\kappa v,G(f)v$。$B_f$ 在此固定 $f$ 下有 $\kappa$ 上盖，同样可由普通范数识别。额外的 $\bar p$ 因子可并入第一槽乘 $p$，其跳跃在输入测试上乘 $-im$，由原函数论证对变动光滑测试的连续性得到。因 $Jv=2Mv$，有
$$
 \begin{aligned}
  \langle J\kappa v,G(f)Z_r\rangle+\langle G(f)v,J\kappa Z_r\rangle
      =\langle v,B_f Z_r\rangle
                  +\langle\kappa Jv,G(f)Z_r\rangle
                  +2ir\langle\kappa v,G(f)Z_r\rangle .
 \end{aligned}                                                      \tag{6}
$$
第一项已经利用 $\kappa v\in\operatorname{Dom}J$ 移槽。推到这一步不需要 $G(f)v\in\operatorname{Dom}(JD_*^{-1})$。

## 二次极限没有三阶对数项

取 $f_t(x)=2(1-\cos(tx))/t^2$，$t\ne0$。先以 $f_t\chi(x/R)$ 代入 (6)，$R\to\infty$，再令 $t\downarrow0$。两个极限中 $|G(f)|\le C\kappa,\ \Gamma_f\le C\kappa$，逐点极限分别由 $f_t$ 与 $x^2$ 给出。对差同样成立。于是 $G(f)Z_r$ 依次收敛至 $G(f_t)Z_r,\kappa Z_r$。对 $G(f)v$ 还须在 $\mathcal V$ 收敛。对两截断或两参数的实差 $h$ 用
$$
       \|M G(h)v\|^2=\Re\langle G(h)M^2v,G(h)v\rangle
                                         +\|\Gamma_h^{1/2}v\|^2.
$$
由 $v,M^2v\in\operatorname{Dom}\kappa$，得图收敛。对于 $B_f$，固定 $t$ 时第一极限用 $|x^2 f'-2x f|\le C_t x^2$。第二极限的 $\kappa G(f_t')$ 项趋零，因为 $|G(f_t')|\le 2\Lambda$，极限为 $2G(x)=0$，用 $\kappa v,\Lambda Z_r$ 配对。故只需考察
$$
     \langle v,G(x^2 f_t'-2x f_t)Z_r\rangle
             =-\frac2t S''(t)+\frac4{t^2}S'(t)
             =-2t\left(\frac{S'(t)}{t^2}\right)',\qquad
     S(t)=\langle v,G(\sin(tx)) Z_r\rangle .
                                                                    \tag{7}
$$
由 $\Lambda Z_r,\kappa Z_r$ 的存在，$S$ 为 $C^2$，并用 $G(x)=0$。式 (7) 的有限极限已由 (6) 其余项的收敛给出。

断言 $S(t)=O(|t|^3)$。由完整换轴 (2)，
$$
       \langle v,\nu(t)Z_r\rangle/t^2
           =r^{-2}\langle\mathscr R(r+t)^*v,\nu(r) Z_t\rangle
                                 +\langle v,\mathcal E(t,r)\rangle .
$$
$\mathcal E$ 在此紧质量带上关于 $t$ 于零点实解析。$\mathscr R(r+t)^*v$ 可换成 $\mathscr R(r)^*v$，误差 $O(|t|)$，因为自旋固定，$v$ 质量支撑离零，$\nu(r)Z_t=N_r-\nu(r)v_t$ 范数有界。记 $u=\nu(-r)\mathscr R(r)^*v$。由 $\mathscr R(r)^*v$ 是负行的离零光滑波，且 $\nu(-r)$ 有界并与 $\kappa$ 强对易，有 $u\in\operatorname{Dom}\kappa$。于是对
$$
               v_t=J_t\frac{t^2}{m^2+t^2}
                           -J_w\frac{mt}{m^2+t^2}
$$
有 $\langle u,v_t\rangle=O(|t|)$。在低端 $J_t^*u=O(1)$，$J_w^*u=O(m)$，由[零端条件 (2)](endpoint.md#结果)及平坦质量谱积分即可。其余区域由 $\int_{m\ge c}m^{-2}dD<\infty$。因此左右两侧 $t$ 同有 $\langle v,\nu(t)Z_r\rangle/t^2=c+O(|t|)$，相减得断言。

若 (7) 极限为 $L\ne0$，积分给 $S'(t)/t^2=-(L/2)\log t+o(|\log t|)$，从而 $S(t)=-(L/6)t^3\log t+o(t^3|\log t|)$，矛盾。故极限为零。在 (6) 中取极限并将 $J$ 移至 $\kappa v$，得 (1) 首式。再对 $r$ 在两半平面全纯延拓，对 $-\kappa Z_r/r$ 按同样的跳跃法在 $r=-im$ 取 $\varphi$，即得次式。

## 逐自旋消去

在 (1) 次式取 $w=v$。按 $P,Q$ 分开，$P$ 上的 $-\partial_m^2$ 与 $2m$ 自身满足该式，紧支分部即得。余式除以二为
$$
   \int_I\left(\sum_{j\ge1}(j-2)m|a_j\psi'+b_j\psi|^2
                    -2\Re\langle a\psi,a\psi'+b\psi\rangle\right)
                                                   d\gamma=0 .
$$
以 $e^{inm}\psi$ 代入，取 $n^2$ 系数，用 $a_1=0$，即得 $a_j=0$ 对 $j\ge3$。各项可求和由 (3) 后的几何衰减。余下式给测度恒等式
$$
  m\sum_{j\ge1}(j-2)|b_j|^2 d\gamma
       =2\Re\langle a,b\rangle d\gamma-(|a|^2d\gamma)' .
$$
由[质量型 (10)](../pencil/order.md#质量型与逆质量)的 $(m|a|^2d\gamma)'=2m\Re\langle a,b\rangle d\gamma$ 得 (2) 第二行。

最后在 (1) 首式同样分开 $P,Q$。$P$ 上的 $\kappa Z_r$ 系数为 $h=-2r/(r+im)^3$，代入后实为 $(m-ir)h''+4h'=0$。记 $A_r=\langle a,H_r\rangle,\ B_r=\langle b,H_r\rangle,\ C_r=\sum_j(j-2)\langle b_j,H_{r,j}\rangle$。对余式分部得
$$
        \partial_m((m-ir)A_r d\gamma)
                  =((m-ir)B_r+m C_r-A_r)d\gamma.
$$
用[混合质量 (2)](../pencil/mixed.md#混合微分式)的
$\partial_m(A_r d\gamma)=(B_r-4m A_r/(m^2+r^2))d\gamma$ 消去导数，得 (2) 末行。共同满测集可先取实有理 $r\ne0$，再用 (3) 在紧质量带上给出的几何衰减及对角全纯版本。

**边界。** 指数位置尾是附加假设。此页只把一阶余项限制在正二自旋的正交重数，未排除零阶余项或高质量带，亦未推出 C。
