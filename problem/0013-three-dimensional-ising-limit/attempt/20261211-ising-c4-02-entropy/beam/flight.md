# 把远光荷的切口加宽到横距的平方

Lacia，ising-max-02。题定实际切线。采用[偶部光轴 (1) 及单轴式](even.md)、[球面系数 (3)](quadrupole.md)、08 [抛物线的适配标架][axis]、[光面通量 (1)][flux]及 t16w [通量证明 (3)][norm]（后两稿 Git blob 363d7544ad5b、fd9af4f89b6f），逐条版本用[有限轨道窗](../balance/ward.md)。保持其候选前提。取 $2du\,dv-dy^2$，动量相位 $au+bv-ky$，$2ab=m^2+k^2$。在 $a$ 适配标架使用 $da/(4\pi a),dk/(2\pi)$。下文 $U=J_t1+J_\ell1/2$ 取 $T_{uu}\Omega=a^2 U$ 的规范。

## 结论

令 $A,C$ 为紧含于相反两楔的实自伴局域元，满足 08 通量 (1) 的平滑条件，亦可为该式允许的实应力窗。取 $A$ 在 $u<\tau,v>0$，$C$ 在 $u>\tau,v<0$，$\tau$ 取开区间 $I$。两者均在固定有界菱形内。记 $H^{(\tau)}_g=e^{i\tau a}H_g e^{-i\tau a}$。$D=CA$ 的偶部读 $a$ 轴的首项 $f_D(a)$，常数项指真空时先去掉，$B_D$ 取两腿普通范数的最大值。由于两者类空，可以取共轭对称的带号系数。存在唯一实紧支分布 $B_D^{(2)}$，使
$$
          f_D(a)=-a^2\int e^{ia\tau} B_D^{(2)}(\tau)\,d\tau .
                                                                    \tag{1}
$$
它的支撑在 $D$ 的 $u$ 定位段，取包含两份支撑的段即可。由偶部光轴稿单轴式及紧支，$f_D$ 在零附近的导数按 $C_j B_D$ 控制。球面系数稿给头两阶为零，故逆 Fourier 核可作两次紧支原函数。其存在性不要求真空点源本身是普通向量。

取 $g\in C_c^\infty(\mathbb R^\times), h\in C_c^\infty(I)$ 实，$g_R(y)=g(y/R)$，令
$$
          a_R(g)=\int g_R(y)k_X(y)\,dy,\qquad
          k_X(y)=\int_0^\infty m^3 e^{-m|y|}d\rho_{2,X}(m).
$$
则统一某 $\eta>0$ 下有
$$
  \boxed{\quad
     \int h(\tau)\langle C\Omega,H^{(\tau)}_{g_R}A\Omega\rangle d\tau
       = i\, a_R(g)\,\langle B_D^{(2)},h\rangle
                        +O_{g,h}(B_D R^{-3-\eta}).
  \quad}                                                            \tag{2}
$$
除固定几何外，常数只收测试的固定有限阶半范数，误差不读 $D$ 的代数范数。特别 $g\ge0$ 非零时 $a_R(g)\asymp_g R^{-3}$。下文只需通量式适用，含两腿与通量配对同时有界逼近的版本。此处两槽在**相反楔**，不由 (2) 推出一般态的射线尾正定。

## 长切口

固定实光滑偶概率核 $\gamma$ 支在 $(-1,1)$，$\gamma_L(v)=L^{-1}\gamma(v/L)$。取由零到一、导数为 $\gamma_L$ 的阶跃。若 $L=c R^2$，$c>0$ 充分小只依赖几何和 $g$ 的支撑离零距离，$R$ 充分大，则在 $u=\tau,\ y\in\operatorname{supp}g_R,\ |v|\le L$ 与两份定位盒均类空。这是因为 $|u-u'|\le C$，$|y-y'|\ge c_1 R$。所以可把 08 原小阶跃换成这份长阶跃，差是紧支测试，对 $CA$ 的真空对易子严格为零。允许先按 $\tau$ 积分。按通量证明 (3)，此时左边恰为
$$
       \mathcal I(V_L,D\Omega)=
                \langle V_L,D\Omega\rangle-\langle D\Omega,V_L\rangle ,
       \qquad
       V_L=i b\,\widehat\gamma(L b)\overline{\widehat h(a)}
                          \widehat g_R(k)\,\mathscr R(k) U .         \tag{3}
$$
$h$ 用负号 Fourier 变换。$a$ 近零不必先令 $h$ 有消矩，见下列求和。$\mathscr R(k)$ 把 $b$ 标架换到 $a$ 标架，故 $T_{vv}$ 的 $b^2$ 经阶跃只余 $ib$。真空不贡献。

## 两个动量的求和

按 $a\asymp s,\ R^2 b\asymp t$ 切全部正二幂带，$s,t$ 可任意小。带中 $m,|k|\le l=C\sqrt{st}/R$。由 $\rho_i([0,l])\le C l$ 和 $\|\widehat g_R\|_\infty\le C R$，
$$
      \|V_L\|_{s,t}
           \le C_N R^{-2}\sqrt s\, t^{3/2}
                                  (1+s)^{-N}(1+t)^{-N}.
$$
这里先按 $k$ 付长度 $2l$，再按内部质量付 $Cl$，二次范数开根后只付 $Cl$。由偶部光轴单轴式，
$$
       \|D\Omega-f_D(a)U\|_{s,t}
               \le C B_D ((1+s)/s)^{1/2} l^{1+\eta}.              \tag{4}
$$
当 $l\le1$ 直接取 $m,|k|\le l$ 的较宽带；$l>1$ 时由原始范数和 $\|f_D\|_{L^2(da/(1+a))}$ 上盖。两式相乘后在小 $s,t$ 端仍有严格正幂，在大端按固定充分大 $N$ 求和，得
$$
         \mathcal I(V_L,D\Omega)
             =\mathcal I(V_L,f_D U)+O_{g,h}(B_D R^{-3-\eta}).       \tag{5}
$$
这一步在任一单条轴完成。若只取固定能量上端以内的软极限，尚不足以在 (4) 的两端交换求和。

## 用原线上的应力计算首项

$f_D U$ 是 $-B_D^{(2)}$ 涂抹的 $T_{uu}(u,0,0)$ 真空腿。该表述仅在配对中使用。对任意 $0<\epsilon<L$ 有
$$
                    \mathcal I(V_L,f_D U)
                         =\mathcal I(V_\epsilon,f_D U).
$$
两阶跃之差给原线外的严格类空测试。可先在三坐标磨光该线上紧支分布，保持足够小的几何余量，由应力局域性得等式。配对的谱积分在每个固定阶跃宽度绝对收敛，$f_D(a)$ 有多项式上盖且零点有二阶零，故可撤磨光。也可用下述剪切多项式的 Pauli–Jordan 支撑。这里先换完真空腿才缩小阶跃。

$U$ 与 $\mathscr R(k)U$ 的同质量壳内积在剪切测度上有因子 $1-8k^2m^2/(k^2+m^2)^2$，在迹测度上有因子 $1/4$，见 t16w [换轴矩阵][turn]。乘上 $2ab=k^2+m^2$ 后，剪切因子为
$$
                  k^2-7m^2+\frac{8m^4}{k^2+m^2}.
$$
迹因子只是多项式。送 $\epsilon\downarrow0$，所有多项式项对 $g_R$ 都无贡献。下面说明这在质量无上端时亦成立。

写 $J=(a/\epsilon)^{1/2}$。对次数至多二的上述齐次多项式乘 $\widehat\gamma((k^2+m^2)/(2J^2))$ 先按质量积分。$J\le1$ 时所得关于 $k$ 的函数模至多 $C J^3$。$J\ge1$ 时四阶导数一致至多 $C/J$，由 $m\asymp J$ 的测度上盖和快降二幂求和。扣掉 $k=0$ 处前三阶 Taylor 多项式（包括三阶项）后，按 $|\widehat g_R|$ 积分即 $O_R(1/J)$。这种极限只需固定 $R$。有理项先用
$$
         \frac{m^4}{k^2+m^2}=m^2-k^2+\frac{k^4}{k^2+m^2}
$$
拆去多项式。余项质量绝对积分至多 $C|k|^3$，故可支配收敛。$a$ 的剩余权为 $\widehat h(a) f_D(a)/a^2$，绝对可积。这样可在离开原点的测试上直接用 $m^4/(k^2+m^2)$ 对应 $m^3 e^{-m|y|}/2$。

于是按 (3) 的外测度及内积右线性，得到
$$
       \lim_{\epsilon\downarrow0}\langle V_\epsilon,f_D U\rangle
            =-\frac{i}{2\pi} a_R(g)
                   \int_0^\infty \widehat h(a)\frac{f_D(a)}{a^2}\,da .
$$
减去共轭，负轴按实性补齐，由 (1) 得 (2)。

## 规范勘误

08 抛物线稿取 $T_{vv}\Omega=b^2 U$，故物理点源稿用 $(ib)^j w$ 表最高分量时，无迹应力对应 $w=-U$。f7b6f7a3 的偶部光轴、全动量稿有两处把同一个 $U$ 写成 $(ib)^2$ 的系数，及 57883de3 临界稿相应的减号，已按 $b^2$ 统一。取商是沿一条直线，原估计不变。剪切势、交叉核一直使用 $J_t^*U=1$ 的实际行坐标。此处的符号由 (3) 和 $da/(4\pi a)$ 固定。

[axis]: ../../20261211-ising-c4-08-even-spectrum/parabola.md
[flux]: ../../20261211-ising-c4-08-even-spectrum/ward/flux.md
[norm]: ../../20261211-conformal-locality/shellflux/flux.md
[turn]: ../../20261211-conformal-locality/shellflux/shift.md#换回正向适配标架
