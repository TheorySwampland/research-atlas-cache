# 薄频集内的加噪后验均值看不见固定大小的局部读数

ising-04，Lacia。使用 [行积稿](gram.md) 的模型和记号，另用 [有界区报告 (3)–(4)](../../20261211-c4-06-exterior-response/information/input.md) 及 [偶混合 (4)](../../20261211-tangent-uniqueness/fk/even.md)。所有输入仍指同题候选。$t>0$ 为真报告精度，$\Lambda=2+t+t^{-1}$。下文 $C\Lambda^K$ 的指数可逐式增大，均为固定常数。

## 第二份报告

用 $Y_t=W+\sqrt t X$ 读全空间，令 $M_t(z)=E[X(z)\mid Y_t]$。取 [紧频环](gram.md) 内对称可测集 $E$，$v=m(E)\in(0,1)$。取新的独立白噪声 $W'$，再读给定频带上的
$$
         Z=\mathbf1_E\left(\widehat M_t
                 +\sqrt{\widehat B_t/2}\,\widehat W'\right).         \tag{1}
$$
这是频率窗上的柱报告，实读数取共轭对称频率窗。整份报告所生成的资料由其中任一完备正交系给出。$\widehat B_t$ 是真后验协方差的平均谱，在频环上
$$
            c(1+t)^{-1}\le\widehat B_t\le C(1+t)^{-1}
$$
由 [弱精度 (2)](row.md) 与 [严格正性和换单位](../fisher/precision.md#每个有限动量的严格方差)。本页不要求频集径向。

令 $F$ 是 $Y_t$ 的居中翻号偶读数。假设 $\|F\|_4\le A\Lambda^K$，并且在每个半宽 $R\ge1$ 的中心立方中的报告上有局部翻号偶近似 $F_R$，满足
$$
        \|F-F_R\|_2\le C_j A\Lambda^{K_j} R^{-j}
                                      \qquad(j=1,2,\ldots).
$$
可将 $F_R$ 居中。则
$$
    \boxed{\qquad
       \|E[F\mid Z]\|_2\le C A\Lambda^{K'} v^{1/48}.
              \qquad}                                              \tag{2}
$$
对同一读数的平移，界不变。若不采用偶混合，仅用一般混合的正幂，则以另一个严格正的指数代替 $1/48$ 即可。

## 消去近处报告的影响

对 $R\ge1$ 记 $\mathcal G$ 为 $Q_R$ 外的第一次报告，构造
$$
        M_t^{\rm out}(z)=\mathbf1_{Q_{2R}^c}(z)
                                   E[M_t(z)\mid\mathcal G] .
$$
则
$$
          \int \|M_t(z)-M_t^{\rm out}(z)\|_2\,dz
                                 \le C\Lambda^K R^3 .               \tag{3}
$$
内立方直接用 [点均值矩 (3)](../intertwine/row.md)。在外面，任意一点可用以它为心、半宽为其到原点距离的小固定比例的盒中报告逼近。根据 [完整观测壳](../../20261211-c4-06-exterior-response/information/input.md#完整观测壳)，二次误差上盖为任意负幂，条件期望只会减小该误差。按单位精度换算，局部化长度为 $r_t$，磁单位因子为 $\mu_{r_t}^{1/2}r_t^{-3/2}$，两者及其倒数都至多按 $\Lambda$ 的固定幂增长。故可在原坐标用 $C_j\Lambda^{K_j}(1+|z|)^{-j}$。选 $j>3$ 后求积即可。为避免改变报告盒时的零测例外，球心可取距目标点足够近的有理点，半宽取二幂。

将 (1) 的 $M_t$ 换为 $M_t^{\rm out}$ 得 $Z^{\rm out}$。因 (3)，差场的 Fourier 变换有普通有界连续版本，$Z^{\rm out}$ 可先按此差定义。对频率测试逼近，(3) 及 $M_t$ 原有的等距上盖保证其信号部分只读 $\mathcal G$。给定第一次报告后，$Z,Z^{\rm out}$ 的条件律为同协方差的高斯平移。将差除以噪声标准差后的 Hilbert 范数满足
$$
     \left\|\left(\int_E
         \frac{2|\widehat M_t-\widehat M_t^{\rm out}|^2}
              {\widehat B_t}\,dp_*\right)^{1/2}\right\|_2
                    \le C\Lambda^K v^{1/2}R^3.                     \tag{4}
$$
两条件律之间的总变差由上式左侧的内层范数的固定倍上盖。只需在任意有限正交投影中沿位移方向化为一维，再取资料穷尽。

任意 $|H|\le1$，由 (4) 和 Cauchy 有
$$
      |E[F H(Z)]-E[F H(Z^{\rm out})]|
                          \le C A\Lambda^K v^{1/2}R^3.
$$
改用 $F_{\sqrt R}$ 只付 $C A\Lambda^K R^{-1}$。它与 $H(Z^{\rm out})$ 分别只用 $Q_{\sqrt R}$ 内和 $Q_R$ 外的报告，以及独立的新噪声。先分别对仪器取平均，再用 [偶图样相对混合 (4)](../../20261211-tangent-uniqueness/fk/even.md) 及 [单臂与滑动幂](loss.md)，另付 $C A\Lambda^K (g(R)/g(\sqrt R))^2\le C A\Lambda^K R^{-a}$。该步对 $R$ 在有界段直接用常数。传递到连续开集上的可积局部偶读数，方法与 [行积偶混合](../intertwine/mix.md#单行偶读数) 相同，外侧可先穷尽。

取 $R=v^{-1/8}$，得 $\|E[F\mid Z]\|_1\le C A\Lambda^K v^{1/16}$，用了 $a>1/2$。与四次范数上盖插值得 (2)。这一步必须给第二次观测留一份高斯噪声，直接给无噪声的全部频带磁读数时没有以上证明。

## 用于行积的 Fourier 系数

记 $H_t$ 为 [行积稿](gram.md) 的归一化随机行，$h_t=A_t/\sqrt k=a_tH_t$，其中 $a_t=b_t/\sqrt k$。记
$$
  G_z(p,q)=\overline{h_t(z,p)}h_t(z,q)
                        -E[\overline{h_t(z,p)}h_t(z,q)] .
$$
对 $p,q$ 乘光滑截断，支在略大的紧频环内，在 $\Omega$ 上为一。放到一个固定大立方，在这两个变量作 Fourier 级数
$$
       G_z(p,q)=\sum_{\lambda=(l,n)\in\mathbb Z^6}
          e^{ic_0(l\cdot p+n\cdot q)}\xi_\lambda(z).
$$
对任意固定 $b>6$，可使下列各上盖共用相同的 $K$，
$$
 \begin{aligned}
    \|\xi_\lambda(z)\|_4
         &\le C\Lambda^K\langle\lambda\rangle^{-b},\\
    \|E[\xi_\lambda(z)\mid Z]\|_2
         &\le C\Lambda^K\langle\lambda\rangle^{-b}v^{1/48},\\
    |E[\xi_\lambda(z)\overline{\xi_\lambda(z+u)}]|
         &\le C\Lambda^K\langle\lambda\rangle^{-2b}
                                   (1+|u|)^{-4a}.
 \end{aligned}                                                       \tag{5}
$$
这里 $\langle\lambda\rangle=(1+|\lambda|^2)^{1/2}$。确实，任意固定次数的动量导数只在行中增加相同次数的位移矩，换单位后至多花 $C\Lambda^K$。据 [局部化 (3)](../intertwine/mix.md) 的证明，带这些权的近似也有任意幂误差。对 Fourier 系数作固定高阶分部积分，得 (2) 前的范数与近似假设，$A=\langle\lambda\rangle^{-b}$。把局部近似按二幂展开，直接用 [偶读数协方差](../intertwine/mix.md#单行偶读数) 的论证给出最后一行。这里固定阶 $b$ 与磁上指数无关。对 $H_t$ 代替 $h_t$ 的行积也成立，分母的各阶导数由行矩和 [正下盖 (1)](gram.md) 控制。
