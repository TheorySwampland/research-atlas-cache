# 每个典型自旋和符号分区的窄能窗计数

采用[零转角完整主项 (1)](no-log.md)、[初级态局部极限 (1)–(2)](local-spin.md)、[复时间抵消 (1)](cancellation.md)的全部候选前提。特别**另有同一条磁切线满足 E**，以及 t16v 周期膜质量隙及 t16w 分离应力等候选链。$A=4\pi f_X>0$，$C_X$ 为[普通热迹](no-log.md)的有限常数。对球面能量上限 $E$ 置
$$
             t=(2A/E)^{1/3},\qquad x_j=(j+1/2)t^2,\qquad
     \mathcal D_j(E)=\frac{(2j+1)t^{11}}{64\sqrt3\,\pi A^2}
                  \exp\!\left(\frac{3A}{t^2}+C_X
                                      -\frac{x_j^2}{4A}\right).
$$
$N_{j,\chi,\varepsilon}(I)$ 计维数在 $I$ 的非真空初级多重态，自旋 $j$、空间中心反演号 $\chi$ 和磁自旋翻号 $\varepsilon$。每份旋转不可约表示只算一份。对任何固定 $C<\infty$，在 $j\le C E^{2/3}$ 及四种符号上一致有
$$
 \boxed{\begin{aligned}
   N_{j,\chi,\varepsilon}((-\infty,E])&\sim t^{-1}\mathcal D_j(E),\\
   N_{j,\chi,\varepsilon}([E+aW,E+bW])
                &\sim (b-a) W\mathcal D_j(E),
                     \qquad W=E^\gamma,\quad 0<\gamma<1/3 .
       \end{aligned}}
 \tag{1}
$$
$a<b$ 固定，$\gamma$ 任意固定。端点开闭不影响等价式。若改为包含后裔的全部多重态，同样两式把 $t^{11}$ 换成 $t^8$。这些是**相对误差趋零**的计数。没有把窗口宽度固定为一，也不排除单级的精细算术效应。

## 先取得逐扇区的复迹上盖

记 $H(z)=H^{\rm pr}_{j,\chi,\varepsilon}(z)$，为该扇区正能量计数测度的 Laplace 变换。对任意 $0<\delta<1$、$N<\infty$，在 $|\tau|\le t^\delta$ 上，
$$
        \boxed{\quad
               |H(t+i\tau)|/H(t)
                          \le C_{N,\delta,C}(1+|\tau|/t^2)^{-N}.
                         \quad}
 \tag{2}
$$
由[特征标公式 (1)](character.md)在 $\operatorname{Re}z>0$ 绝对收敛，故可作同一 Haar 投影。真空及一级关系的改正均至多 $\exp(O_C(1+t^{-4/3}))$，远小于 $H(t)$，见[逐自旋局部极限](local-spin.md)。字符的模至多 $2j+1$。令 $r=(\tau^2+\theta^2)^{1/2}$。反向空间变换以及正向但 $r>t$ 的部分，按[复时间 (1)](cancellation.md)用任意高幂及 $|\det(1-e^{-t-i\tau}g)|\le8$。正向且 $r\le t$ 时行列式至多 $C t^3$，角度 Haar 密度至多 $C\theta^2$。于是剩余角积分除以 $(2j+1)t^3 Z(t)$ 后至多
$$
          C_M\int_0^t \theta^2
                      (1+(|\tau|+\theta)/t^2)^{-M}\,d\theta
                 \le C'_M t^6 (1+|\tau|/t^2)^{-M+3}.
$$
$H(t)\asymp_C (2j+1)t^9 Z(t)$，调高 $M$ 即得 (2)。对全部多重态直接去掉行列式，分母也少 $t^3$。使用磁反号时此步不要求其复迹比普通迹更小。

另由[逐扇区中心极限 (2)](local-spin.md)及[真实能量中心](no-log.md#积分及计数的改进)，有
$$
       e^{iu t^2 E}\frac{H(t+i u t^2)}{H(t)}
                                 \longrightarrow e^{-3A u^2}.
 \tag{3}
$$
对任意允许的扇区序列及每个固定 $u$ 成立。若用全部多重态，按[逐自旋两式](local-spin.md)相同的实 Laplace 比值论证即可。此处磁反号在 (3) 的区分已经包含在实热谱的正测度中。

## 用有紧频带的测试取窗

以下 $W$ 可取 $E^\gamma$ 或 $1/t$。以 $\Delta$ 为同一扇区中的能量，定义正测度
$$
        \nu_t=\frac{1}{W t^2 H(t)}
                      \sum_{\Delta} e^{-t\Delta}
                               \delta_{(\Delta-E)/W}.
$$
对任意 Schwartz 函数 $\psi$，其 Fourier 变换 $\widehat\psi$ 光滑紧支，取约定
$\psi(y)=(2\pi)^{-1}\int e^{-i k y}\widehat\psi(k)\,dk$。
则
$$
       \int\psi\,d\nu_t=\frac1{2\pi}
           \int \widehat\psi(W t^2 u)
                  e^{i u t^2 E}\frac{H(t+i u t^2)}{H(t)}\,du
                   \longrightarrow
                        \frac1{\sqrt{12\pi A}}\int\psi(y)\,dy .
 \tag{4}
$$
在积分支撑上 $|t^2 u|\le C_\psi/W\le t^\delta$ 可取某个固定 $\delta>0$，且 $W t^2\to0$。故由 (2)–(3) 支配收敛，右端常数为 $(2\pi)^{-1}\int e^{-3A u^2}\,du$。

对一枚此类非负 $\psi$，令其在 $[-1,1]$ 上大于一，例如取紧支光滑频谱的逆变换取模平方，再调整尺度和振幅。任意平移只在 (4) 乘模一相位，故有所有单位区间上的统一质量上盖。对任一光滑紧支函数，先在频域作光滑扩张截断，所得测试在 Schwartz 空间收敛，故可由该上盖传递 (4)。再以正测度夹逼到全部有限区间及紧区间上的有界分段连续权，极限 Lebesgue 测度没有原子。这个论证同时对任何允许的变动自旋序列成立，从而得到指定范围内的一致性。

## 解开热权

当 $W=E^\gamma,\ \gamma<1/3$ 时，$tW\to0$，故所需窗内 $e^{t\Delta}=e^{tE}(1+o(1))$。于是计数等价于
$$
            (b-a) W t^2 e^{tE} H(t)/\sqrt{12\pi A}.
$$
累积数取 $W=1/t$，在 (4) 用 $e^y\mathbf1_{y\le0}$，无穷远用单位窗质量上盖及负半轴指数尾，所得为 $t e^{tE}H(t)/\sqrt{12\pi A}$。现在 $tE=2A/t^2$。代入[初级热和等价式](no-log.md#积分及计数的改进)即得 (1)。同样 $W=1/t$ 的有限 $[a,b]$ 窗中，(1) 的第二行把 $b-a$ 换为 $e^b-e^a$。
