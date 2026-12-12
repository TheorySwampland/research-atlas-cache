# 用虚推进定位双磁波的转动

沿用[双磁波 (1)–(3)](pair.md)、[端点支撑 (1)–(4)](profile.md)、[两轴换元 (1)](shift.md)、[双楔代表的初值](twin.md#未涂抹纵坐标)和[反向零旋转 (3)](turn.md#零旋转在双磁波上的作用)。依赖 02 的[有限轨道有界剖面 (1)](../../20261211-ising-c4-02-entropy/balance/ward.md)、08 的[楔模群 (1)](../../20261211-ising-c4-08-even-spectrum/parabola.md)和[有界剖面几何 (1)](../../20261211-ising-c4-08-even-spectrum/cut.md)。结论与 07 的[精确传播 (1)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)的零、一次转动相同。这里直接对每一枚实际切线作波包计算，无须先在一枚不变概率上给位置乘子证明 $J$ 的链式法则。

## 结论

用 $L=M^2+k^2=2ab,\ K=\sqrt L$，$Y=i\partial_k$。$\eta\in L^2(I\times J_0)$，其中 $I,J_0$ 为有限有正距横窗，$F$ 为 $\eta$ 的闭支撑。$Z_\eta$ 为两磁点同在 $u=v=0$ 的中心化波，$b$ 截面为 $\zeta_\eta$。本页取
$$
        J\zeta_\eta=\frac L2(\mathscr R-1)Y\zeta_\eta ,
$$
这里 $\mathscr R$ 是两轴换元。在正质量上这是静止自旋乘质量的弱作用，另见 07 的[换轴 (4)](../../20261211-ising-c4-07-radial-comparison/wave/endpoint.md#换轴与热截断)。若有零壳部分，仍直接按此式读。$V$ 取 $\zeta_\eta$ 或 $J\zeta_\eta$。在 $\mathcal H_*$ 的共同乘法谱上，记 $p(dx)$ 为概率，满足 $G_f=\int f(x)p(dx)$，$p(x)=Y$，$p(x^2)=Y^2+\Lambda^2$。设
$$
         d_F(p)^2=\min_{(y,z)\in F}
                 \int \min\{(x-y)^2,(x-z)^2\}\,p(dx) .
$$
对偶 Schwartz 函数 $\chi$，若其 Fourier 原像支在 $[-1,1]$，则
$$
           \boxed{\qquad
           \mathbf1_{\{d_F(p)>r\}}\,\chi(rK)V=0
                      \qquad (r>0).
           \qquad}                                                   \tag{1}
$$
此外对任意 $c>0$ 以及每个整数 $n\ge0$，
$$
      \boxed{\qquad
      \|\mathbf1_{\{d_F(p)>c\}} e^{-tL}V\|
                    \le C_{c,n}t^n\|\eta\|_2 ,
                      \qquad 0<t\le1.
      \qquad}                                                        \tag{2}
$$
两式都只对已磨光的普通波取锐谱投影。

## 转动是真实局域微分

设 $N$ 取 $v$ 不变的零旋转，$G=bY$ 取 $u$ 不变的零旋转。$B$ 为纵推生成元，$BZ_\eta=0$。在 $u=v=0$ 上
$$
       (bN-aG)Z_\eta\quad\text{的 }b\text{ 截面为}\quad
                                  J\zeta_\eta .                      \tag{3}
$$
由反轴插值，$N Z_\eta$ 的 $b$ 标架写成 $a\mathscr R Y\zeta_\eta$，而 $G Z_\eta=bY\zeta_\eta$。这里先用正紧纵带、紧质量及横动量带的弱式，再按[反向零旋转 (3)](turn.md#零旋转在双磁波上的作用)的负阶图上盖解读。取 $2\beta-1<s<1/2$，则
$$
   \|\zeta_\eta\|_{\mathcal H_*^{-s}}
     +\|Y\zeta_\eta\|_{\mathcal H_*^{-s}}
     +\|J\zeta_\eta\|_{\mathcal H_*^{-2-s}}\le C_s\|\eta\|_2.
                                                                    \tag{4}
$$
$Y$ 项由端点插值，$\mathscr R$ 与 $L$ 对易。(3) 是实系数的两份**二次**群微分，因 $bN=-(ib)(iN)$，$aG$ 同理。因此在 $\eta$ 实时，它可在保留严格开域余量的情况下由局部实向量作差商取得。这里需要的是实性和局域性，不需要 $J$ 在任一局域代数上的自同构。

具体令 $\lambda$ 实光滑，支在 $0<\tau_1<\tau<\tau_2$，令 $h$ 实光滑紧支于 $v>0$。把 (3) 或 $Z_\eta$ 同时平移到 $u=-\tau,v$，以 $\lambda(\tau)h(v)$ 积分。取有界非负光滑剖面 $g$ 满足
$$
                 2\tau_2 g(x)\le
                        \operatorname{dist}(x,I\cup J_0)^2 .
                                                                    \tag{5}
$$
则上述积分向量位于 $K(W_g)$。事实上在所用的两个横窗，
$v+(y-x)^2/(2\tau)>g(x)$ 对全部 $x$ 一致留有正余量，因而共同紧支上的两点均严格在 $W_g$ 内。对小的刚性变换、平移和共同等时近似单位仍然成立。未作微分时，按[剖面稿中局部实空间的论证](profile.md#缺口内的模位移)，原点横轴读数可用局部有界自伴真空向量逼近，再实平移、实涂抹。去掉共同等时近似单位时先用 $\mathcal E_{-s}$ 收敛，$(u,v)$ 平移涂抹从该负阶图有界进入普通空间。对小的零旋转差商亦然。具体由 (3) 前的 $N,G$ 各自的 $\mathcal E_{-1-s}$ 微分上盖和群的强连续性，可在此图作一次差商；可先对群光滑测试验证积分公式，再由该图内的强积分取回差商。另一次平移微分可移至涂抹核。故 (3) 的实差商极限为普通空间强极限，实空间闭性即给所述定位。任一固定 $h$ 只须自身有严格正下界，无须随下面的参数保持共同下界。

## 虚推进

由 $K(W_g)=e^{ibG_g}K(W)$，记 $h_+(b)=\int e^{ibv}h(v)\,dv$。则
$$
          \Phi(b)=h_+(b)e^{-ibG_g}
                    \int\lambda(\tau)e^{-i\tau L/(2b)}V\,d\tau
                          \ \in K(W) .                              \tag{6}
$$
$K(W)$ 的条件用于整个 $db/b$ 的物理波。令 $b=e^\xi$。在 $0<\Im \xi<\pi$，右端给出 $\mathcal H_*$ 值全纯函数，因 $-i/b$ 的实部为负。它在正实 $b$ 上的边值按 $\mathcal H_*$ 连续，局部可直接用 $\lambda$ 的多次分部及 (4)，在闭上半平面每次分部均可使用同一指数模上盖。

实轴上的 $\Phi$ 又属于 $\operatorname{Dom}e^{-\pi B}$，满足 $\|e^{-\pi B}\Phi\|=\|\Phi\|$，其中 $B=-i\partial_\xi$。对 $\xi$ 作一维 Fourier 变换及 Cauchy 不等式，得
$$
         \|\Phi(e^{x+i\alpha})\|_{\mathcal H_*}
                  \le C\,(\sin\alpha)^{-1/2}\|\Phi\|_{\mathscr H},
                           \qquad 0<\alpha<\pi .                    \tag{7}
$$
确切地，Fourier 反演的积分权在正频用 $e^{-\alpha p}$，负频用 $e^{(\pi-\alpha)p}$，两份的二次范数之和给上述上盖。由此延拓与 (6) 的显式延拓相同。可对每个固定内部测试作标量配对，两者的差在下边界的分布极限为零，下边界附近有局部多项式上盖。沿实区间先取原函数取得连续边值，减去常数后跨下边界延零，用 Morera 再求导即可。此处只用下边界的唯一性。

置 $b=iw$，$\Re w>0$。取非负光滑概率密度 $h_0$，紧支在 $(0,1/4)$，令 $h(v)=R h_0(Rv)$，$R=1+|w|$。有 $|h_+(iw)-1|\le e^{1/4}-1<1/2$。实轴上 $\|\Phi\|_{\mathscr H}$ 至多按 $R$ 多项式增长，因 (3) 所用的负阶物理图至多为 $\mathcal E_{-2-s}$，两方向平移涂抹提供 $\widehat\lambda(-a)h_+(b)$，且 $e^{-ibG_g}$ 是酉。代入 (7) 给
$$
   \left\| e^{wG_g}\int\lambda(\tau)e^{-\tau L/(2w)}V\,d\tau\right\|
                    \le C_\lambda(1+|w|+(\Re w)^{-1})^m\|\eta\|_2 .
                                                                    \tag{8}
$$
这里 $h$ 的支撑随 $w$ 改变，除去 $h_+(iw)$ 后的左侧不含 $h$。没有对未磨光的 $V$ 直接使用乘子 $e^{wG_g}$。

## 支撑反演

取 $\alpha>0$，在 $G_g\ge\alpha$ 中取单位向量 $u$。按 (8)，
$$
      A(w)=\int\lambda(\tau)
                  \langle u,e^{-\tau L/(2w)}V\rangle\,d\tau
$$
在右半平面的上盖为多项式乘 $e^{-\alpha\Re w}$。定义关于实变量 $x$ 的分布
$$
     T_\lambda(\varphi)
       =\int\lambda(\tau)\frac1{\sqrt{2\pi\tau}}
          \left\langle u,
             \int_{\mathbb R}\varphi\!\left(\frac{z^2}{2\tau}\right)
                          \cos(zK)\,dz\, V\right\rangle d\tau .
$$
实测试或复测试均可按右线性使用。先作 $z$ 的偶 Fourier 变换得到 Schwartz 乘子，故由 (4) 定义温和分布，支撑在 $x\ge0$。对 $\Re w>0$，其 Laplace 变换为 $w^{-1/2}A(w)$，由一维 Gaussian 积分给出。对任一支在 $x<\alpha$ 的紧支测试 $\varphi$，取 $\alpha_0<\alpha$ 大于该支撑上端。在 $w=R+iy$ 用 Fourier 反演，$e^{Rx}\varphi(x)$ 的变换连同任一固定多项式权的一次范数至多为 $C(1+R)^{m'}e^{\alpha_0 R}$，而 $w^{-1/2}A(w)$ 有上述额外的 $e^{-\alpha R}$。送 $R\to\infty$ 得 $T_\lambda(\varphi)=0$。

现在令 $\lambda$ 趋于任一 $\tau_0\in(\tau_1,\tau_2)$ 的近似单位。$T_\lambda(\varphi)$ 中的内层乘子在 $\tau_0$ 附近按 Schwartz 拓扑连续，故 $\tau=\tau_0$ 时仍有相同支撑。任一紧支光滑偶窗 $\beta(z)$ 可写成 $\varphi(z^2/(2\tau_0))$，支撑上端可任意接近 $\sup\{z^2/(2\tau_0):z\in\operatorname{supp}\beta\}$。确实在正半轴依此定义，零端由 $\beta$ 的偶 Taylor 展开得到全阶右导数，再向负轴作光滑延拓并截断即可。由 $u$ 任意，得到
$$
       \mathbf1_{\{G_g\ge\alpha\}}\chi(rK)V=0
                           \quad (r^2<2\tau_0\alpha) .
$$
取 $g=h_1^2/(2\tau_2)$，其中 $h_1$ 是任一有界光滑函数，$|h_1|\le\operatorname{dist}(\,\cdot\,,I\cup J_0)$。送 $\tau_0\uparrow\tau_2$，得 $\chi(rK)V$ 在 $G_{h_1^2}>r^2$ 上为零。

令 $|h_1|$ 逐点趋于到两横窗的距离，保持前述上盖。可用两横窗稍稍扩大后的距离，与大截断内的 $(n-|x|)_+$ 取小，再以支撑更小的非负近似单位卷积。对每个概率用 Fatou 不等式，即得距离平方平均至多 $r^2$。最后将 $\eta$ 在 $I\times J_0$ 上按直径 $\delta'$ 的小格分开，各份的支撑与 $F$ 相交。由距离在端点对最大范数中的 Lipschitz 界，每份输出均支在 $d_F(p)\le r+\delta'$。加和后送 $\delta'\downarrow0$ 得 (1)。

## 热时上盖

取 $\chi_0$ 为实偶紧支光滑窗，在 $[-c/2,c/2]$ 为一、支在 $[-3c/4,3c/4]$。将 $e^{-tK^2}$ 的余弦原像乘 $\chi_0$。由 (1) 此部分作用在 $V$ 上仍支在 $d_F\le c$。余下的 Gaussian 尾在各固定 Schwartz 半范数为 $O_{c,n}(t^n)$。由 (4) 即证 (2)。

特别地，若横窗 $I'$ 与两端横窗均有正距，取 $\lambda_0>0$ 充分小，有
$$
       \|\mathbf1_{\{Y\in I',\Lambda\le\lambda_0\}} e^{-tL}V\|
                   \le C_n t^n\|\eta\|_2 .
$$
因为 $\sqrt{\int (x-Y)^2p(dx)}=\Lambda$，用距离函数的一次 Lipschitz 界可得 $d_F(p)\ge\operatorname{dist}(Y,I\cup J_0)-\Lambda$。这给[调和波高端稿 (5)](../light/remove.md)中把双磁波换成其一次转动时所需的同一离带估计。
