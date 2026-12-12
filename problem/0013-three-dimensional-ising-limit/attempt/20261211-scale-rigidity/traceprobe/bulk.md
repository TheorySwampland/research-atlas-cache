# 以体应力迹表示单腿速度

用[二次强磁标记](aperture.md)、[单腿速度](velocity.md)及其候选输入，另用 [03 一次接触 (4)–(7)](../../20261211-ising-c4-03-even-channel/plane/raw.md)、[03 压缩引理 (2)–(5)](../../20261211-ising-c4-03-even-channel/plane/strong.md) 与 [05 单点势 (1)–(4)](../../20261211-ising-c4-05/energy/potential.md) 的守恒思路。后稿的 $v_z$ 是按**平方标记**的单点能量 Hilbert 空间取值。本页改在原面二次空间使用**一次标记**与水平积分，故须重新证明下列等式。以下 $M_1$ 为 [03 两端稿](../../20261211-ising-c4-03-even-channel/plane/chain.md) 的动参考单位。

## 结论

$X$ 是任意实际归一磁切线，$f$ 为光滑紧支实面窗。固定一枚非负非零的同类窗 $\phi$，对关于面窗线性的二次随机分布 $U$，置
$$
 \ell_X(U)=\frac{E[\xi(\phi)U(\phi)]}{E[\xi(\phi)^2]},\qquad
       \mathcal P_X U= U-\ell_X(U)\xi .
$$
这是对整份分布减去一个共同的磁倍数。记 $\lambda_X=\ell_X(V)$，即 $E[\xi(\phi_s)^2]$ 在 $s=1$ 的负半对数斜率，$\phi_s(y)=s^{-2}\phi(y/s)$，由[磁速度 (3)](velocity.md)给出。以 $q_y(z)=|z-y|^2/2$，$t,s>0$，定义
$$
 \begin{split}
    W_t(f)&=-2\int f(y)D_y T(q_y,t)\, M_1(dy),\\
    C_s(f)&=-2s^2\int f(y)D_y
                    \left[\int\Theta(z,s)\,d^2z\right] M_1(dy) .
 \end{split}
$$
方括号及二次权在此只指对分离壳先作水平截断，作用于单腿并按 $y$ 积分后取二次极限。则有
$$
 \boxed{\begin{aligned}
   W_t(f)&=\int_t^\infty(1-t/s)\,C_s(f)\,\frac{ds}s,\\
   W_t(f)&=V(f)-q_X(t)\xi(f)+O_f(t^\epsilon)
                                   &&(t\downarrow0),\\
   V(f)-\lambda_X\xi(f)&=\int_0^\infty
                  (\mathcal P_X C_s)(f)\,\frac{ds}s .
 \end{aligned}}                                                     \tag{1}
$$
这里 $\epsilon>0$，第二行在二次范数成立，$q_X(t)$ 为 [03 接触稿 (2)](../../20261211-ising-c4-03-even-channel/plane/exchange.md) 的系数。第一、三行均为二次范数绝对可积的向量积分。第二行不要求 $q_X(t)$ 有极限。

假定点 $\Theta(z,s)$ 在其半径为 $s/8$ 的小壳处可用上确界 $C s^{-3} a_X(s)$ 的翻号偶代表，$a_X(s)$ 有统一上界。总能取 $a_X=1$。在 [05 平衡稿 (3)–(4)](../../20261211-ising-c4-05/energy/balance.md) 的额外前提下，还可取 $a_X(s)=D(\sigma_{\log s}X)$，其中 $D(X)$ 为从 [07 全轨道稿 (3)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md) 得到的磁矩增量加权和。则某个 $\gamma>0$ 下
$$
 \boxed{\qquad
    \|(\mathcal P_X C_s)(f)\|_2\le C_f\,a_X(s)
           \begin{cases} s^\gamma,&0<s\le1,\\s^{-1/2},&s\ge1 .
           \end{cases}
 \qquad}                                                          \tag{2}
$$
特别在后一前提下，选定足够慢的指数权，得到
$$
         \boxed{\quad \|V(f)-\lambda_X\xi(f)\|_2\le C_f D(X).\quad}   \tag{3}
$$
在 07 的非定常不变测度下，右侧为可积上盖，即使该测度的总质量无穷。对任意给定的 $f$，上盖还能在固定的支撑紧片及有限阶光滑范数下统一。

## 体迹单腿的绝对计费

令 $r$ 表 $\max(|z-y|_\infty,s)$ 的二幂档，第一档按 $s$，其余 $r\asymp |z-y|_\infty\gtrsim s$。只取同一平移形状的分割，各首档可收进固定倍范围。在 $C_s$ 的 $r$ 档把 $D_y$ 与 $M_1$ 先换成
$$
             d_1(h)\Gamma_\xi(A_h^y,\cdot)\,d^2y,
                             \qquad h\ll s .
$$
固定 $r,s$ 时该替换在 $h\downarrow0$ 后给相同的二次极限，按[磁标记 (6)](aperture.md)、[03 曲线 (1)–(2)](../../20261211-ising-c4-03-even-channel/curve.md) 和固定高度有界壳。在第一档用竖直间隙，核在固定片的 Hölder 上盖由 [05 单梯度 (2)](../../20261211-ising-c4-05/energy/rank.md) 得到。对水平积分可先对每个 $z$ 取极限，再用固定几何下的一致二次上盖。

给定整面，把 $A_h^y$ 投到 $y$ 处宽 $c r$ 的侧顶壁，按[磁标记稿](aperture.md) 取近端振幅 $U_y$，至多为 $C\Gamma_\xi(A_h^y,A_r^y)$。当 $r\gg s$，把应力迹壳也先投到 $z$ 处宽 $c r$ 的侧顶壁，再减去底面常数，所留上界为
$$
              C a_X(s) s^{-3}(s/r)^p .
$$
用 [05 远面投影](../../20261211-ising-c4-05/energy/profile.md) 中的共同实场赔率与严格自由壁臂，$1<p<3/2$。当 $r\asymp s$，同式直接用原来的壳代表。于是整个 $r$ 档的绝对上界为
$$
           C a_X(s)(s/r)^{p-1}
               \int |f(y)|\,r d_1(h)U_y\,d^2y .                    \tag{4}
$$
给出覆盖全部端点的大面片后，若其外缘与各端点相距至少 $v\gg r$，二次投影误差可用 (4) 的二次范数多乘 $C(r/v)^p$。确实把远处记录填成确定图样，两端局部投影均未变，两壁或壁与清洁壳的联合律相对变化 $O((r/v)^p)$，见[两项估计 (4) 后](approach.md)。只在原格作振幅及填表比较，以固定 $h,s,r$ 的真实条件协方差、片迹投影传递二次界。

由[固定片预测 (4) 的两磁端计算](local.md#一层误差)，$f$ 若为支在宽 $l$ 片内、$|f|\le C l^{-2}$ 的窗，(4) 内积分二次范数至多
$$
        C \begin{cases}
              g(r),& r\le l,\\
              (l/r)^{1/2}g(l),& r\ge l .
          \end{cases}                                              \tag{5}
$$
第一档 $r\asymp s$ 所需端点面积也是 $O(r^2)$，没有额外的对角项。对 $l=1$，(4)–(5) 给 $r\to\infty$ 可和的上盖，$s\ge1$ 时得到 $C_f a_X(s)s^{-1/2}$，即 (2) 第二档。$s\le1$ 时下面再消去小环带的一项。

## 小环带的磁倍数

对 $r\le1$，以 $\psi$ 为固定小片中的光滑概率窗，按[单磁图收敛 (5)](contact.md) 的连续分割写 $y=u+r x$；位置分割的密度为 $r^{-2}\psi((y-u)/r)d^2u$。先将 $f(u+rx)$ 换成 $f(u)$，由 (4)–(5) 及 $g(r)\lesssim r^{-\beta}$，二次费用至多 $C_f a_X(s)(s/r)^{p-1}r^{1-\beta}$。提掉 $a_X(s)(s/r)^{p-1}$ 后，留下的是 $f(u)$ 乘随 $u$ 平移的奇函数，其二次范数至多 $Cg(r)$，给出半宽 $v\ge r$ 的面片后残差至多 $C g(r)(r/v)^p$。由 [03 压缩 (2)–(5)](../../20261211-ising-c4-03-even-channel/plane/strong.md)，位置积分是一个有界系数乘 $\xi(f)$ 加 $O_f(r^\eta)$。取其证明中的同一标定远窗，系数不依赖 $f$。若前面提出的因子为零则整项消失。

于是该档经 $\mathcal P_X$ 后，范数至多 $C_f a_X(s)(s/r)^{p-1} r^{\eta'}$，可取 $0<\eta'\le \min(\eta,1-\beta)$。这里 $\|\xi(f)\|_2$ 一致有界、$E[\xi(\phi)^2]$ 有一致正下盖。$r>1$ 则由 (4)–(5) 的可和界。求全部二幂和可取 $0<\gamma<\min(\eta',p-1)$，得 (2)。不作 $\mathcal P_X$ 时还得 $\|C_s(f)\|_2\le C_f a_X(s)$ 于小 $s$。

## 二次法向权及其导数

先处理 $W_t$ 的水平远尾。按 $r\asymp |z-y|\gg t$ 的二幂环取权 $q_y\chi(|z-y|/r)$，$t$ 是应力高度。用 (4)–(5) 同一近端振幅，但应力端改用[磁标记 (4)–(5)](aperture.md)的带权偶块与守恒。对支在宽 $l$ 片内的上述 $f$，该档 $W_{t,r}(f)$ 满足
$$
 \begin{aligned}
 \|W_{t,r}(f)\|_2&\le C N(r,l),\\
 \|W_{t,r}(f)-V_r(f)\|_2
                            &\le C(t/r)^\kappa N(r,l),
 \end{aligned}                                                      \tag{6}
$$
其中 $N(r,l)$ 为 (5) 的两档表达式，$V_r$ 为[固定片预测稿 (3)](local.md)所取的速度分档。两者在补外表时仍可多乘 $C(r/v)^p$。核对第二行：从 $t$ 到零以 $\partial_a q$ 的单层协方差作导数积分，对近处两枚磁端保留外权 $U_y U_{y'}$，再按[预测单腿 (6)](prediction.md) 的固定填表比较求导数的投影误差。$l>r$ 时逐个小片用同一上盖后直接求和。正高度 $t\asymp r$ 还允许把 $|z-y|\lesssim t$ 的权并为一项，首行及投影界由有界壳取得。

因此 $W_t$ 在每个 $t>0$ 有二次极限，$t\to\infty$ 时为 $O_f(t^{-1/2})$。对一般截断，取一枚在零点附近为一的光滑径向 $\chi_0$，把 $q_y$ 乘 $\chi_0((z-y)/R)$。以 $T_{33}$ 的两次守恒对 $W_t$ 在高度上求二阶导数。水平二阶导在 $q_y$ 本体给 $\sum_a T_{aa}=\Theta-T_{33}$；余项只在距离 $\asymp R$ 的环且权一致有界。固定 $t$ 的紧区间时，对这些项和 $\Theta,T_{33}$ 的尾部可直接用 (4)–(5) 的绝对估计，$a_X=1$，令 $R\to\infty$。该绝对尾正在此处只配有界权。其余常权 $T_{33}$ 项在真空恰为零：先取 $h\ll t$，在 $\Gamma_\xi(A_h^y,\cdot)$ 中用[共同代数 (8) 的仿射消去](common.md)，该常权积分为零。固定 $t$ 及任意 $h$ 足够小，刚述尾界在 $d_1(h)$ 的磁端水平积分后仍一致，故可以交换两极限。于是
$$
                   W_t''(f)=C_t(f)/t^2                            \tag{7}
$$
按二次空间值分布成立。有限截断时可先在每个紧高度区间用固定 $h$，对应力点作分离配对的守恒微分，再按固定几何的二次有界性送 $h$ 到零。上述各积分在紧高度区间连续，因可用同一批有界壳及其位置导数。按 (2) 的大高度绝对界，(1) 首行右边趋于零且有同一二阶导数，仿射差只能为零。

## 接触系数

在 $W_t$ 取 $r\ge Kt$ 的各档和剩下一枚宽 $O(t)$ 的近区。由 (6) 第二行，$r\le1$ 时对差 $W_{t,r}-V_r$ 的每档都可再用前述小环带磁压缩，得到一个共同磁倍数和代价 $C_f(t/r)^\kappa r^{\eta'}$。近区的 $W_t$ 同样处理，代价 $C_f t^{\eta'}$。近区原有速度用[速度 (6)](velocity.md)直接给 $C_f t^{1-\beta}$。$r>1$ 的差按 (6) 与 $r^{-1/2}$ 上盖。由此
$$
             W_t(f)=V(f)+a(t)\xi(f)+O_f(t^\epsilon)
$$
某个 $\epsilon>0$，$a(t)$ 统一有界。给出与 03 标定的核对，亦可仅对 $\mathcal P_X$ 取极限而省去此步。

取另一枚非负非零的光滑紧支窗 $\psi$ 与 $\phi$ 分离。按 [03 一次接触 (4)–(7)](../../20261211-ising-c4-03-even-channel/plane/raw.md) 的证明，对 $W_t(\phi)$ 与 $\xi(\psi)$ 配对，取半径 $r_0=t^\theta$ 的近端径向截断。此处 $\xi(\psi)$ 自身已离 $y$ 有固定间隔，不需要该稿的变动孔乘子。故其 (6) 中的 $\delta$ 可取固定小常数；乘二次权作积分后余项至多 $C r_0^\eta$。两枚对角系数在 (7) 中各给 $q_X(t)/2$，另付 $O(t/r_0)$。合计按 $W_t$ 的负号，近端配对为
$$
     -q_X(t) E[\xi(\phi)\xi(\psi)]+O(r_0^\eta+t/r_0).
$$
相同截断下 $V$ 的近端配对正好为零，按[磁速度 (5)](velocity.md)。余下大于 $r_0$ 的各档差按 (6) 合计至多 $C t^\kappa r_0^{-\kappa-\beta}$，取 $\theta>0$ 充分小即有正幂。因 $E[\xi(\phi)\xi(\psi)]$ 有一致正下盖，$a(t)=-q_X(t)+O(t^\epsilon)$。这就证明 (1) 第二行。下游只用 (1) 第三行时，无需 $q_X(t)$ 的识别。

由 (2) 对 (1) 首行施加 $\mathcal P_X$，送 $t\downarrow0$ 即得第三行。在 05 平衡稿的振幅假设下，$a_X(s)\le C\max(s^\zeta,s^{-\zeta})D(X)$，$\zeta>0$ 可取小于 $\min(\gamma,1/2)$，故 (3) 成立。
