# 全方向抛物线荷的共同有界谱向量稠密

固定任一实际磁切线，在真实 Hilbert 空间 $\mathcal H$ 上工作，$D_s$ 为时间零、空间中心零、半径 $s$ 的增广开盘。用 t16x [实时间能量 (1)–(4)][energy]与[楔和菱形 (1)–(5)][wedge]，02 [单侧抛物线 (1)、(3)][cap]所用的 08 [截锥代数 (1)][profile]、[逐条二阶矩 (1)][moment]及其上游候选输入。以下不假设两份荷对易，不用小盘生成元本身有强预解极限，也不用逆微分域或角谱极限的取等。

## 结论

$n$ 取圆周上任一水平单位向量。令 $Q_{n,+}$ 为 02 [单侧抛物线荷][cap]绕水平旋转至该轴的算子，$Q_{n,-}=\mathsf T Q_{n,+}\mathsf T$，$\mathsf T$ 是时间反射。两者均非负。对 $\lambda>0$ 记
$$
     \mathcal B_\lambda=
        \bigcap_{n,\pm}
            {\bf1}_{[0,\lambda]}(Q_{n,\pm})\mathcal H,
            \qquad P_\lambda=\operatorname{Proj}_{\mathcal B_\lambda}.
$$
则
$$
    \boxed{\quad
       \overline{\bigcup_{\lambda>0}\mathcal B_\lambda}=\mathcal H .
       \quad}                                                       \tag{1}
$$
更具体地，令 $\psi_t=\Psi(it)$ 为时间轴热磁点，$K$ 为磁二点，则
$$
   \boxed{\quad
       \|(1-P_\lambda)\psi_t\|^2
             \le C K(t)(1+\lambda/t)^{2\beta-1}e^{-2\lambda/t}
                                        \qquad(t,\lambda>0).
         \quad}                                                     \tag{2}
$$
$C$ 对实际切线一致。对下述稠密的多磁波也有指数上盖。$\mathcal B_\lambda$ 是闭空间的交，不要求各投影的乘积为此投影。

[06 双截锥交][intersection]和[条带稿][hardy]、t16w [半轴平移][shift]、[中心][center]和[插值][pair]给出固定曲率下的图交或 Bessel 插值。12 [邻向指数图][rotate]及 06 [复推进][complex]有邻近方向的共同正指数。12 [高角动量强插值][lift]讨论趋于同向的两族。这里用**缩到同一点**的盘，预解权随盘半径按指数变化，直接得到全圆周在同一个 $\lambda$ 以内的谱支撑。所需包含只用到由盘至每一侧截锥，并未把图交与极限交换。

## 变动图权

置
$$
            A_s=\frac{s}{\pi}\log\Delta_{D_s},
            \qquad R_{s,\lambda}=
                  (1+e^{-\pi\lambda/s}\Delta_{D_s})^{-1}.
$$
每份 $R_{s,\lambda}$ 都是正收缩。对固定 $\lambda$ 和任意 $s\downarrow0$ 的弱算子聚点 $R_\lambda$，
$$
                   \boxed{\quad 0\le R_\lambda\le P_\lambda .\quad} \tag{3}
$$
确实在 $u=t-x,v=t+x$ 的光坐标取 $W=\{u<0<v\}$，$B=-\log\Delta_W/(2\pi)$。$c=1/(2s)$ 时，底盘以 $s e_1$ 为心、半径 $s$ 的菱形含在
$$
           C_c=\{-1/c<u<0,\ (1+cu)v>cy^2\}
$$
内。故把 $C_c$ 水平平移 $-s e_1$ 后得到包含 $D_s$ 的区域 $C'_s$。由 Tomita 图包含，对任意 $a>0$，
$$
             (1+a\Delta_{D_s})^{-1}\le (1+a\Delta_{C'_s})^{-1}.
$$
对 $C_c$，由[仿射群关系][cap]
$$
  \exp\left(it\,\tfrac{s}{\pi}\log\Delta_{C_c}\right)
         =\exp\!\big(ic(1-e^{-2st})Q_{e_1,+}\big)\,e^{-2istB}
                       \longrightarrow e^{it Q_{e_1,+}}
$$
强收敛。搬到 $C'_s$ 多出的两次小平移不改变此极限。旋转和时间反射给其余 $Q_{n,\pm}$。于是每条固定方向与符号，截锥对应的缩放生成元强预解收敛到该荷。

取 $a=e^{-\pi\lambda/s}$。对每个 $\epsilon>0$，标量函数 $1/(1+e^{\pi(x-\lambda)/s})$ 有上盖
$$
            {\bf1}_{x\le\lambda+\epsilon}+ e^{-\pi\epsilon/s}.
$$
由固定向量上的谱概率弱收敛和闭集上极限，任一 $R_\lambda$ 都至多为 $\mathbf1_{[0,\lambda+\epsilon]}(Q_{n,\pm})$。送 $\epsilon\downarrow0$，正算子被每个投影上盖便被交的投影上盖。这里先固定同一个弱极限，再对任意方向用必要条件，无须为不可数多方向选择不同子列。得 (3)。

由此每个 $v\in\mathcal H$、任意 $0<\delta<\lambda$ 有
$$
     \|(1-P_\lambda)v\|^2
        \le\liminf_{s\downarrow0}
               \|{\bf1}_{\{A_s>\lambda-\delta\}}v\|^2 .            \tag{4}
$$
确实 $1-R_{s,\lambda}$ 在 $A_s\le\lambda-\delta$ 上至多为 $e^{-\pi\delta/s}$，沿右端下极限列再取弱极限即得。对 $\psi_t$ 先令 $s<t$，以 $s$ 作长度单位，在[另一端模谱 (1)](arc.md)中取 $T=t/s$、$u=(\lambda-\delta)/(2s)$。乘回 $K(s)$，(4) 右边至多
$$
          C K(t)(1+\lambda/t)^{2\beta-1} e^{-2(\lambda-\delta)/t}.
$$
送 $\delta\downarrow0$ 即得 (2)。

## 多磁管内波

以下给出 (1) 所需的全空间谱紧性。令 $\mathfrak X(x_1,\ldots,x_m)$ 是实时间磁多项式的真空向量值分布，场按从左到右排列。在各相邻差坐标 $r_1=x_1$、$r_j=x_j-x_{j-1}$ 中 Fourier 支撑在闭正能锥的积。该分布温和，管内由正能平移延拓，见[实时间稿 (3)–(4)][energy]和[楔稿的半圈证明][wedge]。取固定实光滑紧支时空测试 $f_j$，支撑充分小，使任取 $x_j\in\operatorname{supp} f_j$ 均有所有 $r_j$ 严格未来类时。对 $\Im w>0$ 定义
$$
      F(w)=\int\mathfrak X(w x_1,\ldots,w x_m)
                         \prod_j f_j(x_j)\,d^3 x_j .
$$
令 $T>\max_{j,x_j} (|x_j^0|+|\mathbf x_j|)$。则
$$
                 \|(1-P_\lambda)F(i)\|\le C_{f_1,\ldots,f_m,T}
                                                   e^{-\lambda/T}. \tag{5}
$$

先核对有界全纯化。$F(w)$ 在闭上半平面去掉原点后有连续边值，且
$$
                \|F(w)\|\le C(|w|+|w|^{-1})^N .
$$
确实把测试按差坐标换成光滑密度 $f(r)$。Fourier 端需将温和分布作用在
$$
      \int f(r)\exp\big(i w\sum_j p_j\cdot r_j\big)\,dr .
$$
在谱支撑的固定小角邻域，若 $|p|\ne0$，相位中实数和至少为 $c_f|p|$，由严格未来类时和紧性。故有指数阻尼，任意次数分部积分另付 $(|w||p|)^{-1}$；频率微分只多项式付 $|w|$。用角截断并在 $|p|\le (1+|w|)^{-1}$ 内保留全方向，过渡区各阶导数仍只付多项式代价，该光滑延拓在谱支撑邻域恒与原式相同。应用向量值温和界即得断言。固定 $w$ 的邻域可用共同截断，给全纯性和边值。取整数 $M>N$，以 $h(w)=w^M/(w+i)^{2M}$ 乘 $F$，所得向量有界全纯，原点边值取零。

对实 $w\ne0,\ |w|<s/T$，$F(w)$ 是各窗按 $w$ 实缩放的场积真空波，属于 $D_s$ 的 Tomita 图域。其 $S_{D_s}$ 像为顺序反转的场积真空波。在此只须对每个固定 $w$ 验证。时空实窗场在共同的全物理能量幂域上本质自伴、保持该域并从属于相应局域代数，有限积与反向积对真空均有定义。对盘对易侧任意有界算子，移过各场得 Tomita 伴随图的配对，故为图中的一对。具体对 $B'\in\mathcal M(D_s)'$，记场积为 $A$、反向积为 $A^\dagger$，则 $\langle A^\dagger\Omega,B'\Omega\rangle=\langle B'^*\Omega,A\Omega\rangle$，可由对易侧图核取闭包。按实时间温和性，反向积也有上面的实轴多项式界，可同时放大 $M$。因此
$$
           \sup_{|w|<s/T,\ w\ {\rm real}}
                   \|\Delta_{D_s}^{1/2}h(w) F(w)\|\le C_f
$$
与 $s$ 无关。零点处按零向量。

将全纯向量 $h(w)F(w)$ 投到 $A_s>\lambda-\delta$。在实段 $|w|<s/T$ 上范数至多 $C_f e^{-\pi(\lambda-\delta)/(2s)}$，其余实轴至多 $C_f$。该段对 $i$ 的调和测度是 $2\arctan(s/T)/\pi$。两常数定理给
$$
        \|{\bf1}_{\{A_s>\lambda-\delta\}} F(i)\|
              \le C'_f\exp\big(-(\lambda-\delta)\arctan(s/T)/s\big).
$$
用 (4) 再送 $\delta\downarrow0$ 即为 (5)。

这些 $F(i)$ 连同真空的张成稠密。若一份物理向量消去所有这类乘积测试，则其与每个管内点波的配对在 $x_j$ 全纯坐标的纯虚开片为零。多变量唯一性及分布边值给与全部实时间磁多项式真空波配对为零，由[实时间稿的稠密性][energy]即得。真空对每份荷均为零模。联用 (5) 得 (1)。

## 尚未使用的等号

$\lambda\mapsto P_\lambda$ 递增、从右强连续，由 (1) 得唯一非负自伴算子 $P$，以 $P_\lambda$ 为其谱族。在**谱投影序**下 $P$ 是全部 $Q_{n,\pm}$ 的最小上盖。即若某非负自伴算子的每个下谱投影均至多为每份荷的相应下谱投影，则也至多为 $P_\lambda$。由 (2)，
$$
          \psi_t\in\operatorname{Dom}e^{a P}
                            \qquad(0<a<1/t).
$$
未得 $\mathcal B_\lambda$ 在各荷的作用下不变，也未得弱极限 $R_\lambda=P_\lambda$。即使在各荷已经可交换的抽象模型，谱序最小上盖一般取点态最大值，不能直接换成两份相反方向荷的和。

[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[cap]: ../../20261211-ising-c4-02-entropy/isolate/cap.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[moment]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[intersection]: ../../20261211-c4-06-exterior-response/disk/intersection.md
[hardy]: ../../20261211-c4-06-exterior-response/disk/hardy.md
[shift]: ../../20261211-conformal-locality/disk/shift.md
[center]: ../../20261211-conformal-locality/disk/center.md
[pair]: ../../20261211-conformal-locality/disk/pair.md
[rotate]: ../../20261212-ising-12-scale-flow/cone/rotation.md
[complex]: ../../20261211-c4-06-exterior-response/disk/rotation.md
[lift]: ../../20261212-ising-12-scale-flow/lift.md
