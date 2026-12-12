# 任意发散速率的真面白噪声与压强

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 使用[垂直鞅差 (1)–(6)](slab.md)及其前提、t16w 的[远面预测][remote]、[白噪声][noise]、[压强][pressure]、[逆质量迹的法向导数 (4)、(6)][boundary]。沿用这些候选输入。下文 $X$ 是一条实际切线，无需尺度协变或不变测度，$\xi$ 是其真面磁迹。取 $U_t(y)=E[\Theta(y,t)\mid\xi]$，$A$ 为正时间生成元，$M^2=A^2-|p|^2$ 为质量平方。置
$$
       J_h=\frac{\pi}{12}\int_h^1 s^5 b_X(s)\,ds,\qquad
       B_h(f)=\int_h^1 t U_t(f)\,dt,\quad
       V_h=A^{-2}U_h,\quad Q_h=M^{-2}U_h .
$$
$Y_h$ 是[远面稿 (1)][remote]的读数。$B_h$ 是本页新记号，与[鞅差稿](slab.md)中的无量纲迹二点 $B(s)$ 不同。

## 结论

固定光滑紧支实面窗 $f$。对 $L_h$ 取 $B_h(f)$、$V_h(f)$ 或 $Y_h(f)$ 均有
$$
 \boxed{\begin{aligned}
       \log E e^{\lambda L_h}
           &\le C_f\lambda^2 (1+J_h),\qquad \lambda\in\mathbb R,\\
       \log E e^{\lambda L_h}
           &=\tfrac12\lambda^2 J_h\|f\|_2^2
                   +O_{f,M_0}\big(\sqrt{(1+J_h)\log(2+J_h)}\big),
                           \qquad |\lambda|\le M_0 .
 \end{aligned}}                                                     \tag{1}
$$
常数对切线和 $0<h\le1$ 一致。令 $h\downarrow0$。

* 若 $J_0<\infty$，则上述三种读数都在每个固定有限阶矩中各有极限。$V_h(f)-Y_h(f)$ 趋于零。$Q_h(f)$ 在二次空间有极限。
* 若 $J_0=\infty$，只需此项，则对任意有界全场读数 $G$，有
$$
    E[G e^{i L_h/\sqrt{J_h}}]\longrightarrow
                      E[G] e^{-\|f\|_2^2/2}.                         \tag{2}
$$
  这里 $L_h$ 还可取 $Q_h(f)$。前三种读数也可将指数中的 $i$ 换成固定实数 $\lambda$，右侧高斯因子换成 $\exp(\lambda^2\|f\|_2^2/2)$。同一真面上，以 $J$ 作时间可取有限组时刻，极限是独立于原场、空间为标准白噪声的布朗运动的有限维分布。

于是对于非零 $f$，$Q_h(f)$ 有二次极限当且仅当 $J_0<\infty$。这和给定远处记录后的投影有极限不同。没有把指数矩结论传给 $Q_h$。对前三种读数，(1) 还给出 $J_0=\infty$ 时 $L_h/J_h$ 按速度 $J_h$ 的大偏差率函数 $x^2/(2\|f\|_2^2)$，$f\ne0$。例如对 $x$ 以参数 $x/\|f\|_2^2$ 指数倾斜，在倾斜律下用 (1) 于这一参数的两个小偏移，即得 $L_h/J_h$ 指数集中在 $x$ 附近。反倾斜给开区间下界，闭集上界由指数 Markov 和指数紧性给出。

## 两端误差

(1) 首行对 $B_h$ 即[鞅差 (2)](slab.md)。按[远面稿][remote]有
$$
       V_h-B_h=-h\int_h^1 U_t\,dt+\int_1^\infty (t-h)U_t\,dt .
$$
第一项按[鞅差 (1)](slab.md)取 $a(t)=-h/t$，有统一的次高斯上盖，$J_0<\infty$ 时参数趋零，因为 $D_t\to0$。第二项配 $f$ 后一致有界且中心化，并按上确界收敛，因 $\|U_t(y)\|_\infty\le C t^{-3}$。

对 $Y_h-V_h$ 的单点平移族，可按[面片稿 (7) 之后][patch]写成半宽 $a=h,2h,\dots$ 的中心化翻号偶面片项之和。每层幅度至多
$$
                     C D_h\,a^{-1}(h/a)^{\kappa'}
                           \qquad (0<\kappa'<\kappa).
                                                                    \tag{3}
$$
这里 $\kappa>0$ 为严格壁臂超出一的幂，取 $0<\kappa<1$。说明多出的 $D_h$。由[远面稿 (1)、(3)][remote]的证明，
$$
     Y_h-V_h=-\Pi_{y,h} V_h+
        \int_0^\infty \min(t,h)(1-\Pi_{y,h})U_t\,dt .
$$
$U_t$ 的壳上盖可乘 $C D_t$，且 $D_t\le D_h\max(t/h,h/t)^\delta$，与[鞅差稿](slab.md)相同。首项至多 $C D_h/h$。第二项对 $a\ge h$ 的未预测尾，按嵌套关系把投影半宽 $h$ 换成 $a$，上盖
$$
     C\int_0^\infty\!\min(t,h)t^{-3}D_t\,
                \min(1,(t/a)^{1+\kappa})dt
             \le C D_h\,a^{-1}(h/a)^\kappa ,
$$
其中选 $\delta<\min(\kappa,1-\kappa)$，按 $t<h$、$h<t<a$、$t>a$ 积分。相邻投影相减即得 (3)。按[压强稿 (2)][pressure]的局部读数版，每层与 $f$ 积分所得次高斯参数至多 $C D_h(h/a)^{\kappa'}\|f\|_2$，此处参数指对数指数矩上盖中平方根的系数。求和给 $C D_h\|f\|_2$。因此 (1) 首行对三者都成立，$J_0<\infty$ 时亦得上述收敛。最后 $Q_h(f)-V_h(f)$ 由[法向导数稿 (4)][boundary]有统一的二次上盖和强极限。

## 真空配对

先考察
$$
                  H_{u,v}(f)=\int_u^v t U_t(f)\,dt ,
                       \qquad 0<u<v\le1 .
$$
由反射及面分隔，$E U_t(y)U_s(z)=b_X(\sqrt{(t+s)^2+|y-z|^2})$。所以
$$
       E H_{u,v}(f)^2=(J_u-J_v)\|f\|_2^2+O_f(1).                  \tag{4}
$$
确实，将窗的平移相关换成零点值时，乘距离一次的核积分由 $b_X(r)\le C r^{-6}$ 上盖于 $C(t+s)^{-3}$，再乘 $ts$ 在单位方形可积。余下是 $ts\,k_X(t+s)$ 在 $[u,v]^2$ 上的积分，其中 $k_X(a)=2\pi\int_a^\infty r b_X(r)\,dr$。可把区域换成第一象限内 $u\le t+s\le v$，误差一致有界。上端只多出 $v\le t+s\le2v$，下端差按 $C\int_0^u t\,dt\int_{u-t}^\infty s(t+s)^{-4}ds\le C$。按 $t+s$ 积分即 $\int_u^v a^3 k_X(a)da/6$，换序并去掉两端误差给 (4)。两个不交高度区间的交叉项也为 $O_f(1)$，在中间端点 $r$ 用 $\int_0^r t\,dt\int_r^\infty s(t+s)^{-4}ds\le C$ 即可。允许两枚不同的窗。

## 只用累计量切分面片

以下可取 $J=J_h$ 充分大，$J$ 有界时 (1) 次行已由首行及 Jensen 给出。选 $1<\nu<\min(1+\kappa,2\alpha)$，并取
$$
       \ell=J^{-4},\qquad d=J^{-6},\qquad m=J^{-7},
           \qquad a=J^{-K},\qquad K>30\nu/(\nu-1).
$$
因 $J_h\le C\log(1/h)$，有 $h<a$。仿照[白噪声稿 (5)–(6)][noise]，在 $f$ 的固定支撑区域用边长 $\ell$ 的方片 $B_i$ 铺设，片间留 $10d$ 宽缝。只保留 $h\le t\le a$，将 $U_t(y)$ 换成只给出半宽 $m/20$ 真面片的预测 $\widetilde U_t(y)$。置
$$
    H_i=\int_{B_i} f(y)\int_h^a t\widetilde U_t(y)\,dt\,d^2y,
      \qquad S=\sum_i H_i .
$$
预测替换对任意 $B$ 的积分最多花
$$
          C \|f\mathbf1_B\|_1\, a^{\nu-1} m^{-\nu}                 \tag{5}
$$
的上确界误差，由[远面估计 (3)][remote]积分即得。其余删层、删缝按[鞅差 (2)](slab.md)使用 $J_a\le C\log J$ 和缝面积 $O_f(d/\ell)$。因此 $L_h-S$ 有 $C_f\sqrt{\log(2+J)}$ 的次高斯参数，$H_i$ 有 $C_f\ell\sqrt J$ 的次高斯参数。此处仅对 (1) 的三种 $L_h$ 主张，(2) 中 $Q_h$ 用两端误差的二次上盖即可。由 (4) 对 $H_{h,a}$ 计算并把缝与预测误差用 Cauchy 扣除，得
$$
                       E S^2=J\|f\|_2^2+O_f(\log J).                \tag{6}
$$
确实缝本身的二次范数至多 $C_f\sqrt{Jd/\ell}=O_f(J^{-1/2})$，与总范数相乘只费常数。

令 $\mathcal E$ 为以各片中心为心、半宽 $\ell/2+2d$ 的三维立方并以外的全场资料。按真面及立方面分隔，给定 $\mathcal E$ 后各 $H_i$ 独立。声称有
$$
 \begin{aligned}
   \sum_i\|E[H_i\mid\mathcal E]\|_\infty&=o(1),\\
   \left\|\sum_i E[H_i^2\mid\mathcal E]-J\|f\|_2^2\right\|_\infty
                                         &\le C_f\log J .
 \end{aligned}                                                      \tag{7}
$$
将 $\widetilde U_t(y)$ 按面片半宽从 $C t$ 到 $m/20$ 的二幂投影差展开，末层取精确半宽。每层翻号偶、中心化，半宽 $R$ 层的上盖为 $C t^{-3}(t/R)^{1+\kappa}$，由[远面估计 (3)][remote]。给出距离至少 $d$ 的资料，每层投影再多 $(R/d)^{2\alpha}$，用[相对偶混合][mix]。求和后，首行的左边至多 $C_f\int_h^a t^{-2}(t/d)^\nu dt\le C_f a^{\nu-1}d^{-\nu}$。

对次行，每个 $B_i$ 按边长 $m$ 的小片分开，边界处可只取一部分。相距至多 $4m$ 的小片对，其读数乘积是半宽 $O(m)$ 中的翻号偶函数，一阶绝对矩由鞅差和 (5) 上盖于 $C_f Jm^2$。条件与无条件二次矩之差至多此上盖乘 $C(m/d)^{2\alpha}$。总数 $O_f(m^{-2})$，费用 $O_f(1)$。更远的小片对，可在两点各取半宽 $m/4$ 的立方，给出两立方共同外部。两点的被积读数条件独立。各自条件均值按首行的同一算法，改为距离 $m/4$ 的外部，积分后上盖 $C a^{\nu-1}m^{-\nu}$。这里所有支撑都在半宽 $m/20$ 内，末几个比例相近的投影层可直接用原上盖。故条件与无条件的远对总费用至多 $C_f a^{2\nu-2}m^{-2\nu}$。结合 (6)、条件独立及首行，得 (7)。

## 特征函数与实指数

由单片次高斯估计，$\sum_i E|H_i|^4/J^2\le C_f\ell^2$。于是给定 $\mathcal E$ 后该归一化四阶矩和趋零于一次范数。由 (7) 及 Cauchy，归一后的条件三阶绝对矩和也趋零于概率。将各条件特征函数展开到二阶，条件独立使乘积趋于 $\exp(-\|f\|_2^2/2)$，于概率及一次范数均成立。先取支撑离真面正距的有界全场读数 $G$，因它最终由 $\mathcal E$ 可读，得到 (2)。一般 $G$ 按[白噪声稿][noise]由此类读数一次逼近，体磁窗可切掉薄带。三种有指数矩上盖的情形，(1) 首行保证一致可积性，遂得实指数版。

对固定 $|\lambda|\le M_0$，各片在 $|H_i|\le J^{-1}$ 截断。由上述次高斯参数和片数 $O_f(J^8)$，
$$
      \sum_i E[(1+H_i^2)\mathbf1_{|H_i|>J^{-1}}]
                    \le C_f e^{-c_f J^5}.
$$
将指数常数略减，即便先取给定 $\mathcal E$ 的均值，除去概率 $O_f(e^{-c'_f J^5})$ 的事件仍有同样上盖。对其余外部资料，以截断指标乘 $e^{\lambda H_i}$ 作条件期望，再取对数求和。前两次幂恢复未截断值仅花指数小量。三阶余项合计至多 $C_{M_0}J^{-1}\sum_i E[H_i^2\mid\mathcal E]=O_{f,M_0}(1)$。各条件因子偏离一的平方和也有界，因为条件均值按 (7) 首行，截断二次矩至多 $J^{-2}$。故对数和等于
$$
               \tfrac12\lambda^2 J\|f\|_2^2+O_{f,M_0}(\log J).
$$
坏外部或坏片事件对原指数均值的贡献，由 $S$ 的 $C_f\sqrt J$ 次高斯参数及 Cauchy 至多 $O_{f,M_0}(e^{-c''_f J^5})$。因此 $\log Ee^{\lambda S}$ 也有该式。记 $R=L_h-S$，取 $\epsilon=\sqrt{\log J/J}$，对 $L_h=S+R$ 和 $S=L_h-R$ 分别用指数 $(1+\epsilon),(1+\epsilon)/\epsilon$ 的 Hölder。利用 $R$ 的上述次高斯参数，在第二次不等式中用 $\lambda/(1+\epsilon)$，使 $L_h$ 项正好在 $\lambda$，合计费用至多 $C_{f,M_0}(\epsilon J+\epsilon^{-1}\log J)$。证 (1)。

对有限个累计时间 $0=u_0<\cdots<u_k=1$，选 $J_{h_i}=u_i J_h$。各段 $[h_i,h_{i-1}]$ 允许各自使用不同的实面窗。对这些积分的和重复 (5)–(7)，每层只用其中一枚固定窗，(4) 后的交叉项为 $O(1)$，故极限方差为 $\sum_i (u_i-u_{i-1})\|f_i\|_2^2$。两端误差只有固定多项。由线性组合得上述有限维结论。此处没有对任意缓慢发散的 $J$ 主张整个连续插值过程紧。

**范围**　(1)–(2) 不用 $J_h$ 相对 $\log(2+|\log h|)$ 的增长假设。若有非定常不变概率支在 $b_X(1)>0$ 的地方，则几乎每条轨道向短距的 $J_0=\infty$，可直接用 (2)。确实对 $b_X(1)\ge1/n$ 的集合用整数伸缩回归，再由 $b_X$ 非增在每次访问前积分一固定短段。总质量无穷的游走情形不能照用。白噪声极限与真面强预测相容，本页没有排除任一分支。上游读取对象依次为远面稿 cac18f053207、面片稿 17f70c7cc26b、白噪声稿 fa01ecf9de83、压强稿 ef34d1a8727b、法向导数稿 1021d576b886。

[remote]: ../../20261211-conformal-locality/choice/comparison/remote.md
[patch]: ../../20261211-conformal-locality/choice/comparison/patch.md
[noise]: ../../20261211-conformal-locality/choice/comparison/noise.md
[pressure]: ../../20261211-conformal-locality/choice/comparison/pressure.md
[boundary]: ../../20261211-conformal-locality/shellflux/boundary.md
[mix]: ../../20261211-conformal-locality/field/base.md
