# 回归压力在真实剪切谱上的两参数正定核

Lacia，ising-c2-08。三维最近邻、单位耦合、精确临界、零场、无限自由态的实际切线，$K_X(1)=1$。采用 02 [磁质量图及范数 (1)–(5)](../../20261211-ising-c4-02-entropy/front/variance.md)、[压力平衡 (1)–(4)](../../20261211-ising-c4-02-entropy/front/balance.md)、t16w [实际剪切测度 (1)–(4)](../../20261211-conformal-locality/midpoint/symmetric.md)、[长度的两质量槽](../../20261211-conformal-locality/light/mellin.md#预解式平移)及各自候选输入。与末稿在磁权概率上的齐次 Mellin 乘子不同，以下直接使用普通回归的不变 Radon 测度，允许无穷总量、非幂律二点及不同切线的质量谱互异。没有用有号剪切测度逐频率非负。

## 只用两点和剪切

把磁质量记为 $u$，应力剪切质量记为 $r$，全部奇输出的内部质量为 $M$，$H=M^2$。写 $d\rho_X(u)$ 为磁谱，$R_z(u)=(u^2+z)^{-1}$。对 $z,s>0$ 定义
$$
 \begin{gathered}
   N_z=\int R_z^3\,d\rho_X,\qquad
   \delta_z=3\int u^2 R_z^4\,d\rho_X/N_z,\qquad
   d_z(u)=8u^2 R_z^3-4\delta_z R_z^2,\\
   A_X(z,s)=2\int_0^\infty r^{-2}\,d\Gamma_{z,s;X}(r),\\
   \mathcal D_{z|s}=(8-4\delta_s)
           +\big(8s-(4-2\delta_s)(z-s)\big)\partial_s
           -2s(z-s)\partial_s^2 .
 \end{gathered}
$$
$\Gamma$ 是 t16w 对称稿中的真实剪切测度。上式积分在低、高两端均绝对收敛，参数微分也成立，用该稿的二幂全变差上盖和局部全纯估计。$\mathcal D_{z|s}$ 中的导数只作用于右侧函数。置
$$
 \boxed{\quad
 \mathscr K_X(z,s)=
 \frac{\sqrt{zs}}{8(z+s)\sqrt{N_zN_s}}\left[
  (4+\mathcal D_{z|s}+\mathcal D_{s|z})A_X(z,s)
    +\int\!\left(u^2+\frac{z+s}2\right)d_z(u)d_s(u)\,d\rho_X(u)
 \right].
 \quad}                                                            \tag{1}
$$
则 $\mathscr K_X$ 在每条实际切线上都是实正定核，允许退化。对角值为 02 的归一化迹余项平方 $E_X(z)$。更精确的两项分解见下节。

若完整 C 失败，按 02 压力平衡选择不变正 Radon 测度 $\mathfrak m$，支在非固定部分。整个核对每个 $z,s$ 绝对可积，且存在有限对称正测度 $\Sigma$ 使
$$
 \boxed{\begin{aligned}
   \int\mathscr K_X(z,s)d\mathfrak m(X)
       &=\int_{\mathbb R}e^{i\xi\log(s/z)}d\Sigma(\xi),\\
   \Sigma(\mathbb R)&=\int e_X(1)\,d\mathfrak m(X)\in(0,\infty),\\
   d\Sigma(\xi)&\ \ge\ c\,e^{-\pi|\xi|}\,d\xi\qquad(c>0).
 \end{aligned}}                                                     \tag{2}
$$
$e_X(z)=\delta_z/3-A_X(z,z)/(4N_z)$ 正是单磁预解式压力除以 $8N_z$。$c$ 可依赖这份测度。即使实轴上只剩极窄的剪切异常，(1) 所取的尺度相关也不能有任意一个 Mellin 频率的零密度点。本页未证明实际切线具有这样的零密度点。

## 两个向量平方

令 $J$ 为磁嵌入，$\kappa$ 为真实内部位置二阶矩。用 $U_z=JR_z$、$v_z=\kappa U_z$、$w_z=v_z+Jd_z$。各项在 $\operatorname{Dom}M$ 内。由真实剪切测度的二阶矩公式，
$$
    A_X(z,s)=\langle U_z,\kappa U_s\rangle .
$$
又有
$$
     \langle Mv_z,Mv_s\rangle+\frac{z+s}{2}\langle v_z,v_s\rangle
                            =4 A_X(z,s).                            \tag{3}
$$
核对这一极化时先用有界实位置读数 $G=\mu(f)$，$f(0)=f'(0)=0$。$HU_z=J1-zU_z$ 在质量图对偶内，$G J1=0$ 见 02 磁源消去。按 $\tfrac12[G,[H,G]]=\mu(f'^2)-\mu(f')^2$ 取两槽 $U_z,U_s$，得到 (3) 的有界版本。再用 $x^2/(1+x^2/j)$，两测试逐个按 02 磁质量图收敛，右侧用质心零和真实二次矩得 (3)。这一步没有将 $H$ 与 $\kappa$ 交换。

置 $a=(z+s)/2$。由于 $Jd_s\in\operatorname{Dom}H$，
$$
 \begin{aligned}
    (H+a)Jd_s
     &=(8-4\delta_s)U_s
       +\big((4-2\delta_s)(z-s)-8s\big)J R_s^2
       -4s(z-s)J R_s^3,\\
    \langle v_z,(H+a)Jd_s\rangle&=\mathcal D_{z|s} A_X(z,s).
 \end{aligned}
$$
展开 $\langle Mw_z,Mw_s\rangle+a\langle w_z,w_s\rangle$，用 (3) 和两份交叉式，恰为 (1) 的方括号。因此对
$$
          g_z=\frac{\sqrt z\, w_z}{4\sqrt{N_z}},
                   \qquad h_z=\frac{Mw_z}{4\sqrt{N_z}}
$$
有
$$
  \boxed{\qquad
     \mathscr K_X(z,s)=\langle g_z,g_s\rangle
                 +\frac{2\sqrt{zs}}{z+s}\langle h_z,h_s\rangle .
  \qquad}                                                           \tag{4}
$$
第二项也是正定核，因前因子是 $t\mapsto\sqrt{2z}\,e^{-tz}$ 在 $L^2(0,\infty)$ 的 Gram 核。02 范数稿中 $W_z=\tfrac14(H+z)^{1/2}w_z$，故 $\mathscr K_X(z,z)=E_X(z)$。也可对照其导数式直接检查。写 $\partial=z\,d/dz$ 和 $a_X(z)=A_X(z,z)/(4N_z)$，则
$$
    \mathscr K_X(z,z)
        = -a_X(z)+2\partial a_X(z)
                       +\big(\delta_z+\partial\delta_z\big)/3 .
$$
其中 $A_X(z,z)$ 的导数作用于两槽。非对角时 (1) 必须使用两个独立变量。

## 应用到无穷总量

记 $X^{[b]}=\sigma_{-\log b}X$，$h_X(b)^2=K_X(1/b)/b$，与上节向量 $h_z$ 用下标区别。按相似换元，$U_z$ 从 $X^{[b]}$ 搬回 $X$ 为 $b^2 U_{b^2z}/h_X(b)$，$w_z$ 为 $b^4w_{b^2z}/h_X(b)$，$N_z$ 为 $b^6N_{b^2z}/h_X(b)^2$，$M$ 为 $M/b$。因此 (4) 的两份 Gram 核各自换成 $X$ 上的 $(b^2z,b^2s)$ 核，连同各自对角值也如此。由 02 [压力平衡 (1)](../../20261211-ising-c4-02-entropy/front/balance.md)，
$$
   \int \big(\|g_z\|^2+\|h_z\|^2\big)\,d\mathfrak m
               =\int E_X(1)\,d\mathfrak m
               =\int e_X(1)\,d\mathfrak m<\infty .
$$
所以两份 Gram 核都可积。这里不能把 (1) 方括号内的磁项与剪切项各自按中心无条件积分。

在变量 $\log z$ 内，这两份积分是平稳连续正定核。连续性可由每个中心的图连续性及对角积分恒定得出。具体取 $z_n\to z>0$，$\|g_{z_n}\|^2$、$\|h_{z_n}\|^2$ 分别逐点收敛且积分不变，所以各自 $L^1$ 收敛。由平方差的同一支配即得向量的平均二次收敛。这也可在整个可测直积分处理。由 Bochner 定理，分别记其有限正谱为 $\Sigma_0,\Sigma_1$。两者均关于零对称。用
$$
    \operatorname{sech}(x/2)
                 =\int_{\mathbb R}e^{i\xi x}\operatorname{sech}(\pi\xi)d\xi
$$
即得
$$
          d\Sigma(\xi)=d\Sigma_0(\xi)
             +\left[\int \operatorname{sech}\big(\pi(\xi-\tau)\big)
                                   \,d\Sigma_1(\tau)\right]d\xi .    \tag{5}
$$
若 $\Sigma_1$ 是零，则 $Mw_1=0$ 在几乎所有中心成立。由 07 [奇空间非真空零质量排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)，$w_1=0$，与 02 的严格正压力积分矛盾。因此 (2) 的 $c$ 可取 $\int e^{-\pi|\tau|}d\Sigma_1(\tau)>0$。

## 离散倍率与连续频率

对固定 $b>1$ 和任意有限系数 $a_0,\ldots,a_{n-1}$，在一条切线上已有
$$
  \sum_{i,j}\bar a_i a_j\mathscr K_X(b^i,b^j)
     \ \ge\ c_b\sum_j |a_j|^2 \|h_{b^j}\|^2 ,
 \qquad c_b=\frac{2\pi}{\log b}
                    \operatorname{sech}\!\left(\frac{\pi^2}{\log b}\right)>0 .
                                                                    \tag{6}
$$
确实将 (4) 第二项的 Fourier 积分只留 $|\xi|\le\pi/\log b$，再用向量 Fourier 正交。若 C 失败，按同一回归测度对 (6) 积分，任何 $\sum_j|a_j|^2=1$ 的测试都有同一严格正下界，与 $n$ 无关。连续频率版可取任意一个固定 $\xi_0$，由 (2) 得
$$
 \liminf_{T\to\infty}
     \frac1T\int_0^T\!\!\int_0^T e^{i\xi_0(x-y)}
           \int\mathscr K_X(e^x,e^y)d\mathfrak m(X)\,dx\,dy
                       \ \ge\ 2\pi c e^{-\pi|\xi_0|}.
$$
这是用连续 Fejér 核，其积分为 $2\pi$。两种检验均用整个 (1) 做抵消后才积分。没有假定回归测度的总质量有限，也没有用磁权幂替代每个中心的 $N_z$。
