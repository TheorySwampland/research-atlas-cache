# 真空磁二点已为纯幂时，移动的磁化幅要支付多少尺度频率

## 1　保留非固定的高阶理论

采用[频率和式 (8)–(9)](gwsum.md)、[真空平方 (1)、(7)](gwhardy.md)及相应候选输入。以下为纸面候选。取一伸缩不变概率 $\lambda$，假定几乎每个状态的真空磁二点为同一 $G(t)=t^{-2d}$，$1/2<d<1$。这步不要求这些状态本身伸缩固定，特别磁化幅可以沿轨道变化。若指数随机但伸缩不变，可在给定指数后使用。记
$$
       C(d)=4\pi\Gamma(2-2d)\sin(\pi d),\qquad
       a_d(\zeta)=\frac{2}{\pi C(d)}
            \big|\Gamma(2-d+i\zeta)\sin(\pi(2-d+i\zeta)/2)\big|^2 .
$$
对状态的任意有界连续复读数 $u$，以 $d\nu_u$ 表其伸缩谱，含均值项，约定
$$
        E_\lambda[\overline{u(X)}u(X[e^T])]
                    =\int_{\mathbb R} e^{i\zeta T}\,d\nu_u(\zeta).
$$
这是平移正定性给出的有限正测度，质量为 $E_\lambda|u|^2$。置 $u_\omega(X)=\gamma_{X,\omega}(0)$，见[跨尺度稿 (8)](gwsum.md)。则
$$
       \boxed{\qquad
         \int a_d(\zeta+\omega)\,d\nu_{u_\omega}(\zeta)
                           \le\frac\pi2 E_\lambda K_X(1).
           \qquad}                                                 \tag{1}
$$
并且
$$
     a_d(\zeta)-a_d(0)\asymp_d
                       \min\{|\zeta|^2,|\zeta|^{3-2d}\}.            \tag{2}
$$
所以零波数 $u_0$ 的非静止部分有一份单独的严格正代价。$\zeta$ 为理论沿对数尺度运动的频率，$\omega$ 则是同一理论中对测点位置所作的 Mellin 变换，两者不混淆。

若再有[无实时间尾](gwchannel.md)条件，令 $a(X)=m_X(1)$ 为磁化幅。则
$$
       \boxed{\qquad
        \int a_d(\zeta+\omega)(d^2+\zeta^2)\,d\nu_a(\zeta)
                    \le\frac{\pi}{8}(4+\omega^2)\,E_\lambda C_D .
           \qquad}                                                 \tag{3}
$$
例如在对数周期 $P$ 的轨道上取均匀时间平均，若 $e^{dT}m_X(e^T)=\sum_n a_n e^{2\pi i nT/P}$，则 (3) 左侧是每个 $|a_n|^2$ 乘显式权后相加，$C_D$ 在该轨道上为常数。特别短周期扰动在零波数检验下的高次频率权为 $|\zeta|^{5-2d}$。

## 2　计算真空的精确符号

此时三维 Fourier 变换为 $\Phi(p)=C(d)p^{2d-3}$，由径向积分并加正阻尼送零。取任意光滑紧支于实轴的 $F$，令 $v(t)=t^{1-d}F(\log t)$。则[真空平方 (1)](gwhardy.md)的左边恰为
$$
     \int_\mathbb R a_d(\zeta)|\widehat F(\zeta)|^2\frac{d\zeta}{2\pi}.
$$
确实换 $p=e^P$，被测函数是
$C(d)^{-1/2}e^{(2-d)P}\mathcal S v(e^P)$。对 $P$ 取普通 Fourier 得
$$
   \sqrt{\frac2{\pi C(d)}}\Gamma(2-d-i\zeta)
            \sin(\pi(2-d-i\zeta)/2)\,\widehat F(-\zeta).
$$
可先在 $p$ 积分中乘 $e^{-\epsilon p}$。先算 $\int p^{1-d-i\zeta}e^{-\epsilon p}\sin(pt)\,dp$，在 $t$ 的正紧支上可一致撤阻尼，反序则由 $\mathcal S v$ 的快速下降及零端可积直接撤去。

真空权 $W_X$ 此时是常数 $W_d$，$\mathscr J_X(0,y)=j_d(y)$ 为偶函数。故 [真空平方 (7)](gwhardy.md) 左边按 Plancherel 的符号满足
$$
             a_d(\zeta)=W_d+\int j_d(y)(1-\cos(\zeta y))\,dy .
                                                                    \tag{4}
$$
这里对该 $v$ 用的是 (1) 的等式。由核估计，$j_d$ 在 $|y|\le1$ 时可比于 $|y|^{-1-(3-2d)}$，下盖取 $|t-u|^{-1}$ 倍率附近的中段 $\mu$；在无穷指数衰减，由 $\min(1,tu/|t-u|^2)$ 因子。故 (4) 两侧连续，(2) 由 $1-\cos$ 的二次小量和换尺度即得。

## 3　两个频率之和

按协变性
$\gamma_{X,\omega}(T)=e^{i\omega T}u_\omega(X[e^T])$。于是[跨尺度稿 (9)](gwsum.md)中
$$
 E_\lambda |\gamma_{X,\omega}(0)-\gamma_{X,\omega}(y)|^2
         =2\int[1-\cos((\zeta+\omega)y)]\,d\nu_{u_\omega}(\zeta).
$$
由 (4) 和 Tonelli 即得 (1)。

无尾时由[投影稿 (1)](gwchannel.md)作径向 Beta 积分，
$$
 u_\omega=
    2^{-i\omega}\frac{\Gamma(1-i\omega/2)}{\Gamma(2+i\omega/2)}u_0,
             \qquad u_0(X[e^T])=(d-\partial_T)\,a(X[e^T]).
$$
首系数的模平方为 $1/(1+\omega^2/4)$。第二式用 $g(t)=t^{-d}$、$M(t)=t^2 b(t)$ 直接微分。导数在均方中成立，由单壁磁点分离导数与共同上盖，亦可沿每条轨道先用有界 $u_0$ 的积分式。因此 $d\nu_{u_0}=(d^2+\zeta^2)d\nu_a$，代回即证 (3)。

(1) 和 (3) 限制了任意非固定运动的频率和幅度。右侧的位移幅尚有未估尽的余量。尤其当频率很低时，(2) 只给二次代价，未排除慢漂移。
