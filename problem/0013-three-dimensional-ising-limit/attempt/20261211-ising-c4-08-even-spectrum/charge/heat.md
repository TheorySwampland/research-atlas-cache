# 共同纵向单点的真实热波与两单磁压力

Lacia，ising-c2-08。采用[共用纵坐标 (1)–(9)](pair.md)、[压力加法的幂率 (1)](rate.md)、[模群四分之一次幂 (3)–(4)](../pencil/midpoint.md)、t16w [单磁质量 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、[两横窗 (1)–(3)](../../20261211-conformal-locality/shellflux/pair.md)、06 [两点长度 (1)](../../20261211-c4-06-exterior-response/recovery/position.md)及 07 [位置传播 (1)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)的候选输入。只在指定的单条切线上工作。奇单簇按真实抛物线长度读，不用奇部分的位置剖面二阶矩。本文 $2du\,dv-dy^2$，$2ab=H+k^2$，$H=\mathsf M^2$，$G=bY$，$\mathcal J=8b\,\mathcal P$。实际两磁波与单磁波各按其物理谱分解的酉规范，下文单磁外部为 $db\,dk/b$，磁质量谱为 $K_X(r)=(2\pi/r)\int e^{-rM}d\rho_X(M)$ 的规范。

## 结论

设 $\eta$ 是非零实 $L^2$ 横窗，支于固定有界矩形，$\eta_R(y,z)=\eta(y,z-R)$。取 $\tau,\nu>0$，记
$$
      v_R=b e^{-\tau a-\nu b}\zeta_{\eta_R},\qquad
      S_{1,R}=b-G/R,\qquad S_{2,R}=G/R .
$$
$\zeta$ 按[纵波 (1)](pair.md)规定，使 $v_R$ 真正是两磁点**同一纵位置**上的热波乘 $b$。这是一枚偶波，去掉真空。取单磁等距 $J_X$，定义
$$
    u_t=J_X[e^{-t M^2}],\qquad n(t)=\|u_t\|^2,\qquad
                          j(t)=\mathcal J_X(u_t,u_t).
$$
横窗 Fourier 变换取 $\widehat\eta(k_1,k_2)=\int e^{-i(k_1y+k_2z)}\eta(y,z)dy\,dz$。对 $s_1,s_2>0$，置 $s=s_1+s_2,\ t_i=\tau/(2s_i)$，
$$
 \begin{aligned}
     F_\eta(s_1,s_2)
         &=\int_{\mathbb R^2}|\widehat\eta(k_1,k_2)|^2
                   e^{-\tau(k_1^2/s_1+k_2^2/s_2)}\,dk_1dk_2,\\
     D_{\tau,\nu}(s_1,s_2)
         &=\frac{s^3 e^{-2\nu s}F_\eta(s_1,s_2)}{s_1s_2}
               \left(\frac{j(t_1)n(t_2)}{s_1}
                         +\frac{n(t_1)j(t_2)}{s_2}\right),\\
     L(r_1,r_2)&=\int_{(0,\infty)^2} e^{-r_1s_1-r_2s_2}
                                    D_{\tau,\nu}(s_1,s_2)\,ds_1ds_2 .
 \end{aligned}                                                       \tag{1}
$$
$D_{\tau,\nu}$ 连续且可积。则
$$
    \boxed{\quad \mathcal J(v_R,v_R)=L(0,0)+O(R^{-c})\quad}            \tag{2}
$$
对某个 $c>0$。更精确地，对任意固定 $D_*>0$ 及任意固定所需的 $P>0$，可取实际紧纵窗的模中点波 $v_R^0$，在内部图
$$
             \|w\|_{\mathscr G}^2
                   =\sum_{j=0}^2(\|H^j w\|^2+\|\Lambda H^j w\|^2)
$$
中满足
$$
 \boxed{\begin{aligned}
     &\|v_R-v_R^0\|_{\mathscr G}\le C_P R^{-P},\\
     &\mathcal J(v_R^0,e^{-r_1 S_{1,R}-r_2 S_{2,R}}v_R^0)
                   =L(r_1,r_2)+O(R^{-c})
                       &&(0\le r_i\le D_*\log R),\\
     &\|e^{-r_1 S_{1,R}-r_2 S_{2,R}}v_R^0\|_{\mathscr G}
                         \le C_P R^{C_0}
                       &&(0\le r_i\le D_*\log R).
 \end{aligned}}                                                     \tag{3}
$$
$c,C_0$ 可与 $P$ 无关。此处对可能无界的实指数使用 $v_R^0$。在[同峰窗](peak.md)中先给出正紧盒比较，随后撤去纵窗取得**原波** $v_R$ 的结果。

## 模中点

先取支在右楔的实光滑纵窗 $f(u,v)$，$\tau'=-u,\nu'=v$ 限于固定正紧段。记 $x_R=x_R(f)$ 如[纵波 (1)](pair.md)，$w_R=-i b x_R$。这枚向量属于右楔实空间，因 $-ib$ 是带符号的实平移导数。对 $r_i$ 在 (3) 所列范围，
$$
               U_R(r)=e^{i(r_1 S_{1,R}+r_2 S_{2,R})}
$$
也使 $U_R(r) w_R$ 属于该实空间。由[幂率稿的几何](rate.md#零旋转后的几何)，每枚紧磁窗在实际对应的平移与小零旋转下仍在同一楔。共同纵向乘积用[纵波稿 (8)](pair.md#与真面两磁点波的识别)的紧近似传递实空间归属，平移微分同理。

写 $\Delta=e^{-2\pi B}$，$J$ 为右楔模共轭。$w_R$ 在 $\mathscr G$ 内。具体地，$\|H^j b x_R\|$ 的一致上盖按[纵波稿 (7)](pair.md#相反传递频率)并作有限阶导数。对 $\Lambda H^j b x_R$ 用
$$
     \|\Lambda H^j b x_R\|^2
          \le \langle b H^j x_R,Q H^j x_R\rangle .
$$
$H^j x_R$ 在楔实空间中且有推进导数，它和导数的普通范数由 $C\|f\|_{C^m}\|\eta\|_2$ 上盖，因共同推进只作用于纵窗，横移与推进对易。其支撑位于抛物线楔 $W_{\alpha y^2}$，可取 $\alpha=c/(1+R)^2$。故[抛物线域 (3)](../ward/domain.md#紧局域向量的-q-域)给
$$
             \|w_R\|_{\mathscr G}\le C(1+R)\|f\|_{C^m}\|\eta\|_2 .   \tag{4}
$$
闭图中可先对光滑实磁窗及分离乘积使用该上盖，再按共同纵向的图收敛传递。$U_R(r)$ 与 $H,\Lambda$ 强对易，故 (4) 对移后波也成立。

在 $\mathscr G$ 上，$B$ 的酉群与 $J$ 均保持图范数，且 $\mathcal J$ 交织推进。若 $w$ 是本节的楔实向量，则 $\Delta^{1/2}w=Jw$ 在图中也成立，先取紧推进谱带再去带即可。因此
$$
 \begin{aligned}
        \|\Delta^{1/4}w\|_{\mathscr G}&\le\|w\|_{\mathscr G},\\
        \mathcal J(\Delta^{1/4}w_R,\Delta^{1/4}U_R(r)w_R)
                    &=\mathcal J(Jw_R,U_R(r)w_R)
                       =8\mathcal P(Jw_R,b U_R(r)w_R).
 \end{aligned}                                                       \tag{5}
$$
末式由[图分解稿 (7) 的同一外变量计算](../cluster/graph.md#回到光面迹)，可先截取正紧 $b$ 带，在 $k$ 方向计算两阶对易，最后用 $w_R$ 的 $b$ 因子去带。所需平移图和 $Q$ 域仍由 (4) 所用的估计给出。

有
$$
 \begin{aligned}
    v_R(f):=\Delta^{1/4} w_R
       &=\int f(u,v)\,b e^{au-bv}\zeta_{\eta_R}\,du\,dv,\\
    \Delta^{1/4} U_R(r) w_R
       &=e^{-r_1 S_{1,R}-r_2 S_{2,R}}v_R(f).
 \end{aligned}                                                       \tag{6}
$$
第一式在 $b$ 及 $k^2+H$ 正紧谱带上，将 $b$ 换为 $e^{iz}b$、$a$ 换为 $e^{-iz}a$，$0\le z\le\pi/2$，由纵窗谱式的虚推进延拓取 $z=\pi/2$。具体紧带上的标量配对由带内纵窗公式有整延拓，在实推进轴与真实酉群配对一致，带内的值按边值唯一性相同。已由 Tomita 取得图中的存在性，故穷尽即得。第二式不可直接假设 $T=r_1 S_{1,R}+r_2 S_{2,R}$ 非负。其符号投影约化 $B$，由 $e^{isB}Te^{-isB}=e^s T$。在 $T\ge0$ 应用[中点稿 (4)](../pencil/midpoint.md#内部图和模群)中 $e^{i e^z T}$ 的收缩条带证明。在 $T<0$ 对 $U_R(r)w_R$ 及 $-T$ 反向使用同一证明，得 $e^T\Delta^{1/4}U_R(r)w_R=\Delta^{1/4}w_R$ 于该部分，由谱演算即为所需等式。两份输入均在中点图域，因而这也验证了无界指数的定义域。

## 张量配对的计算

$Jw_R$ 来自反射到对楔的同纵向磁窗，楔反射将 $(u,v,y)$ 换为 $(-u,-v,y)$ 并复共轭。可直接按 $B_\eta$ 的实共轭及波包公式核对，见[两横窗稿末段](../../20261211-conformal-locality/shellflux/pair.md#推进不变)。所以 (5) 最后一项由[幂率 (1)](rate.md)等于
$$
      8\mathcal P_\oplus(J_\oplus w_\oplus,
                               b_{\rm tot} U_\oplus(r)w_\oplus)
                      +O(R^{-c_1}\|f\|_{C^{m_1}}^2\|\eta\|_2^2),
                \qquad
      w_\oplus=-i b_{\rm tot}\Xi(f,\eta),\quad b_{\rm tot}=b_1+b_2 .
                                                                    \tag{7}
$$
$J_\oplus$ 是两份反射的张量反酉。共同位移微分在这里恰是 $b_{\rm tot}$，不能换成某一枚单簇的 $b_i$。在张量中使用总内部压力
$$
       \mathcal J_\oplus
         = \frac{b_{\rm tot}}{b_1}\mathcal J_1\otimes I
                   +\frac{b_{\rm tot}}{b_2} I\otimes\mathcal J_2 ,
$$
其中 $b_{\rm tot}/b_i$ 按外部联合谱。先在 $b_i\ge\delta b_{\rm tot}$，$i=1,2$ 截断。这个截断与共同推进、反射、各单簇的 $Q_i,a_i$ 都对易。$w_\oplus$ 在这段的两个内部图都有限，因 $b_{\rm tot}/\sqrt{b_i}\le\delta^{-1/2}\sqrt{b_{\rm tot}}$，用[两磁波稿 (8)](pair.md#相反传递频率)的张量图估计即可。具体对两腿分别插入任意固定阶平移多项式，离锥的那一腿仍给任意次迅降，再用 $b_i\Lambda_i^2\le Q_i$ 即得。实的共同纵窗使两份同时推进的 Tomita 关系成立，可先用实分离张量和及两枚平移卷积逼近。故对 (7) 的主项可用 (5)–(6) 的同一计算，此时指数为正动量的收缩，得到
$$
           \mathcal J_\oplus(v_\oplus(f),
                                e^{-r_1 b_1-r_2 b_2}v_\oplus(f)).
                                                                    \tag{8}
$$
这里 $v_\oplus(f)$ 是下面的波按 $f(-\tau',\nu')d\tau'd\nu'$ 积分，
$$
   v_\oplus(\tau',\nu')=
       s e^{-\nu' s}\widehat\eta(k_1,k_2)
         e^{-\tau'(k_1^2/(2s_1)+k_2^2/(2s_2))}
           u_{\tau'/(2s_1)}\otimes u_{\tau'/(2s_2)},\qquad s_i=b_i .
                                                                    \tag{9}
$$
由 (7) 原配对的图收敛可去掉上述截断。热波端亦可直接积分。具体由[单磁热图 (3)](../../20261211-conformal-locality/light/scalar.md#gaussian-的图上盖)和 Cauchy 求导，在 $\tau',\nu'$ 正紧段上有
$$
    \|H_i^a u_{\tau'/(2s_i)}\|
       +\sqrt{s_i}\|\Lambda_i H_i^a u_{\tau'/(2s_i)}\|
            \le c_a s_i^a(s_i^{\delta_-/2}+s_i^{\delta_+/2})
                   \qquad (a=0,1,2,\ldots).
$$
故 $\mathcal J_i$ 三份长度项的绝对上盖各有 $s_i^2 s_i^{-1}=s_i$，末项也有 $s_i$。这恰好消去 $b_i$ 分母。横向 Gaussian 积分另给 $\sqrt{s_i}$，小端可积，大端有 $e^{-c s}$。对两端 $\tau',\nu'$ 作任意固定阶导数上盖仍成立，因 $a_i=(k_i^2+H_i)/(2s_i)$ 的分母可由相应热幂支付。故 (8) 对两个纵位置的核在固定正紧段有各阶统一导数界，且对全部 $r_j\ge0$ 一致。两端同取单点 $(\tau,\nu)$ 时，按 $ds_i\,dk_i/s_i$ 展开 (8) 即得 (1)。这也证明 (1) 的可积性与连续性。

## 真实热波的图控制

对真实 $\zeta_{\eta_R}$，固定 $2\beta-1<\sigma<1/2$，记 $K_*=\sqrt{H+k^2}$。有
$$
      \|(1+K_*^2)^{-\sigma/2}\zeta_{\eta_R}\|\le c\|\eta\|_2
                       \qquad(R\gg1).                              \tag{10}
$$
[两横窗稿 (3)](../../20261211-conformal-locality/shellflux/pair.md#正时间)的证明中，两个固定大小横窗相互远离使同侧配对有共同上盖，跨侧的奇异配对分别只在原来每枚横窗内。故其热范数、二幂谱带及负图界都可独立于 $R$。另由[位置传播 (1)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)中 $n=0$ 的支撑部分，偶 Schwartz 乘子 $\chi(K_*)$ 若 Fourier 支在 $[-l,l]$，则 $\chi(K_*)\zeta_{\eta_R}$ 支在 $\Lambda\le R+c+l$。这里只有支撑用到横距，范数用 (10)。也可用[两点长度 (1)](../../20261211-c4-06-exterior-response/recovery/position.md)和 $K_*$ 的有限传播得到相同上盖。$H^j$ 不扩大有限长度支撑，由质量余弦的传播在零时取导数。

将 $e^{-\tau' K_*^2/(2b)}$ 在变量 $K_*/\sqrt b$ 的 Fourier 侧分为光滑单位长度带，正负带对称合并。第 $n$ 带对应偶 Schwartz 函数 $\chi_n$ 的任意固定半范数受 $c_N(1+n)^{-N}$ 上盖，支撑半径为 $(n+2)/\sqrt b$。这是 Gaussian 的直接 Fourier 变换。于是
$$
 \begin{aligned}
   &\|H^j e^{-\tau' K_*^2/(2b)}\zeta_{\eta_R}\|
          \le C b^j(1+b)^{\sigma/2}\|\eta\|_2,\\
   &\|\Lambda H^j e^{-\tau' K_*^2/(2b)}\zeta_{\eta_R}\|
          \le C(R+1+b^{-1/2}) b^j(1+b)^{\sigma/2}\|\eta\|_2 .
 \end{aligned}                                                      \tag{11}
$$
每一带的普通范数只用 (10) 乘符号上盖，带长度权时在该带再付支撑半径和 $R+c$。和可用闭图取极限。对 $\tau'$ 作固定阶导数时，所用 Gaussian 只乘固定次数的 $K_*^2/b$，结论不变。乘 $b e^{-\nu' b}$ 后按 $db/b$ 积分，小端最坏为 $b^2 b^{-1}db/b$，大端由指数支付。因此 $v_R(\tau',\nu')$ 在 $\mathscr G$ 局部光滑，任意固定阶图导数不超过 $C(1+R)\|\eta\|_2$。至此 (6) 的普通积分也在该图内合法。

## 高阶消矩和极限

选实光滑纵窗 $f_R$，围绕 $(-\tau,\nu)$ 以宽度 $R^{-\alpha}$ 缩放，积分一，至 $l$ 阶的正阶矩全零。可由若干不同倍率的同一光滑窗用 Vandermonde 方程取得，$l$ 任意固定。先取 $\alpha>0$ 足够小使 $2\alpha(2+m_1)<c_1/2$，再取 $l$ 足够大。由 Taylor 余项及 (11)，
$$
             \|v_R(f_R)-v_R\|_{\mathscr G}
                     \le C_l(1+R)R^{-(l+1)\alpha}.
$$
令 $v_R^0=v_R(f_R)$，即给 (3) 第一行。对 (8) 的光滑核同样缩窗，误差至多 $C_l R^{-(l+1)\alpha}$，指数项为收缩。结合 (5)–(7)，其余误差为 $O_l(R^{-c_1/2})$。再用 (4)–(6) 得 (3) 最后一项，可取 $C_0=1+\alpha(2+m)$ 并略增以兼容固定阶图。$m,m_1,c_1$ 均在选择 $l$ 前固定，故所列指数独立于 $P$。取 $r_1=r_2=0$ 并使 $P$ 充分大，用 (11) 和图连续即得 (2)。整个过程未对两枚真实点波的初始负阶乘积直接施加未涂抹压力。
