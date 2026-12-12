# 薄谱带的推进漏出与混合检验的共同速度

Lacia，ising-11。第一节在题定三维临界最近邻的任一实际切线采用 [02 推进速度 (1)–(4)][speed] 的候选前提。第二节以后用 [两份标量 (1)–(9)](mix.md) 的抽象正能模型。结论为即使共同推进速度的模等于一，配合该模型的其它估计，质量奇次项仍可出现。不是题定 Ising 模型的反例。

## 方向的精确读数

令 $P$ 为全方向共同上谱算子，去真空后 $Y=\log P$。沿实水平单位方向 $n$ 的推进为 $U_t=\exp(itK_n)$。用 $D_n=n\cdot D$，约定 $e^{-isY}K_ne^{isY}=K_n+sD_n$，$|D|\le1$。对任意普通向量 $f$、$\delta>0$、$a\in\mathbb R$ 及 $t>0$，置
$$
      v_{r,t}=\mathbf1_{[r,r+\delta t]}(Y) f,\qquad
      \ell_n(t)=\int_\mathbb R
           \|\mathbf1_{\{Y>r+at\}} U_t v_{r,t}\|^2\,\frac{dr}{t}.
$$
则
$$
       \boxed{\quad
        \lim_{t\downarrow0}\ell_n(t)
            =\int_0^\delta
                   \langle f,\mathbf1_{\{x-D_n>a\}}f\rangle\,dx .
              \quad}                                                \tag{1}
$$
用严格或非严格不等式不影响积分。证明对有界算子 $B$ 定义收缩于 $\|B\|$ 的作用
$$
       (\mathcal R_t(B)g)(\omega)
                  =e^{-i\omega Y/t} B e^{i\omega Y/t}g(\omega)
$$
在 $L^2(d\omega;\mathcal H)$ 上。用逆 Fourier 相位 $e^{i\omega x}$。给定 $p(x)=\mathbf1_{[0,\delta]}(x)$，在 $x$ 变量逆变换 $\mathcal R_t(U_t)(\widehat p f)$，其中 Fourier 取酉规范。所得函数为
$$
        x\longmapsto\int E_Y(dy)\, U_t\, p(x+(Y-y)/t) f .
$$
此式按谱分划的二次极限解释。对输出谱值 $y$，令 $r=y-tx$，于是 $p(x+(Y-y)/t)f=v_{r,t}$，且 $y>r+at$ 正好是 $x>a$。故该函数在 $x>a$ 上的二次范数平方等于 $\ell_n(t)$。为避免逐点对算子谱积分，可先把输出 $Y$ 换为等距网格的阶梯逼近，令左侧调制和 $\ell_n$ 的输出投影同时使用这个阶梯变量。傅里叶侧由支配收敛，实轴侧由 $\int\|v_{r,t}\|^2 dr/t=\delta\|f\|^2$ 与几乎处处投影收敛得到原式。输入可原样保留。

按推进式，
$$
         e^{-i\omega Y/t}U_t e^{i\omega Y/t}
                      =\exp\big(i(tK_n+\omega D_n)\big)
                          \longrightarrow e^{i\omega D_n}
                                                         \quad\text{强}.
$$
例如在 $K_n$ 的域上用有界扰动的强预解收敛即可。于是逆变换强趋 $p(x+D_n)f$，在 $x>a$ 积分即得 (1)。负号来自测量的是输出减输入的位移。

特别取 $0<\delta<1/8$，$a=1-2\delta$，$N_\delta$ 为有限个单位方向，使每个单位方向与其中某个方向的内积超过 $1-\delta$。如果 $|D|=1$，则
$$
           \lim_{t\downarrow0}\sum_{n\in N_\delta}\ell_n(t)
                              \ge\delta\|f\|^2.                     \tag{2}
$$
反过来只要对趋零的 $\delta$ 和所有固定 $f$，左端有某个严格正倍数的 $\|f\|^2$ 下盖，倍数可依赖 $\delta$，即有 $|D|=1$。因为任一支在 $|D|\le1-4\delta$ 的 $f$ 在 (1) 中右端均为零。这里给实际切线的是判别，未在实际切线上证明 (2)。

## 混合模型的漏出下盖

对[混合表示 (5)](mix.md) 用 $Y^0=\log P^0$ 表两份参考直和的量。其共同低带经 $T$ 映到 $Y$ 的同一低带。因此对所有 $b$ 和所有 $v$，
$$
     \frac1{\|T\|}\|\mathbf1_{Y>b}v\|
       \le \|\mathbf1_{Y^0>b}T^{-1}v\|
       \le \|T^{-1}\|\|\mathbf1_{Y>b}v\|.                            \tag{3}
$$
这是到相应低带的距离比较。两份 Kelvin 表示内 $Y^0$ 乘
$$
                \log((E+|\mathbf p|)/2).
$$
Lorentz 推进在该表示中仍作实推进，因 Kelvin 与它对易。对每个正能点，选择 $n\in N_\delta$，其与 $\mathbf p$ 方向的内积大于 $1-\delta$，在 $\mathbf p=0$ 时任取。则对全部 $t>0$，
$$
             Y^0(g_{tn}p)-Y^0(p)\ge(1-\delta)t                      \tag{4}
$$
其中 $g_{tn}$ 为相应的实推进。在非零动量处，左边沿 $t$ 的导数是推进后空间动量与 $n$ 的夹角余弦，因纵分量递增而横分量不变，此余弦非减。零端的右导数是一。由此对 $w=T^{-1}v_{r,t}$ 有
$$
   \sum_{n\in N_\delta}
            \|\mathbf1_{\{Y^0>r+at\}}U_{tn} w\|^2
                  \ge \|\mathbf1_{\{Y^0>r\}}w\|^2 .
$$
$U_{tn}$ 是各方向的推进。按单份正能测度换元即可，未把 $Y$ 本身当作动量乘子。用 (3) 和 $T$ 的推进交织，两端放回混合空间，再对 $r$ 积分，得
$$
       \sum_{n\in N_\delta}\ell_n(t)
                    \ge\frac{\delta}{\|T\|^2\|T^{-1}\|^2}\|f\|^2 .
                                                                    \tag{5}
$$
在此模型中 (1) 所用的推进式也确实成立。因[混合 (5)](mix.md) 的子空间对应和参考表上 $|Y^0(g_{tn}p)-Y^0(p)|\le |t|$，混合侧的 $U_{tn}$ 把每一低带送到放宽 $|t|$ 的低带，伴随也满足，故在 $Y$ 上有该传播宽度。于是可按 [02 有限速度一节][speed] 对推进作 Bernstein 微分，得与 $Y$ 强对易的 $D_i$，$|D|\le1$。两分量强对易也只用该稿的缩参群交换子和旋转不改变共同谱带。结合 (1) 和 (5)，本模型有
$$
                           \boxed{|D|=1.}                            \tag{6}
$$

## 能量速度

模型的能量二次项满足
$$
                       \boxed{4(V_0,\mathbf V)=(1,D).}             \tag{7}
$$
列明所需输入，防止把仅在实际切线上得到的某些条件隐含地用于抽象表示。对任意未来因果 $u$，记 $H_u=u^0 E-\mathbf u\cdot\mathbf p$，$Z=\sqrt P$。参考及混合模型中，$\cos(t\sqrt{H_u})$ 在单根 $\sqrt{Q_n}$ 上有宽度至多 $|t|c_n(u)$，
$$
                    c_n(u)=\tfrac12\sqrt{u^0-\mathbf u\cdot n}.
$$
在单份参考表可直接计算。$Q_n=b(Y_k^2+X^2)$，$Y_k=i\partial_k$，$H_u$ 在固定 $b$ 处的二阶部分为 $(u^0-\mathbf u\cdot n)(k^2+M^2)/(4b)$，其余至多一次横动量及常数。按 [t16y 平方根传播 (1)][tube] 的同一配方和[混合稿](mix.md)的参考型得到宽度。再由 $T$ 交织与[混合 (5)](mix.md) 的单根版本保留低带包含，对伴随也成立。共同 $Z$ 的速度至多为 $\max_n c_n(u)$。所以 [02 速度稿 (2)–(3)][speed] 的二次项和强极限均可用。

为核对定向常数，沿任意向量 $h$ 作快度 $t h$ 的推进，考虑
$C_t=\cos(t\sqrt{H_u})U_{th}$。$Z\le z$ 的输入，先推进时各根 $\sqrt{Q_n}$ 预算按逆推进时间分量的平方根变化，故共同输出预算至多
$$
         z+t\max_n \{c_n(u)-z h\cdot n/2\}+O(t^2)
                                      \qquad(t\downarrow0).
$$
这在 $z$ 的正紧段上一致。按 [t16y 联合读数 (5)–(6)][joint] 的单余弦版本，在 $Z,D,V$ 的每个联合谱点 $(z,d_*,v)$ 得
$$
         \sqrt{u^0 v_0-\mathbf u\cdot\mathbf v}
                 \le \max_n\{c_n(u)-z h\cdot n/2\}
                                      +z h\cdot d_*/2 .
$$
这里只需两点正测度。具体在小 $Z$ 段上用 $e^{-i\omega Z/t}C_t e^{i\omega Z/t}$ 测试，频率按输入减输出读。强极限为 $e^{i\omega Z h\cdot D/2}\cos(\omega\sqrt{V_u})$，故其最低频率不小于预算给的下端，再缩小谱段。由 (6) 取 $h=-L d_*$，令 $L\to\infty$，右边趋 $c_{d_*}(u)$。取 $u=(1,d_*)$，得 $\mathbf v=v_0 d_*$，因 $v$ 在闭前锥中。参数可先取可数稠密集。

最后 [t16x 推进与自旋 (1)–(2)][boost] 给
$$
                    |D|^2\le4(V_0+\sqrt{V_0^2-|\mathbf V|^2}).
$$
所用 [02 逐质量 Hankel (3)][hankel] 在此只用各根 $Q_n$ 上的横位置支撑、正质量和整数静止自旋，全部成立。该稿的高频测试稠密也可用参考表示中伸缩光滑、物理能量型有限的波，再乘 $Z$ 的正紧带光滑截断，后者由速度论证保持能量型。因 $V_0\le1/4$，得到 (7)。

结合[混合稿 (7)](mix.md)，(6)–(7) 仍容许单磁质量奇项。实际模型另有横向位置概率和转动关系，不能用本反测否定使用这些附加输入的证明。以上仅手核薄层极限以及抽象表示满足所用接口的部分。

[speed]: ../20261211-ising-c4-02-entropy/front/velocity.md
[kelvin]: ../20261211-scale-rigidity/traceprobe/inversion.md
[tube]: ../20261211-scale-rigidity/traceprobe/tube.md
[joint]: ../20261211-scale-rigidity/sphere/velocity.md
[boost]: ../20261211-ising-kac-fold/mellin/boost.md
[hankel]: ../20261211-ising-c4-02-entropy/front/hankel.md
