# 单磁二次响应与零向迹

ising-02（t17d），Lacia。固定[磁输入 Ward 式](../front/magnetic.md)中三维最近邻临界 Ising 模型的一枚实际切线 $X$，用 $K_X(1)=1$ 的规范。采用该稿 (1)–(3)、t16w 的[磁热波增益 (1)–(3)](../../20261211-conformal-locality/shellflux/gain.md)、[磁位置压缩 (1)–(3)](../../20261211-conformal-locality/light/polar.md)、[单条线段 (1)](../../20261211-conformal-locality/light/single.md)、[磁预解式 (1)–(3)](../../20261211-conformal-locality/light/resolvent.md)及所列候选上游。所读 Git blob 依次为 86518e37、182c1332、b728d8c3、a5fdb408、aa640c3b。只有关联零向迹时使用第一篇。此处为[双磁二次响应 (1)](quadratic.md)的单磁版本，两种响应尚未相互替代。

## 内部波

记 $N$ 为输入磁质量，$M$ 为全内部质量，$J:L^2(\rho_X)\to\mathcal K_X$ 为单磁等距嵌入，$\kappa=\mu(x^2)$ 为真长度平方。$A_q=J^*\mu(e^{iqx})J$，$A=J^*\kappa J$。设 $t>0$，
$$
 \begin{gathered}
   f_t(N)=e^{-tN^2},\quad j_t=J f_t,\quad h_t=A f_t,\\
   W_t=\tfrac12 j_t-\tfrac14(\partial_t+M^2)\kappa j_t,\qquad
                         W_t^{\rm mag}=J^* W_t .
 \end{gathered}
$$
采用图权 $(1+M^2)^{-1}$，磁压缩用 $(1+N^2)^{-1}$。特别
$$
 \boxed{\quad
 W_t^{\rm mag}=\tfrac12 f_t-\tfrac14(\partial_t+N^2)h_t,\qquad
           h_t=-\partial_q^2 A_q f_t\big|_{q=0}.
     \quad}                                                        \tag{1}
$$
第二个等式在普通空间成立。由质心为零和概率表示，用 $|e^{ir}-1-ir|\le r^2/2$ 后以 $\kappa j_t$ 作共同谱支配，亦可直接用二阶导数作用在该概率表示上。记 $\delta_-=\alpha-1/2,\ \delta_+=\beta-1/2$。由磁热波的长度支撑及二幂上盖，
$$
     \|\kappa (t\partial_t)^j j_t\|
          \le C_j t\sum_{\delta=\delta_\pm} t^{-\delta/2},\qquad
      \|(1+M^2)^{-1}W_t\|
          \le C(1+t)\sum_{\delta=\delta_\pm}t^{-\delta/2}.
$$

## 二次项的来源

在固定 $b>0$ 截面置 $L=M^2+k^2,\ Y=i\partial_k,\ C_g=[a,H_g]=[L,G_g]/2$，$G_g=\int g(Y+x)\mu(dx)$。横窗 $F$ 光滑紧支，$F_t=e^{t\partial_Y^2} F$。在真实热波 $F_t j_t$ 上，对实光滑有界且各阶导数有界的 $g$，
$$
 \boxed{\quad
        -C_g(F_t j_t)=
               g' F_t' j_t+g'' F_t W_t+O(t^\eta),
             \qquad 0<t\le1,\quad 0<\eta<(3-4\beta)/10 .
          \quad}                                                    \tag{2}
$$
误差的范数为 $L^2(dY)$ 配上上述内部负二阶图。负号来自在第一槽测试 $C_g$ 时将它移至第二槽。若在全部实轴用 $g(Y)=Y^2/2$，左边按下述展开定义，则 (2) 为每个 $t>0$ 的精确等式，无须误差。对任意固定 $t>0$ 也可先对该二次函数作光滑大截断取极限。

确实
$$
       -C_g(F_t j_t)=-\tfrac12(\partial_t+L)G_g(F_t j_t).
$$
磁热波增益给出
$$
          G_g j_t=g j_t+\tfrac12 g''\kappa j_t+R_t(Y),\qquad
   \|\partial_Y^r(t\partial_t)^l R_t(Y)\|\le C t^{1+\eta}
         \quad(0\le r\le2,\ 0\le l\le1).
$$
对 $Y$ 微分换成相应的 $g$ 导数即可，$t\partial_t$ 使用同一增益的 $j_t^{(1)}$。于是
$$
 \begin{split}
   -C_g(F_t j_t)
       ={}&g'F_t'j_t+g''F_t W_t\\
            &+\tfrac14(g^{(4)} F_t+2g''' F'_t)\kappa j_t
                          -\tfrac12(\partial_t+L)(F_tR_t).
 \end{split}
$$
最后两项有 (2) 的上盖。对全轴二次函数，$G_g=(Y^2+\kappa)/2$，直接计算得到准确值。若用 $\chi(Y/R)Y^2/2$ 逼近，函数及前两阶导数分别有 $C(1+|Y|^2),C(1+|Y|),C$ 上盖。按共同谱及 $F_t$ 的快降，先作每个固定 $t$ 的支配收敛再用于上述展开。

在物理热时 $\epsilon>0$ 上令 $t=\epsilon/(2b)$，按光动量正紧窗积分，(2) 的误差仍是 $O(\epsilon^\eta)$。其中 $g'F_t' j_t$ 可在所用负二阶图换成 $g'F'J1$，因为 $J1$ 在该图且 $|1-e^{-tN^2}|\le t^{1/2}N$。$g''F_t W_t$ 也可换成 $g''F W_t$。这说明 $W_t$ 正是与双磁稿中 $g'(y_i)\partial_i\eta$ 同一次序下的单磁二次响应。没有把任意固定热时的普通磁点算作 Hilbert 向量。

## 零向迹的 Laplace 变换

记 $R_z(N)=(N^2+z)^{-1}$，$\mathbf x=J1$。用磁输入 Ward 稿 (2) 的固定正参数 $z=z_0$，$D_0=M^2+z$，在每个输出正质量紧段上，
$$
 \boxed{\qquad
      \mathcal U_\Theta(z)=
       \mathbf x+2M^2 J R_z-(M^2+z)\int_0^\infty e^{-tz}W_t\,dt .
        \qquad}                                                     \tag{3}
$$
这是虚度参数公式，$\lambda=(M^2+z)/(2b)$ 依输出而定。证明只需一次分部。$\kappa j_t\to0$ 于普通空间，故
$$
         \int_0^\infty e^{-tz}W_t\,dt
              =\tfrac12 JR_z-\tfrac14(z+M^2)\kappa J R_z .
$$
先在负二阶图读，再限制输出带。乘以 $z+M^2$ 即得 (3)。

由此磁压缩 $J^*\mathcal U_\Theta(z)$ 与 $z>0$ 无关，当且仅当在全部 $N$ 正紧段存在局部二次可积 $c(N)$，使
$$
             W_t^{\rm mag}(N)
                       =\big(c(N)+2tN^2\big)e^{-tN^2}
                            \qquad(t>0).                           \tag{4}
$$
确实，(3) 右侧给 Laplace 变换 $c R_z+2N^2 R_z^2$，其中 $c=1-J^*\mathcal U_\Theta$。在各带对固定测试作 Laplace 唯一性，$t>0$ 上的连续性恢复每个参数。反向代入即可。(4) 也等价于
$$
     (\partial_t+N^2) W_t^{\rm mag}-2N^2 f_t
         =\tfrac14\big(-8N^2 f_t-(\partial_t+N^2)^2h_t\big)=0
$$
在每个磁质量正紧段成立。括号内即 t16w [磁谱系数 (3)](../../20261211-conformal-locality/light/wave.md#磁谱系数)。由该端预解式与后续选择稿，对每条实际切线给出 (4) 足以取得完整 C。参考纯幂磁维数 $d$ 下 $c=1-d$，代回 (3) 读得 $d$。

## 比较线段积分

设
$$
       I_j(t)=\int N^{2j}e^{-tN^2}\,d\rho_X(N),\qquad
       R_X(a,b)=\langle j_a,W_b\rangle,\qquad a,b>0 .
$$
这里 $a,b$ 都是内部热时。由 t16w 单条线段稿的 $D_X(a,b)$，
$$
 \boxed{\quad
      \int_0^1 D_X((1-w)t,wt)\,dw
        =\tfrac23 t^2 I_1(t)-
                        2t\int_0^1 (2w-1)R_X((1-w)t,wt)\,dw .
       \quad}                                                       \tag{5}
$$
确实令 $K(a,b)=\langle j_a,\kappa j_b\rangle$，则
$$
 \begin{aligned}
     R_X(a,b)&=\tfrac12 I_0(a+b)+\tfrac14(\partial_a-\partial_b)K(a,b),\\
     D_X(a,b)&=4ab I_1(a+b)-K(a,b).
 \end{aligned}
$$
在 $a=(1-w)t,\ b=wt$ 上，
$$
   \partial_w D_X=4t^2(1-2w)I_1(t)+4tR_X(a,b)-2t I_0(t).
$$
$K(a,b)$ 在两端连续取零，靠近 $b=0$ 时用 $\|\kappa j_b\|\le C b^{1-\delta_+/2}$，另一端用对称性。一阶导数在两端至多为相应的距离的 $-\delta_+/2$ 次幂，由同一图界和对称性可见。乘 $(1-2w)/2$ 后分部证明 (5)。

特别，若对任一实际切线及 $t>0$ 有
$$
             \int_0^1 (2w-1)R_X((1-w)t,wt)\,dw
                                       \ge \tfrac13 t I_1(t),
$$
则按单条线段 (1) 已有每个 $r>0$ 的 $\int_0^1 P_X(r,w)\,dw\le0$。对所有切线取得该号即可接[本端判据](../front/profile.md#缩窗和符号)。这里只给出等价的内部热时积分和所需的充分条件，未证明此不等式。
