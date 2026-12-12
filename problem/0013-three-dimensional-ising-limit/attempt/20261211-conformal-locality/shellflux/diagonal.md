# 远横向通量在相对横坐标零处的可积性

本页逐条实际切线，采用[异侧通量 (1)–(3)](flux.md)的上游、[紧带上的双磁波](shift.md#真实两磁点的变换)、[二点与 Wick 上盖](../field/base.md)。不预设尺度律。与[共形模型 (3)](model.md)一致，这里估计的是去掉横向对角小带的费用，未给逐点有界性。

## 结论

固定实 $F\in C_c^\infty(\mathbb R)$ 及有界开区间 $I$，$\overline I$ 离 $\operatorname{supp}F$ 有正距。取单枚切线上的磁点
$$
          A_y=\phi(-s,\epsilon,y),\qquad
          C_z=\phi(t,-\epsilon,z),\qquad
           s,t,\epsilon>0,\quad y,z\in I .
$$
沿用[热配对稿 (1)](thermal.md)中
$\mathcal K^F_\epsilon=i^{-1}\langle C_z\Omega,H_F A_y\Omega\rangle$
的记号，但未对切线作平均。$\mathcal K^F_0$ 在 $y\ne z$ 处由右、左楔边界定义。记
$$
                    \gamma=(3-4\beta)/5>0 .
$$
令 $W\in C_c^\infty((0,\infty)^2\times I^2)$。有
$$
 \boxed{\begin{aligned}
      &\lim_{\epsilon\downarrow0}\int W\,\mathcal K^F_\epsilon
               = \lim_{h\downarrow0}\int_{|y-z|>h}
                                      W\,\mathcal K^F_0 ,\\
      &\left|\int W\,\mathcal K^F_\epsilon -
            \lim_{h\downarrow0}\int_{|y-z|>h} W\,\mathcal K^F_0\right|
                  \le C\,p_m(W)\epsilon^\gamma .
 \end{aligned}}                                                    \tag{1}
$$
这里以及以下的积分采用 $ds\,dt\,dy\,dz$。固定测试支撑时 $p_m$ 为有限阶光滑半范数，其阶数与 $\epsilon$ 无关。对 $0\le\epsilon\le\epsilon_0$，若限制 $|y-z|\le h$，相同配对的绝对值至多 $C p_m(W)h^{3/2-2\beta}$，$\epsilon=0$ 时在相对变量先用穿孔积分。所有上盖可对切线一致。只证明在切口和共同横平移已作测试后，对剩余的相对横坐标有可积上盖。

## 单位类空对的横向动量

以 $H$ 表通常时间能量，$k$ 表横向动量。任意固定紧集的严格类空点对上取中心化向量
$$
          \Psi=(\phi(x_2)\phi(x_1)-
                     \langle\Omega,\phi(x_2)\phi(x_1)\Omega\rangle)\Omega
$$
在每条紧能带的限制。对 $R\ge1$ 和 $0<h\le1$ 有
$$
        \boxed{\quad
      \|\mathbf1_{H\le R,\,|k|\le h}\Psi\|
                           \le C(1+R)^m\sqrt h .
        \quad}                                                       \tag{2}
$$
先列两个上盖。

* 在 $H\le R$ 上，$\Psi$ 及其对任意点参数的一阶导数有 $C(1+R)^m$ 的范数上盖。这由[异侧通量稿 (3) 后](flux.md#去掉磁窗及保持过渡带位置)的两次序 Fourier 支撑证明。其常数可对单位距二点归一的切线一致，因为原始双磁向量的温和半范数上盖只需[磁能量稿 (1)–(4)](../../20261211-ising-kac-fold/modular/energy.md)的两次场作用及平移导数，对固定阶这些上盖一致。实 Lorentz 搬运后的点仍在严格类空紧集中时同样适用。
* 对 $0<\rho\le1$，有 $\|\mathbf1_{H\le\rho}\Psi\|\le C\rho^{2\alpha}$。把两点用有界的实 Lorentz 变换搬到同一时刻，再作平移。紧集上可以公共上盖控制这些参数，故能带至多放大一固定倍率。等时点对可用 $\|e^{-H/\rho}\Psi\|$ 上盖投影，代价仍为常数。该范数平方由欧氏时间间隔 $2/\rho$ 的中心化四点给出，原侧配对在 Wick 上盖中由中心化恰好消去，余下两种跨侧配对各至多 $C\rho^{4\alpha}$。严格磁幂在大距离给这里的 $\alpha>1/2$。正时间等式可先用分离面磁窗，按欧氏分离核取强极限，再按[紧带识别](shift.md#真实两磁点的变换)认回上述 $\Psi$。去掉真空是这一小能量上盖的必要步骤。

令 $U(\lambda)$ 为沿横轴的 Lorentz 推进，取 $|\lambda|\le1$。以 $P$ 表联合谱条件 $\rho\le H<2\rho,\ |k|\le h$ 的投影，以 $\widetilde P$ 表 $\rho/e\le H\le 2e\rho$ 的能带。对于 Hilbert 向量 $w$，
$$
           \int_{-1}^{1}\|P U(\lambda)^* w\|^2\,d\lambda
                    \le C\min(1,h/\rho)\|\widetilde P w\|^2 .       \tag{3}
$$
因在共同谱上 $k$ 变为 $k\cosh\lambda\pm H\sinh\lambda$，沿参数的导数模即相应变换后能量。落入目标能段时原能量在稍大的带内，且横动量在整个参数段单调，故参数长度有上述上盖。

取 $\chi\in C_c^\infty((-1,1))$，$\chi(0)=1$。在 $\widetilde P$ 带上写
$$
                w(\lambda)=\chi(\lambda)\widetilde P U(\lambda)\Psi .
$$
该式可在输入先取更大的紧带，使全部 $\lambda$ 均覆盖目标带的逆像。由实协变，$w$ 在该带上是光滑移动的点对波，故 $\|w\|_{L^2_\lambda} \le C\rho^{2\alpha}$ 当 $\rho\le1$，$\|w'\|_{L^2_\lambda}\le C(1+\rho)^m$。两范数在 $\rho\ge1$ 时都是多项式上盖。把 $w$ 在 $[-1,1]$ 写成 Hilbert 值 Fourier 级数，系数为 $w_n$。有
$$
       \Big(\sum_n\|w_n\|\Big)^2
           \le C\|w\|_{L^2}\big(\|w\|_{L^2}+\|w'\|_{L^2}\big).
$$
可按 $1+\|w'\|_2/\|w\|_2$ 分频，以 Cauchy 不等式证明。对 $P U(\lambda)^*w(\lambda)=\chi(\lambda)P\Psi$ 用三角不等式及 (3)，得
$$
       \|P\Psi\|^2
             \le C\min(1,h/\rho)
             \begin{cases}
                 \rho^{2\alpha},&0<\rho\le1,\\
                 (1+\rho)^{2m},&\rho\ge1.
             \end{cases}                                           \tag{4}
$$
按二幂段相加即得 (2)，低能处只需 $2\alpha>1$。零能投影在中心化后为零。这里先用固定向量版 (3) 再展开可变向量，未在含 $U(\lambda)^*$ 的表达式上微分截断投影。

## 缩放磁对

改用 $\ell=s+t,\ \tau=s,\ x=z-y$，把两点沿 $u$ 同移 $s$，于是第一点 $u=0$，第二点 $u=\ell$，切口 $u=\tau$。记 $y=0$ 时这对点的中心化波为 $\Psi_{\epsilon,\ell,x}$。对任意迅降 $\psi(k)$，在 $\ell$ 的正紧段上，
$$
 \begin{aligned}
       \|\mathbf1_{H\le R}\psi(k)\Psi_{\epsilon,\ell,x}\|
          &\le C_\psi(1+R)^m r^{1/2-2\beta},\\
       r&=\sqrt{x^2+4\epsilon\ell}.
 \end{aligned}                                                      \tag{5}
$$
此处 $r$ 在一个固定有界区间，取 $r>0$。当 $r$ 离零有正距时用紧集上盖。对 $0<r\le1$，先纵向推进 $u\mapsto r u,\ v\mapsto v/r$，再按长度倍率 $r$ 改为新的单位。两点相对坐标为 $(\ell,-2\epsilon/r^2,x/r)$，各分量有界，类空间隔平方为一。原能带 $H\le R$ 在推进时最多变为 $R/r$，再换单位进入新切线的 $H\le R$。原横动量 $k$ 在新单位为 $k'=rk$。两个场的总倍率为 $g_X(r)^2\le C r^{-2\beta}$。该换元同时适用于中心化部分，按[壳换元 (3)](../stress/separated.md)及实时间重建的同一正单位换元即可。用 $\psi(k'/r)$ 切横动量，按 $|k'|\le r$ 及 $|k'|\asymp2^j r$ 的各段用 (2)，$2^j r>1$ 时可用普通多项式上盖，快速衰减支付求和。这证 (5)。只需 $\psi$ 的固定有限阶衰减。

若 $|x|=l\le1$ 且 $\epsilon\le l^2$，还可固定用倍率 $l$ 并用同一个纵向推进。归一后的相对横坐标为 $\pm1$，两端 $v$ 分量的改变量至多 $\epsilon/l^2$。整条路径仍在固定严格类空紧集，所以用紧能带上的导数上盖，不必再取 (2)，得到
$$
    \|\mathbf1_{H\le R}(\Psi_{\epsilon,\ell,x}
                         -\Psi_{0,\ell,x})\|
                  \le C(1+R)^m\epsilon\,l^{-2-2\beta}.             \tag{6}
$$
若 $l\ge1$，右边改为 $C(1+R)^m\epsilon$。

## 与半光线配对

在[通量稿](flux.md)上用一般的紧支切口测试取代 $w''$。这里 $F$ 离两个横窗均有正距，故统一把阶跃梯度放在固定的 $[\delta,2\delta]$，$\delta>0$ 足够小。理由是测试支撑上 $\tau,\ell-\tau$ 有共同上界，横距支付过渡带的严格类空条件，见[光向阻尼稿末段](damping.md#与真实阶跃的衔接)。对固定 $\epsilon>0$ 两点严格类空，包括 $y=z$，故原通量及去磁测试的论证照旧。先用 $u(\tau)$ 表切口窗，所得[通量稿 (3)](flux.md)相应波为
$$
       i b\,\overline{\widehat u(a)}
                   \widehat F(k)h_0(\delta b)\mathscr R(k)c .
$$
$h_0$ 为阶跃梯度的变换。此波仍在通常能量的任意次幂域。用 $db\,dk\,d\rho_j(M)/b$ 检验，$H\le R$ 时 $b\le C R,|k|,M\le C R$，振幅中的 $b$ 支付零端，$\rho_j([0,T])\le C T$ 给有限次多项式上盖。高能处用两光向的快速衰减即可。

再对共同横坐标 $y$ 测试，这在磁对一侧给 $\psi(k)$，故由 (5) 对 $x$ 的上盖是 $C r^{1/2-2\beta}\le C |x|^{1/2-2\beta}$。对一般 $W$，可先把它在 $\tau,y$ 作紧支张量展开。也可同时作两个 Fourier 变换。任意固定的波能量幂及所需横向衰减只花 $W$ 的固定有限阶半范数，$\ell,x$ 限于共同紧集，故按二幂能带求和后上盖为 $C p_m(W)$ 乘同一幂。于 $x\ne0$ 可用 (6) 取边界，得首行等式及小带上盖。

最后在 $|x|\le h$ 用小带上盖，在余下范围积分 (6)。代价至多
$$
        C p_m(W)\big(h^{3/2-2\beta}+\epsilon h^{-1-2\beta}\big).
$$
取 $h=\epsilon^{2/5}$ 即得 (1) 的速度。这里没有用对立两楔上矩阵元的符号。
