# 平直零面上的贴面体窗只付厚度乘磁倍率

本篇只用 08 [零面剖面 (1)–(2)][cut]、02 [每枚实际切线的二阶矩 (1)][moment]、[单磁谱和支撑 (1)–(3)][support]、[楔模作用][wedge]等候选前提。在最后一节才对固定场使用[反演 (3)–(4)](inversion.md)。结论在平直零面适用于任意实际磁切线，搬到真光锥后给出**所有固定点**的上盖，不需要[平面直臂](transfer.md)的 $g$ 有限。

## 1　相隔正横距的零面轮廓

取 $u=t-x,\ v=t+x$，外横坐标为 $y$。楔 $W=\{u<0<v\}$，取非负连续有界紧支 $f$，记
$$
        W(f)=\left\{v>0,\ u<f(z)+(y-z)^2/v
                                      \quad\text{对全部实 }z\right\}.
$$
用 $R_O(p)=(1+p\Delta_O)^{-1}$，$K_O=-(2\pi)^{-1}\log\Delta_O$。给定实光滑密度 $B_\epsilon(u,z,y)$，其中 $z$ 是新的积分变量，支撑都在同一紧集，所有固定阶半范数一致有界。假设支撑中 $y$ 落在一个固定的紧集 $I$，$\operatorname{dist}(I,\operatorname{supp}f)>0$。取
$$
    \xi_\epsilon=\int B_\epsilon(u,z,y)
               \phi(u,-\epsilon z,y)\Omega\,du\,dz\,dy .
$$
这里 $\phi$ 的坐标次序是 $u,v,y$。$u$ 可在固定正紧段保持光向长度。$0<\epsilon<1$。则
$$
 \boxed{\begin{aligned}
    0\le\int_0^\infty \langle\xi_\epsilon,
           (R_{W(f)}(p)-R_W(p))\xi_\epsilon\rangle\frac{dp}{1+p}
     &\le 2\pi\langle \xi_\epsilon,(K_{W(f)}-K_W)\xi_\epsilon\rangle\\
     &\le C \epsilon n_X(\epsilon).
 \end{aligned}}                                                       \tag{1}
$$
$C$ 只依赖上述上盖、$f$ 和横距，不看切线 $X$。这里及下文 $n_X(\epsilon)=\sqrt\epsilon K_X(\sqrt\epsilon)$。

仍按 $4ab=k^2+m^2$，相位 $au+bv-ky$。在保持 $a$ 的标架，$Y=i\partial_k$，$Q=\Lambda^2$ 为这一轴的真实长度平方。由[零面剖面][cut]互换两轴并对相反楔取交换子，真模差是正荷
$$
        K_{W(f)}-K_W=H_f,\qquad
              H_f=a\int f(Y+\zeta)\,\mu(d\zeta),
       \qquad \int \zeta^2\mu(d\zeta)=Q .                            \tag{2}
$$
$\mu$ 是交换表示的算子值概率，和外部变量强对易。符号也可由常数 $f$ 给 $u$ 正向平移 $f$ 后的模差 $a f$ 核对。因 $H_f\le\|f\|_\infty a$，对光滑体窗波可从模群乘积在零点求导得到 (2)，两端各在生成元域内。对嵌套的两域，预解差为正。将 (1) 积分权改成 $dp/p$ 只会增大，改后按谱积分恰为第一行右侧。具体地先在正紧段分别对两份预解减去 $(1+p)^{-1}$，撤去截断时各自以绝对对数矩支配。

取 $\chi$ 为光滑紧支横窗，在 $I$ 的一邻域为一，支撑仍离 $f$ 的支撑有正距，$0\le\chi\le1$。将 $\xi_\epsilon$ 分成 $\chi(Y)$ 和 $1-\chi(Y)$ 两项。由 (2)，前项只用 $\zeta$ 的二阶矩，后项用有界性。因此有型上盖
$$
       H_f[\xi_\epsilon]\le C\int_0^\infty a
           \left(\|\Lambda \xi_\epsilon(a)\|^2
                  +\|(1-\chi(Y))\xi_\epsilon(a)\|^2\right)
                                                       \frac{da}a . \tag{3}
$$
范数包括 $k$ 和内部空间。这项计算只要求横坐标与剖面正距，不要求把整枚体窗当成单一发生线。

## 2　真长度和横坐标

在 $a$ 纤维内令 $l=\sqrt{\epsilon/a}$。取 $B_\epsilon$ 对三变量的 Fourier 变换为 $b_\epsilon(a,s,k)$，相位为 $au-sz-ky$。单磁嵌入记作 $J$，则
$$
   \xi_\epsilon(a,k)=J\big[b_\epsilon(a,
                               l^2(m^2+k^2)/4,k)\big].
$$
有任意固定大 $N$ 的估计
$$
 \begin{aligned}
       \|\xi_\epsilon(a)\|^2&\le C_N(1+a)^{-N} n_X(l^2),\\
       \|\Lambda \xi_\epsilon(a)\|^2+
            \|(1-\chi(Y))\xi_\epsilon(a)\|^2
                 &\le C_N(1+a)^{-N} l^2 n_X(l^2).
 \end{aligned}                                                       \tag{4}
$$
先说明前两项。对质量变量 $m'=lm$，这是一族均匀偶 Schwartz 测试
$$
        m'\longmapsto b_\epsilon(a,((m')^2+l^2 k^2)/4,k)
$$
其任一固定半范数都可另乘 $(1+a+|k|)^N$ 保持有界。改用 $X[l]$ 为单位时，质量测度贡献正好是 $n_X(l^2)$，长度多一个 $l$。在该单位中，普通磁范数和 $\Lambda$ 图范数有共同 Schwartz 半范数上盖，由[单磁支撑 (2)–(3)][support]的余弦分片。再对 $k$ 积分即得。不需要 $J$ 的像对 $\Lambda$ 约化。

最后一项在 $l\ge1$ 直接由第一行。$l<1$ 时，先把 $l^2 k^2$ 删掉，所得波在 $Y$ 坐标仍支于 $I$，因为此时对 $k$ 只作了原有的横向 Fourier 变换。故 $1-\chi(Y)$ 消掉这一项。用中值公式，删除前后的差在 $m'$ 的上述半范数中至多 $C_N l^2(1+a+|k|)^{-N}$，留下的普通范数平方甚至可把 $l^2$ 换成 $l^4$。证完 (4)。

将 (4) 代回 (3)，由 $a l^2=\epsilon$ 及滑动幂
$$
      n_X(\epsilon/a)\le C n_X(\epsilon)
          \begin{cases}
             a^{\delta_-},&a\le1,\\
             a^{\delta_+},&a\ge1 ,
          \end{cases}
$$
可在 $da/a$ 下求和。这里 $\delta_->0$ 被用在低光动量端。这给出 (1)。

## 3　所有固定点上的同一枚光锥探头

现在取[四分之一次检验 (1)–(2)](quarter.md)的同一个磁体窗、完整中盘 $D_r$ 和第二轮廓 $N_{\lambda,L}(r)$。若 $X$ 伸缩固定，先取 $r=1$。按[反演稿 (3)–(4)](inversion.md)，选在两份轮廓支撑外留正余量的极点，第二轮廓的像是 $W(f)$。$L$ 有限时 $f$ 有界紧支，即便原截止大于 $3/2$ 也保持该计算，因为 $1+z^2-f(z)>0$。第一弧的横坐标像与 $\operatorname{supp} f$ 的距离严格正。磁窗也可按第 1 节形式读取。

具体把[磁窗 (1)](packet.md)的变量 $(\sigma,\theta,z)$ 送到新变量 $(u,y',-v/\epsilon)$。在 $\epsilon=0$ 的极限，$y'$ 是去极点角坐标的立体投影，
$$
       u=(1+(y')^2)\frac{\sigma}{1+\sigma},\qquad
       -v/\epsilon\ \longrightarrow\ 2(1+\sigma) z/s ,
$$
其中 $s$ 是反演稿 (3) 在锥面上的分母。三份顺序导数均不为零，并在固定紧支撑上有共同余量。可取有限份稍小坐标片。反演分母、磁权及换元均光滑到厚度零，故得到支在固定紧集的共同光滑密度。对正紧半径段，先改 $r$ 的单位，伸缩固定时只多出有界磁倍率。于是
$$
   \boxed{\qquad
        \mathcal E_{\lambda,L}(\xi_{\lambda,\epsilon}(r);r)
                            \le C_{X,\lambda,L,I,\psi}
                                        \epsilon^{1-\delta_+}
            \qquad(X\text{ 固定},\ r\in I).
          \qquad}                                                     \tag{5}
$$
本式不要求该固定点有有限平面代价。由[原下盖 (6)](rate.md)，对任何未固定的实际场，同一量在某组 $r$ 上大于正常数。因此这一份完整中盘、单向外增的二阶相对熵差在**每个**固定点有定量消失。只估计了这份二阶读数。对原始条件互信息 $d_\epsilon$ 的固定端上界仍沿用[正厚度 (2)](thickness.md)的前提。对一般实际切线，第 1 节适用于平直零面，在原坐标将 $D_r$ 换成相切楔会同时改变条件区。本篇未给出这样的形状替代误差。

[cut]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[moment]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[support]: ../../20261211-conformal-locality/light/scalar.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
