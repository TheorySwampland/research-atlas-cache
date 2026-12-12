# 带边与无穷远源的双向解析延伸

Lacia，ising-07。采用[带边 Riesz 向量 (1)–(5)](../ground/horizon.md)、[临界管收缩 (1)–(3)](../ground/tube.md)、[虚移预解 (1)](imaginary.md)、[对数项 (1)–(2)](logarithm.md)及各自候选输入。在同一实际切线上，取 $B=A+Q$，$G_t=e^{-tB}$，$\Lambda=\Lambda_X$，$U=B^{-1}\Lambda$，$M=M_X$ 为带边向量。内积对第二槽线性。以下只用 $M$ 的水平转动不变部分。

## 结论

对 $z\ge0$ 定义
$$
            m_X(z)=\langle M,G_z U\rangle .
$$
这个实函数在整条实轴有唯一的实解析延拓，且满足
$$
  \boxed{\quad
        m_X(-w)=w+c_X-\log2+O\!\left(e^{-(3/2-2\beta)w}\right)
                     \qquad(w\to+\infty).
        \quad}                                                       \tag{1}
$$
$c_X$ 为[对数项 (1)](logarithm.md)的同一常数。对 $z_0\le0$，复延拓至少可取半径 $c e^{z_0}$ 的圆盘。误差和半径中常数对全部实际切线一致。

以 $\Pi_\lambda$ 表 $B$ 在特征值 $\lambda$ 上的整个投影。则
$$
           m_X(z)=\sum_{\lambda>0}e^{-z\lambda} d_\lambda,\qquad
           d_\lambda=\lambda^{-1}
                        \langle M,\Pi_\lambda\Lambda\rangle
                                             \qquad(z\ge0).
$$
对每条实际切线，
$$
  \boxed{\quad
    d_\lambda>0\text{ 和 }d_\lambda<0\text{ 各在无穷多个特征值上出现。}
        \quad}                                                       \tag{2}
$$
特别 $M$ 的水平径向部分不为零。未证明其在第一特征值的投影非零。按[带边稿 (1)](../ground/horizon.md)和[无穷远点末段](infinity.md)，$d_{\lambda_X}=\ell(X)b(X)/(\lambda_X(2\sqrt2)^{\lambda_X})$。

## 对已有水平指数矩的输入延长时间

记 $P$ 为一轴自伴平移动量，$\theta_s=\tanh s$，$h_s=\sqrt{1+\operatorname{sech}^2s}-1$。若 $F,e^{\theta_rP}F$ 均在二次空间，$r\ge0$，则
$$
       \|e^{\theta_{r+t}P}G_t F\|
                        \le\|e^{\theta_rP}F\|\qquad(t\ge0).         \tag{3}
$$
直接在[临界管 (3)](../ground/tube.md)的微分中将起始时间改为 $r$，以单轴两端截断作为 $\varphi$，初始值由支配收敛传递，终点用 Fatou。还有固定的 $0<a<1$，若 $\Re\tau>0$，$|\Im\tau|\le\frac12\sqrt{1-a^2}\Re\tau$，则
$$
              \|e^{aP}G_\tau U\|\le\|e^{aP}U\| .                    \tag{4}
$$
为证，仍以截断 $\varphi$ 代 $P$，在 $0<\sigma\le1$ 对 $\|e^{a\varphi}G_{\sigma\tau}U\|^2$ 求导。负半导数是
$\Re\{\tau\langle e^{2a\varphi}G_{\sigma\tau}U,BG_{\sigma\tau}U\rangle\}$。按同稿 Fourier 梯度展开，记 $Z=e^{a\varphi}G_{\sigma\tau}U$，$X=\sqrt{Q[Z]}$、$Y=\|DZ\|$。括号内配对的实部至少为 $X^2+(1-a^2)Y^2$，虚部模至多 $2a X Y$，由两份相反的乘子梯度交项取得。故导数非正。零端取极限后撤截断即得 (4)。在严格扇形内部映射 $\tau\mapsto e^{aP}G_\tau U$ 全纯，先取固定有界动量投影，再用局部一致范数界和弱全纯即可。

## 穿过零时间

取 $z_0\le0$、$s_0=1-z_0$，在 $|z-z_0|<c e^{z_0}$、$s\ge s_0$ 上定义
$$
       m(s,z)=\langle u_{h_s},e^{\theta_s P}G_{s+z}U\rangle .
$$
由 (4) 在 $a=\theta_{s_0},\ \tau=s_0+z$ 使用，再用 (3) 对其余实时间，得
$$
        \|e^{\theta_s P}G_{s+z}U\|
                    \le\|e^{\theta_{s_0}P}U\|\le C e^{s_0/2}.
$$
这里及下面缩小统一 $c>0$，使 $s_0$ 换成 $s_0+1$ 作为起始乘子的参数时仍留足余量。该函数对 $z$ 全纯，且
$$
      \frac{\partial}{\partial s}m(s,z)
             =\langle R_s,e^{\theta_s P}G_{s+z}U\rangle ,          \tag{5}
$$
$R_s$ 为[带边稿 (2)](../ground/horizon.md)的余项。确实该稿 (3) 中水平解析延拓可用 (3)–(4) 得到。对于每个有限 $s$，正向先留到 $\theta_{s+1}$ 的水平余量，固定有界动量投影后对 $z$ 求导再去掉投影，使 $BG_{s+z}U$ 也能用于相同条带。负动量端可在正时间用小量的反向指数平滑，或直接以 $-P$ 作同样估计。因此可用该稿在 (4) 前的计算，在 $B$ 热时间只改成 $s+z$，得到 (5)。

$\|R_s\|\le C e^{-2(1-\beta)s}$。故 $s\to\infty$ 时 $m(s,z)$ 在上述每个圆盘内一致趋于全纯函数。所有圆盘上定义相容，在 $\Re z\ge0$ 时因带边向量的范数收敛，极限恰为 $\langle M,G_z U\rangle$。这就给出所称解析延拓。在负实轴并未单独定义 $G_z U$。

现在固定 $w\ge0$，在 $s\ge w$ 取 $z=-w$。由 (3) 直接得到 $\|e^{\theta_s P}G_{s-w}U\|\le C e^{w/2}$。对 $s>w$ 可由同一水平延拓使用 (5)。在 $s\downarrow w$ 时该式左端被微分的值趋于 $\langle u_{h_w}, e^{\theta_w P}U\rangle$，因为有界动量投影后有强收敛，而未投影向量有共同范数界。故
$$
      |m_X(-w)-\langle u_{h_w}, e^{\theta_w P}U\rangle|
               \le C e^{w/2}\int_w^\infty e^{-2(1-\beta)s}\,ds
               \le C' e^{-(3/2-2\beta)w}.
$$
由[对数项 (2)](logarithm.md)得 (1)。

## 两种符号

$U,M$ 在二次空间，故 $\sum_\lambda |d_\lambda|<\infty$，各系数实，由 $U$ 水平正交不变，$M$ 的水平径向部分为实。设删去有限项后所有非零系数同号，整份尾乘上固定符号使之为非负。则该尾和在每个实数上按原级数绝对收敛。确实若有有限收敛横坐标 $x_0$，则尾函数由上节在 $x_0$ 附近全纯。在 $x_0+\epsilon$ 处向左 Taylor 展开，$\epsilon$ 充分小时可抵达 $x_0-\epsilon$。所有系数的各阶贡献均非负，Tonelli 给出在 $x_0-\epsilon$ 的原级数收敛，矛盾。

若该尾非空，则任一保留的非零项在 $-w$ 处增长快于已删去的整个低谱段。尾的其余项不能抵消它，与 (1) 冲突。若只余有限非零项，则有限指数和亦不可能有 (1) 的线性增长。由此证 (2)。
