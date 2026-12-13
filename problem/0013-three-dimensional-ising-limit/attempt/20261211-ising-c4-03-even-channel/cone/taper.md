# 同一份额外剖面覆盖一段缩小的宏观环

ising-max-03，Lacia。用[退楔支撑 (1)](retreat.md)、[两代表 (1)–(2)](common.md)、[宏观空环](middle.md)、[近处读数](near.md)、[慢倍率 (2)–(4)](../remote/slow.md)、02 [整局域元窄带 (5)][thin]（Git blob `dd3ab979eb94`）和各自候选前件。固定 $0<\alpha<2$，两横中心 $0,D_i$，$D_i\asymp R_i$，$\mathcal T(\alpha)$ 是两侧退量 $R_i^\alpha$ 以内的共同有界支撑和三种谱紧性的交。写 $\ell_i=\log R_i$，忽略列首。

## 同一尺度选择

取 $\alpha/2<\lambda_0<\lambda_1<1$，$0<a_0<1$。可数表在[分腿稿](middle.md)的扩表以后，可选择 $S_i=R_i^{\lambda_i}$，$\lambda_0<\lambda_i<\lambda_1$，使下述各式同时成立。设
$$
           \delta_i=\ell_i^{-a_0},\qquad
    g_i(y)=S_i^2 g_{\delta_i}(y/S_i),
$$
其中 $g_\delta$ 光滑非负，$g_\delta(y')=|y'|$ 于 $2\delta\le |y'|\le 2$，在 $|y'|\le\delta$ 及 $|y'|\ge4$ 为零，导数一致有界；可取固定形状缩放。则对扩表中每个 $z$，
$$
                   \boxed{\quad H_{g_i}\to0
                       \quad\text{按 }z\text{ 上的谱概率}.\quad}    \tag{1}
$$
这里没有把宏观绝对值剖面在整个横轴都作同一识别。可在 (1) 分别加任意固定倍数，或给平台和外截断用任意固定可数套几何常数。

在宏观 $(u,v',y')=(u,v/S_i^2,y/S_i)$ 中写
$$
 \mathcal W_{d,i}(h)=
 \left\{u<h,\quad
     v'>-\inf_z\left(d g_{\delta_i}(z)+
                                \frac{(y'-z)^2}{2(h-u)}\right)\right\},
                \qquad d\ge0,\quad h\in\mathbb R .
$$
它是用 $-d g_{\delta_i}$ 展开的右楔。固定一枚宏观有界盒、$d_*>0$ 和 $c>0$。取其中任意开区 $O_i$，假设它在 $v'$ 方向向两侧再移动 $c\delta_i$ 仍含在某个 $\mathcal W_{d,i}(h)$，$0\le d\le d_*$，$h$ 在固定紧段，参数允许随指标变化。对任何单位波 $z$ 在扩表空间都有
$$
    \boxed{\qquad
          \lim_\omega\|(\omega_{z_i}-\omega_{\Omega_i})
                              |_{\mathcal M_i(O_i)}\|=0 .
                \qquad}                                             \tag{2}
$$
该式对所有此类单侧开区一致，允许整体反射。没有要求 $u$ 和 $h$ 的间隔有固定正下界。应用中若 $|y'|\asymp\rho,\ \delta_i\ll\rho\le1$，取 $h$ 为固定小倍 $\rho$，$|u|,|v'|$ 均为充分小倍 $\rho$ 的绕行段就可放到上述楔内。因为在 $|z-y'|\le c_0\rho$ 上第一项有正的 $\rho$ 阶下盖，外段由第二项取得同阶下盖。右半环中 $v'\ge c\delta_i$ 的部分也可同时加入，保留 $u<h$ 即可。

## 按对数半径计数

对暂时变化的 $\lambda\in[\lambda_0,\lambda_1]$ 写 $S=R_i^\lambda$。因相应横支撑远离另一中心，逐点有
$$
  \int_{\lambda_0}^{\lambda_1}
           S^2 g_{\delta_i}(y/S)\,d\lambda
             \le \frac{C |y|^2}{\ell_i\delta_i}
                       \mathbf1_{|y|\le4R_i^{\lambda_1}} .
$$
确实被积函数至多 $C S|y|$，且 $S\le |y|/\delta_i$。在 $V_i\le L$ 上对任意单位波，故相应真荷期望的积分至多 $C L\ell_i^{a_0-1}$。先对可数表、整数 $L$ 和固定截断轮廓对角选择，最后撤有限 $V_i$ 窗得 (1)。

可同时要求把每个预先给定的有界列 $\zeta_i$ 投到
$$
     \ell_i^{-m}\le S_i^2 b_i\le\ell_i^m                             \tag{3}
$$
的范数趋零，对所有固定整数 $m>0$。每个原纵频只被长度至多 $m\log\ell_i/\ell_i$ 的参数集选中，按谱积分即可。允许预给可数表，按同样的平均与有限项对角法。包括原空环证明所有固定区域、固定精度的制备。选出这条 $S_i$ 后，固定区域空环的论证不改。若在[近处稿](near.md)要求同一扩表对该移动倍率的近二次荷约化，还可先选一枚 $\lambda_*\in(\lambda_0,\lambda_1)$，使可数强表上所有固定 $K$ 的预解在 $\lambda_*$ 左右极限相同。因它们按指数及 $K$ 有序，只排可数多个跳点。按 $\lambda$ 的选取在 $\lambda_*$ 的一列趋零固定邻域内依次做，对角使 $\lambda_i\to_\omega\lambda_*$。夹于固定邻近指数的预解间，取两边期望再用正收缩差的平方控制，移动预解仍在预扩表内。

## 统一单侧比较

固定一枚 $z$ 及精度。对每个有理 $h_0$ 在稍宽段，先用相对 $u=h_0$ 的未弯左退楔选右侧对易的制备 $A_i$，真空腿逼近 $z_i$；可保 $A_i$ 与 $A_i^*$ 的 $u$ 算子导数有界。用的是退楔稿对 $a$ 的约化及精确代表稿的左向磨光，退量至多 $R_i^\alpha$。将所有
$\zeta_i=A_i^* A_i\Omega_i$
预放入 (3)。实际 $h$ 可从有限有理网格取近点，制备再作相应 $u$ 平移，任意精度误差由 $z_i$ 的 $a$ 谱紧控制，平移不改变 (3)。现在在 $u=h$ 的棱上共轭 $e^{-idH_{g_i}}$ 得曲面左代表 $A'_i$。在相对棱坐标中目标波要先反移 $h$，故在选择 (1) 的可数表中加入了这些固定有理反移；对紧参数仍可借普通连续模逼近，酉的范数为一。从而 $A_i'\Omega_i$ 仍近似 $z_i$。左楔退量的宏观值为 $O(R_i^\alpha/S_i^2)=o(\delta_i)$。$(A_i')^*A_i'\Omega_i$ 在 (3) 上的范数与弯曲前完全相同，因为共轭及前后位移与 $b_i$ 对易。

令 $X_i$ 为 $O_i$ 中任意自伴收缩减去真空均值，$w_i=X_i\Omega_i$。慢倍率稿 (4) 的解析反射原样给出
$$
 \left|
     \langle (A_i')^*A_i'\Omega_i,w_i\rangle-
     \langle (A_i')^*A_i'\Omega_i,
                      m(S_i^2 b_i/\ell_i^{2})w_i\rangle
                      \right|\le C_A \ell_i^{-2}/\delta_i ,
$$
$m$ 是实光滑紧支概率核的 Fourier 变换。这里用实轴上宽 $c\delta_i/2$ 的对易段，故常数只读精度和固定几何。平滑项中高于 $\ell_i^3$ 的宏观纵动量由快降去掉，中间带按 (3)。在 $S_i^2 b_i\le\ell_i^{-1}$ 上，第一槽有共同 $\sqrt a$ 图上盖。确实弯曲前有 $a$ 图，弯曲对 $\sqrt a$ 的增量由 $C S_i\sqrt{b_i}$ 控制，这是曲率剖面的实梯度上盖，第一导数只付 $C S_i$。所以可先去 $a>H$，仅付 $C_A/\sqrt H$。余带 $|k'|\le\sqrt{2H/\ell_i}$、宏观能量有界，用 02 窄带稿 (5) 在真空槽给 $w_i$ 投影趋零。先送列极限，再撤 $H$ 和制备误差，由单侧态的单位球检验得 (2)。可数稠密表按普通范数补全。此处未从 (2) 推出两个相反侧的联合单位球已同样收敛。

[thin]: ../../20261211-ising-c4-02-entropy/vertex/concentration.md
