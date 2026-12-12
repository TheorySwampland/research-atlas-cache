# 两份标量的混合检验

Lacia，ising-11。以下是**抽象正能表示的反测**，用于判断哪一部分实际输入仍须利用。题定模型与目标见 [ATTEMPT.md](ATTEMPT.md)。本页没有构造三维 Ising 切线。模型有精确纯幂单磁二点、全部方向的二次荷、质量余弦真长度速一、长度与质量的精确二重交换子、低质量秩一项、有限时间轴带宽及质量奇次项。它不允许真实横坐标与静止自旋的另一份二重交换子，见末节。

## 参考直和与混合

取 $1/2<d<3/4$，$0<c<1$，$s=\sqrt{1-c^2}$。在正质量 $m>0$ 取
$$
   d\rho_a(m)=C m^{2a-2}\,dm,\qquad C=(2\pi\Gamma(2d-1))^{-1},
        \qquad a=d,\ d+1 .
$$
两侧使用同一常数。写 $\mathcal L_a=L^2(d\rho_a)$，
$\mathcal K^0=\mathcal L_d\oplus\mathcal L_{d+1}$，
$\mathcal K=\mathcal L_d\oplus\mathcal L_d$。质量 $M$ 均为乘 $m$。取
$$
       T(f,g)=(f+c\,m g,\ s\,m g),\qquad Jf=(f,0).
$$
$T$ 为有界可逆同构，因 $g\mapsto m g$ 是两种质量权间的等距满射，两个平方范数之比介于 $1-c,1+c$。$J$ 为内部单磁等距嵌入。两行全部静止自旋为零，张上外空间 $L^2(db\,dk/b)$ 后，$T$ 仍交织正能 Poincaré 表示。取 $u=t-x,\ v=t+x$，$E=b+(k^2+M^2)/(4b)$。单磁向量是 $J1$ 乘点波相位，虚时二点为 $(2\pi/r)\int e^{-rm}d\rho_d(m)=r^{-2d}$。

用 [02 标量 (2)–(4)][ref] 的参考长度。具体在每一份先乘 $\sqrt C m^{a-1}$ 转为普通 $L^2(dm)$，再用酉变换
$$
    m^{a-1}e^{-zm^2}\ \longmapsto\
        (2z)^{1/2-a} x^{a-1}e^{-x^2/(4z)},\qquad z>0 .
$$
两个 Gaussian 族的 Gram 表相同，且各自稠密。$X$ 表参考直和的长度，变换后乘 $x$。定义混合后的真长度 $\Lambda$ 为如下谱族的自伴算子，
$$
             \boxed{\quad
       E_R\mathcal K=T\mathbf1_{\{X\le R\}}\mathcal K^0,\qquad
       E_R=\mathbf1_{\{\Lambda\le R\}} .
               \quad}                                               \tag{1}
$$
每个 $E_R$ 都是到所给子空间的**正交投影**。嵌套、右连续、无原子、零端和无穷端由 $T$ 的双向连续性得到。没有以 $T X T^{-1}$ 定义自伴算子。按 $D_h^a f(m)=h^{a-1/2}f(hm)$，$h>0$ 作酉伸缩，两侧各取对应直和，$T$ 交织两份伸缩。长度表中的作用为 $w(x)\mapsto h^{-1/2}w(x/h)$。由 (1)，在混合侧有
$$
                   D_h M D_h^{-1}=hM,\qquad
               D_h\Lambda D_h^{-1}=h^{-1}\Lambda .                 \tag{2}
$$

## 真长度短带

在单份的 $x$ 表示中，$M^2$ 作用的微分表达式为
$$
               -\partial_x^2+(a-1)(a-2)x^{-2}.
$$
所选边界由上面的酉变换决定。为说明余弦速度，写 $w(x)=x^{a-1}p(x)$，型在 Gaussian 张成上为 $\int |p'|^2 x^{2a-2}dx$。这是按 Gaussian 公式微分并分部积分，零端边项因 $a>1/2$ 消失。该张成在算子图中稠密，由质量侧的 Laplace 唯一性加 $1+m^4$ 权即得。$x>0$ 内部的光滑紧支属于算子域，微分式可按与这份核配对后取伴随得到。

取实光滑 $U(x)$，在零附近和无穷附近各为常数，$|U'|\le1$。它保持型域。事实上作用于核时，可在零端减去常数倍的原波，余下者由内紧支函数截尾逼近，型连续性再由乘积求导得到。半个二重交换子为 $|U'|^2$。由 [07 余弦速度 (3)][wave] 的抽象论证，令这样的 $U$ 逐点趋 $x$ 即得 $\cos(tM)$ 将 $X\le R$ 送入 $X\le R+|t|$。$T$ 交织 $\cos(tM)$，由 (1) 对 $\Lambda$ 有同一结论。本文后面证明精确的型恒等式
$$
              \boxed{\quad
           \tfrac12[f(\Lambda),[M^2,f(\Lambda)]]
                              = f'(\Lambda)^2
             \qquad (f\in C_c^\infty(0,\infty;\mathbb R)).
                       \quad}                                       \tag{3}
$$

另有 [06 低质量首项 (1)][short] 的对应结论，余幂可取一。记 $\delta=d-1/2$。对任意 $w\in E_R\mathcal K$，存在一个不依赖 $L$ 的复数 $c(w)$，使 $RL\le1$ 时
$$
     |c(w)|\le C_c R^\delta\|w\|,\qquad
       \|\mathbf1_{M\le L}(w-c(w)J1)\|
                     \le C_c (RL)^{\delta+1}\|w\| .                 \tag{4}
$$
常数允许依赖 $d$。确实单份逆变换从 $L^2(dx)$ 到 $L^2(d\rho_a)$ 的核为
$c_a x^{a-1}{}_0F_1(a-1/2;-x^2m^2/4)$，常数由 Gaussian 公式确定。直接将这个级数对 $x^{a-1}e^{-z x^2}$ 积分即可验证，对内紧支输入也可用质量 Gaussian 配对及 Laplace 唯一性。$x\le R,\ m\le L$ 时超几何因子为 $1+O((RL)^2)$。故第一份的常数项由 Cauchy 控制到 $C R^\delta$，去掉后质量段误差至多 $C(RL)^{\delta+2}$，第二份整段误差至多 $C(RL)^{\delta+1}$，均以对应输入范数为单位。用 $T,T^{-1}$ 得 (4)。

## 全光轴带宽和奇次项

每根方向 $n$ 上用相应光轴标架，$b=(E-\mathbf p\cdot n)/2$，$Y=i\partial_k$。定义
$$
    Q_n^0=b(Y^2+X^2),\qquad Q_n=b(Y^2+\Lambda^2),\qquad
    \mathcal B_\lambda=\bigcap_n\operatorname{ran}\mathbf1_{Q_n\le\lambda} .
$$
全部标架间的换元由标量正质量表示给出。$T$ 是同一质量上的矩阵，因而在每个标架都只作用于内部。对 $b,Y$ 的公共直积分用 (1)，再取各方向的交，得到
$$
      \boxed{\qquad
          \operatorname{ran}\mathbf1_{Q_n\le\lambda}
                =T\operatorname{ran}\mathbf1_{Q_n^0\le\lambda},
          \qquad
                \mathcal B_\lambda=T\mathcal B_\lambda^0 .
                    \qquad}                                         \tag{5}
$$

单份参考表示内，用 [t16y 反演 (3) 后的点波计算][kelvin] 和 [02 标量 (4)][ref]。若 $\mathsf I_a$ 表维数 $a$ 的 Kelvin 酉，则 $Q_n^0=\mathsf I_a b_n\mathsf I_a$。两个公式对同一管内点波都给 $u\mapsto u/(1-cu)$ 的分式作用及相应乘子，因此在点波张成上识别酉群。此处只用参考表示，$a=d+1$ 时除常数外同式，$a>1/2$ 已足够。故共同参考谱带包含 $\mathsf I_a\{E\le\lambda\}$，且包含于 $\mathsf I_a\{E\le2\lambda\}$。前者因 $0<b_n<E$，后者用两根相反方向求和。

令 $\Pi_t$ 为单磁时间轴，即把第一坐标取固定 $E$ 的条件角平均。则
$$
        \boxed{\quad
             \mathbf1_{E>2\lambda}\mathsf I_d\Pi_t
                                    \mathcal B_\lambda=0 .
                   \quad}                                           \tag{6}
$$
证明在 $T(f,g)$ 上计算。$\Pi_t f$ 只用第一份的时间轴。第二份的贡献为
$$
        c E \int \mu\,g(E,\omega)\,d\nu_d(\omega),\qquad
             \omega=\mathbf p/E,\quad
             \mu=\sqrt{1-|\omega|^2},
$$
其中 $d\nu_a$ 是角概率，正比于 $\mu^{2a-3}d^2\omega$。因 $\mu^2d\nu_d$ 正比于 $d\nu_{d+1}$，积分是第二份角空间中的有界线性泛函。对两份分别用 [t16y 角矩 (5)–(6)][turn]，任一角阶 $l$ 的反演 $I_l$ 由时间轴 $I_0$ 经 $V_{l-1}\cdots V_0$ 左乘而得。$V_j^*$ 保持 $E\le2\lambda$ 支撑，故第二份的每个角读数 $G(E)$ 满足 $I_0^{d+1}G$ 支在 $E\le2\lambda$，任意有界角泛函由二次范数逼近。再用
$$
        I_1^d(E G)=E I_0^{d+1}G,\qquad I_0^d=V_0^* I_1^d ,
$$
首式在指数波上直接由该稿 (5) 得到，再由稠密性成立。于是 $I_0^d(E G)$ 也在同一带中，得 (6)。同一论证下所有换元共用常数二。

取一枚非零实光滑 $g_0(E)$，支在 $(0,\lambda)$ 内，$G=I_0^{d+1}g_0$。则
$$
            T(0,G)\in\mathcal B_\lambda,\qquad
                  \Pi_\sigma T(0,G)=c\,m G(E).
                                                                    \tag{7}
$$
$G$ 的整代表由时间轴 Bessel 级数给出。因而有[奇次项 (1)][odd]的非零奇次项。首阶就可非零，例如取 $g_0\ge0$ 使 $G(0)>0$。这也给出[可达性 (1)](reach.md)的直接实例。若某一枚 $h$ 在单磁质量空间内消去 $J^* E_R\mathcal K$，它消去所有偶的带限窗及 $m$ 乘这些窗，故正能唯一性给 $h=0$。这里可只取 $H,\ mH$ 及其短时余弦波，$H(m)$ 为参考长度小于 $R/2$ 的正则偶窗，同时适配两个参考权。

## 为什么速度二次项不损失

以下核验 (3)。这一步不把有界可逆当作酉。由 $\cos(tM)$ 的有限传播及 [02 速度稿 (2)–(4)][velocity] 的型论证，存在与 $\Lambda$ 强对易的 $0\le\Gamma\le1$，使
$$
 \begin{aligned}
       \|M e^{iz\Lambda} w\|^2
          &=\|Mw\|^2+z\,T_1[w]+z^2\langle w,\Gamma w\rangle,
                              \quad w\in\operatorname{Dom}M,\ z\in\mathbb R,\\
       e^{-iN f(\Lambda)}(1+M^2/N^2)^{-1} e^{iN f(\Lambda)}
          &\ \longrightarrow\ (1+f'(\Lambda)^2\Gamma)^{-1}
                         \qquad\text{强}.                            \tag{8}
 \end{aligned}
$$
$f$ 取 (3) 中的测试。这里半个二重交换子先等于 $f'(\Lambda)^2\Gamma$。简述抽象输入的用法。$\cos(tM)$ 在 $\Lambda$ 上的传播宽度至多 $|t|$，所以对 $e^{-iz\Lambda}\cos(tM)e^{iz\Lambda}$ 的二阶、三阶导数可分别用 $t^2, |t|^3$ 作算子范数上盖。将 $2(1-\cos(tM))/t^2$ 共轭，其非负二次型的平方根关于 $z$ 是 $\|w\|$-Lipschitz。送 $t\to0$ 保型域且三阶导数消失，故为所写二次型，二次项由相位加法与 $\Lambda$ 对易。混合双对易子再按 Fourier 积分给光滑 $f$ 的链式。第二行按该稿的预解论证，受测波和测试均用原质量型域，预解输出在普通范数有界，除以 $N$ 后在型域中弱趋零。极限式中的一次型因而消失，先得弱预解收敛，再由邻近预解的差商得到强收敛。$T_1$ 是一次型，与映射 $T$ 无关。

由 (2) 共轭首式再比较 $z^2$，$\Gamma$ 与全部伸缩对易。假定 $\Gamma\ne1$。取 $\gamma<1$ 使 $\mathbf1_{\Gamma\le\gamma}$ 非零。可取一枚伸缩群的光滑单位向量 $g$，满足
$$
       \Gamma\le\gamma,\qquad 0<a\le\Lambda\le R,\qquad
                     \gamma/a^2<1/R^2
$$
的谱限制。确实先取乘法宽度足够窄的长度段，再用小伸缩窗磨光，保留两端严格余量。允许再将 $\Gamma$ 和长度切得任意窄，以在同一小矩形上用常数 $q$ 逼近 $(1+\Gamma/\Lambda^2)^{-1}$。可在最初选定的长度段内使
$$
         q-\frac{R^2}{1+R^2}\ge c_0>0,\qquad
            \|((1+\Gamma/\Lambda^2)^{-1}-q)g\|\le\epsilon ,
$$
其中 $c_0$ 固定，$\epsilon$ 可任意小。先在一个略小的段选择有质量的小矩形，再作更窄的伸缩卷积。

置 $z_N=\Lambda^{iN}g$，$G_N=(1+M^2/N^2)^{-1}$。在 $[a,R]$ 取 $f(x)=\log x$，带外光滑截断。由 (8)，
$$
                  \limsup_N\|(G_N-q)z_N\|\le\epsilon .              \tag{9}
$$
而 $w_N=T^{-1}z_N$ 在参考长度中支在 $x\le R$。写 $y=\log x$，长度表由 $L^2(dx)$ 酉转到 $L^2(dy)$，即多乘 $e^{y/2}$。两边伸缩由 $T$ 交织，且 $D_h\Lambda^{iN}D_h^{-1}=h^{-iN}\Lambda^{iN}$，故在此参考表上
$$
                \|(\partial_y-iN)^j w_N\|\le C_g,\qquad j=0,1,2 .
$$
常数可依赖最后的 $g$，对 $N$ 一致。参考 $M^2$ 在参数 $a'=d,d+1$ 两份上的表达式是
$$
   e^{-2y}\big(-\partial_y^2+2\partial_y
                             +(a'-1)(a'-2)-3/4\big).
$$
令 $\rho(x)=x^2/(1+x^2)$。$\rho w_N$ 属于参考算子域，因为 $e^{-2y}\partial_y^j\rho(e^y)$ 在 $j\le2$ 时有界。先在 $y\to-\infty$ 作光滑截断，从上面三个二次范数的尾项得到图收敛，再作内紧支平滑，用参考算子的闭性。把 $(1+M^2/N^2)$ 作用到 $\rho w_N$，主项为 $(1+e^{-2y})\rho w_N=w_N$，其余为 $O_g(N^{-1})$。所以
$$
                 \|G_N^0 w_N-\rho(X)w_N\|=O_g(N^{-1}) ,
$$
其中 $G_N^0$ 是参考预解。因 $G_N^0 T^{-1}=T^{-1}G_N$，(9) 给出
$$
             c_0/\|T\|\le \limsup_N\|(\rho(X)-q)w_N\|
                                         \le\epsilon\|T^{-1}\| .
$$
矛盾，故 $\Gamma=1$，得到 (3)。证明仅用两份参考的内部微分式、同一伸缩和双向有界的真长度带对应。没有对混合后的算子预设任何微分域。

## 反测的物理边界

模型不能满足真实横向概率 $\mu$ 的 [07 内部转动二重交换子 (1)][spin]，奇扇区版本见 [t16w 转动支撑一节][direction]。因为 $\mathcal J=MS=0$，若 $A(f)=\int f(z)\mu(dz)$、$C(f,g)=A(fg)-A(f)A(g)$，该式会给
$$
                  0=A(z(f')^2)-2C(f',f)
                                   \qquad(f\in C_c^\infty(\mathbb R;\mathbb R)).
$$
取 $f(z)=\chi(z)\cos(Nz)/N$、$\chi(z)\sin(Nz)/N$，两式相加后右端趋 $A(z\chi^2)$，因为协方差项为 $O_\chi(1/N)$。遂 $\mu$ 集中在零，$\Lambda^2=A(z^2)=0$，与 (1) 矛盾。此检验还说明单独在静止零行压缩该式时，不能先把乘子中间的非零自旋行删掉。

因此 (3)、(4)、(5)、(6) 的合取本身不区分 (7) 的奇项与零。须利用额外条件，例如横向乘子和自旋的作用、实际真面概率的反射结构，或足以排除单磁投影稠密的输入。本页只验证列出的模型性质，不主张模型有实际磁场的真盘代数、应力构造或 Ising 可实现性。

[ref]: ../20261211-ising-c4-02-entropy/scalar.md
[wave]: ../20261211-ising-c4-07-radial-comparison/wave/propagation.md
[short]: ../20261211-c4-06-exterior-response/disk/short.md
[kelvin]: ../20261211-scale-rigidity/traceprobe/inversion.md
[turn]: ../20261211-scale-rigidity/traceprobe/turn.md
[odd]: ../20261211-scale-rigidity/traceprobe/odd.md
[velocity]: ../20261211-ising-c4-02-entropy/front/velocity.md
[spin]: ../20261211-ising-c4-07-radial-comparison/commutator/internal.md
[direction]: ../20261211-conformal-locality/midpoint/direction.md
