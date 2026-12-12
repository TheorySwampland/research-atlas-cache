# 两个光向荷滤子和伸展指数的求和

本端 ising-03，Lacia。2026-12-12 UTC。采用[权重变分 (1)–(3)](orbit.md)、[平方根对数 (1)–(9)](dilution.md)、[旋转单壳 (1)–(3)](turn.md)、[去纵权](filter.md#去掉纵向权)、[变形楔 (3)](../seam/barrier.md#把一枚紧集放在变形楔的类空补)的全部候选输入。结论另以本页明列的双楔配对上盖 (H) 为条件。这里独立证明应用该上盖时所需的两份有界代表、真空图和热耗散估计。仍在固定实际切线的单位轨道窗上，只读上述输入适用的扇区。

## 结论和额外输入

记 $p\ge e^4$、$s=\log p$，采用平方根对数稿的原点推进 Gaussian 测试 $x=A_0\Omega=D'\Omega$，先取右楔起步，允许同侧有限复张成。写 $\Lambda=b\rho$，$H_g=\Lambda(g)$，$\omega(c)=(1+c^2)^{-m_0}$。若下述配对上盖 (H) 对某个 $0<\eta\le1$ 成立，则对任意充分小的固定 $\varepsilon>0$ 及 $N_0\ge0$ 有
$$
 \boxed{\begin{split}
    &\sup_w\mathbb E_x\int\omega(c-w)
       \min\!\left(1,e^{N_0} p\Lambda([c-1/p,c+1/p])\right)dc\\
    &\hspace{16mm}\le
        C_{x,\varepsilon}\,
        s^{-1/4+\varepsilon}
              (1+N_0+\log s)^{(2-\eta+\varepsilon)/4}.
 \end{split}}                                                       \tag{1}
$$
允许权中心 $w$ 是单位窗标签的任意可测函数。故对每个固定 $0<\gamma<1/(2-\eta)$，平方根对数稿 (3)–(4) 中的 $N_j$ 或 $\log_+(1/(P_j B_j))$ 可取不超过相应对数的 $\gamma$ 次幂。对指定实际切线，在位置的共同谱几乎处处，内部标量概率 $\nu$ 满足
$$
       \frac{\nu([y-r,y+r])}{r}\,
              \exp((\log(1/r))^\gamma)\ \longrightarrow\ 0
                     \qquad(dy\text{ 几乎处处}) .                     \tag{2}
$$
若 (H) 对趋于一的一列 $\eta$ 成立，则允许全部 $\gamma<1$。这里不从这一列断言 $\gamma=1$。

说明额外输入。固定实 $\phi\in C_c^\infty((-K,K))$，$K\ge1$，$f(y)=\phi(p(y-c))$，$T_f$ 为权重变分稿的旋转余项。对 $p^{-1/4}\le d\le1$，置
$$
                        L=p/d,\qquad A=p^3/d .
$$
$M,C$ 在右楔、$M',C'$ 在对楔，四者有共同的固定范数上盖，满足
$$
             v=M\Omega=M'\Omega,\qquad z=C\Omega=C'\Omega .
$$
可用固定缩放常数将算子范数规范到一。$U$ 上盖 $\|v\|,\|M^*\Omega\|,\|M'^*\Omega\|$ 的和，$V$ 类似上盖 $C,C'$ 的三份范数，$K_*$ 上盖 $U+V$ 及这些向量的 $\sqrt a$ 图半范数之和乘 $A^{-1/2}$。本页 $K_*$ 只表示这个非负数。所需上盖为
$$
 \boxed{\quad
    p^{-1}|\langle T_f z,v\rangle|
      \le C_\varepsilon s^\varepsilon
       \left[U^{(1-\varepsilon)/2} V^{1/2}
                (U^\eta+V^\eta)^{1/2}K_*^{1/2}
                    +s^{-D_0}\right].
       \quad}                                                       \tag{H}
$$
这里 $D_0$ 可任取固定大数，$\varepsilon>0$ 可任取充分小常数，不要求同一常数。配对只需在以下滤子及它们的图范围成立，包括标签依赖的横移。$M$ 可去掉低于 $s^{-\delta}L$ 的正向推进参数，代价如后文所述，$\delta>0$ 可任意小。$s$ 换成其两倍内的数也无妨。反楔起步取反向版本。式 (H) 是本页与双楔转置的接口，不能仅从[单侧标量 (1)](../seam/phase.md#结果)推出。

## 两份双代表

取 $\phi$ 使 $\psi=\phi'$ 在 $[-1,1]$ 上严格正，按紧支延拓即可。记
$$
 h(u)=(1+u^2)^{-n},\qquad
 h_c(y)=h(p(y-c)),\quad \psi_c(y)=\psi(p(y-c)),\qquad n\ge3 .
$$
取固定 $\tau>0$ 充分小使 $\tau|\psi|\le h/2$。设
$$
 m=pH_{h_c},\quad q=pH_{\psi_c},\quad m_*=p\Lambda([c-1/p,c+1/p]),
   \qquad Z=m/d,\quad Q=q/d .
$$
$Z,Q$ 为交换谱读数，不是截锥生成元。定义
$$
 \chi(t)=e^{-(\log t)^2},\qquad
  F(t)=e^{-t^{-1/4}}\quad(t>0),\qquad \chi(0)=F(0)=0 ,
$$
$$
       P_d=\chi(Z),\qquad B_d=F(Z+\tau Q)-F(Z),
                  \qquad v=P_d x,\quad z=B_d x .                    \tag{3}
$$
$P_d,B_d$ 在整条正轴上的提取由 $x$ 的两个代表分别实现。先说明所用的 Hardy 延拓。

* $\chi$ 在上半与下半平面用相应的 $\log t$。两份实边界值均为 Schwartz，原点平坦。各自是 $e^{iut}$ 的一次可积系数积分，$u$ 分别只取非负、非正，且这两份 Fourier 系数在原点平坦。支撑由半圆闭合积分，平坦由 Schwartz 及支撑。
* $F-1$ 同样有两份半轴 Fourier 的一次可积延拓。单独说明无穷端。实边值在 $|t|\ge1$ 的 $j$ 阶导数为 $O_j(|t|^{-1/4-j})$，原点用 $F$ 的平坦性。用尺度 $2^k$ 的单位分割，$k\ge0$ 的各片 Fourier 一次范数至多 $C2^{-k/4}$，因为换回尺度一后前两阶导数都满足此界。余下紧片光滑，所以得到 $L^1$ 系数。非许可频率处的 Fourier 变换为零，可先对一次导数作半圆积分，其无穷端为 $O(|t|^{-5/4})$，再除以非零频率。故上述 $L^1$ 表示确有相应支撑。原点的常数项无需另引点质量。

例如以 $\chi(t)=\int_0^\infty \alpha(u)e^{iut}du$ 取
$$
      M=\int_0^\infty\alpha(u)
                  \operatorname{Ad}(e^{iuL H_{h_c}})A_0\,du .
$$
半侧包含使 $M$ 属于右楔，$M\Omega=P_d x$。用另一延拓和 $D'$ 即得 $M'$。对 $F-1$ 用 $h_c+\tau\psi_c$ 与 $h_c$ 两份相同构造相减得到 $C,C'$。负向作用通过对楔包含。四个算子范数有固定共同上盖。对 $G=\chi,F$，记其上、下半平面延拓为 $G_+,G_-$，对 $t>0$ 设
$$
             G_\pm^\sharp(t)=\overline{G_\pm(-t)} .
$$
右端取相应半平面的负实轴边界。**伴随只共轭积分核，实相位的方向不变**，因此
$$
    M^*\Omega=\chi_+^\sharp(Z) A_0^*\Omega,\qquad
    M'^*\Omega=\chi_-^\sharp(Z) D'^*\Omega .
$$
对 $C^*,C'^*$ 同理，用 $F_+^\sharp,F_-^\sharp$ 代入 $B_d$ 的定义并分别作用于 $A_0^*\Omega,D'^*\Omega$。初稿在这里误把 $G_\pm^\sharp(t)$ 写成 $G(t)$，经同端交叉核对修正。$\big|\chi_\pm^\sharp(t)\big|=e^{\pi^2}\chi(t)$，而 $F_\pm^\sharp(t)$ 是把 $t^{-1/4}$ 乘以实部为 $1/\sqrt2$ 的固定单位复数再取相同指数。它们连同导数满足下文 (4) 同样的上盖，特别伴随的读数也集中在同一密度范围。

在 $M$ 中删去 $u\le s^{-\delta}$，算子范数损失至多 $C_{\delta,j}s^{-j}$，任意固定 $j$。所得算子从属于 $W_g$，可取
$g=s^{-\delta} L h_c$，故在 $|y-c|\le(K+10)/p$ 内至少为 $c_{K,n}s^{-\delta} L$。这是对每个正相位用同一代数包含。删去部分在真空与伴随真空上的 $(1+a/A)^{1/2}$ 图也付任意幂小，并可加任意固定阶 $b$。为证图上盖，任一原输入 $y_0=x,A_0^*\Omega,D'^*\Omega$ 及其 $b$ 幂有所有平移图。对 $e^{iuZ}$ 用正二次型
$$
     \|\sqrt a\, e^{iuZ}y_0\|
        \le\|\sqrt a\,y_0\|
           +C |u| L\,\langle y_0,H_{|h_c'|^2}y_0\rangle^{1/2}.
$$
这里直接用 $L$ 的界会多付 $d^{-1/2}$，为避免此损失，改为先对所删 Fourier 系数求和。在 $t\ge0$ 上令
$a_0(t)=\int_0^{s^{-\delta}}\alpha(u)e^{iut}du$。有
$$
 \sup_{t\ge0}\big(|a_0(t)|+\sqrt t\,|a_0'(t)|\big)
                      \le C_{\delta,j}s^{-j} .
$$
对 $a_0(t)$ 与 $\overline{a_0(-t)}$ 两者，小 $t$ 用一次范数，大 $t$ 对 $u\alpha(u)$ 作一次分部，端点亦任意幂小。$\Gamma(V,W)=[V,[a,W]]$ 满足
$\Gamma(Z,Z)\le C A Z$，因 $|h'|^2\le C h$。所以 $a_0(Z)$ 的平方型及其对共轭的链式正给上述图误差。此处及以下用完整位置的速度等号。可先限于紧 $b$ 带，在图公式后用支配收敛解除。

## 分带的量

用三份固定向量 $x,A_0^*\Omega,D'^*\Omega$ 的谱积分之和为 $\mathbb E_*$。定义
$$
           w(t)=\min(t,t^{-1/4}),\qquad w(0)=0,\qquad
              r_d=|q|/m\quad(m>0)
$$
并在 $m=0$ 取 $r_d=0$。此处 $w(t)$ 为一维函数，权中心仍用无自变量的 $w$。由 $\tau|q|\le m/2$，
$$
 \begin{aligned}
   |P_d|+|Z\chi'(Z)|&\lesssim w(Z),&
    |B_d|&\lesssim w(Z)r_d,\\
    \Gamma(P_d,P_d)+\Gamma(B_d,B_d)
          &\lesssim A w(Z)^2 .
 \end{aligned}                                                       \tag{4}
$$
第二行对两个 $F$ 分别估计，因 $Z+\tau Q$ 在 $Z/2$ 和 $3Z/2$ 之间，$\Gamma(Z+\tau Q,Z+\tau Q)\le CA Z$，且 $t|F'(t)|^2\lesssim w(t)^2$。于是可取
$$
  U=C_x(\mathbb E_*w(Z)^2)^{1/2},\qquad
  V=C_x(\mathbb E_*w(Z)^2 r_d^2)^{1/2},\quad
  K_*=C'_x\big(U+A^{-1/2}\big).
$$
图部分用
$\|\sqrt a P_d y_0\|^2=\Re\langle a y_0,P_d^2 y_0\rangle+
\frac12\langle y_0,\Gamma(P_d,P_d)y_0\rangle$，第一项按一致上盖取 $O_x(1)$，$B_d$ 相同。若单独输入 $K_*$ 也要求若干 $b$ 幂的图，可把那几份输入的谱积分也放入 $\mathbb E_*$，以下证明不变。$z$ 属于[权重变分稿末节](orbit.md#从多项式到商)的 $\mathcal D_\infty$，且
$$
             \|(1+a/A)^{-1/2}T_f z\|\lesssim_x p(1+\sqrt{s}) .      \tag{5}
$$
事实上 $T_f z=B_d T_f x+(\mathscr D_f B_d)x$，第二项由 $f'=p\psi_c$ 及 $|t F'(t)|\lesssim1$ 付 $O_x(p)$。第一项的乘子在所用对偶图上一致有界，由 (4) 和互补平方根估计。$\|(1+a/A)^{-1/2}T_f x\|$ 用[单壳分段 (6)](../seam/phase.md#平滑差只涉及高壳)求平方和即得。这里是固定中心的粗上盖，平移一致性同[移动中心稿](dilution.md#横向权的中心)。

## 读出一档密度

利用 (3) 的乘积，$P_d,B_d$ 都实，$T_f$ 反对称，按[权重变分 (1)](orbit.md)有
$$
    2\Re\langle T_f z,v\rangle
           =\mathbb E_x\big(P_d\mathscr D_f B_d
                                     -B_d\mathscr D_f P_d\big).
$$
具体先将 $T_f$ 从 $B_dx$ 移过 $B_d$，再对 $B_d P_d$ 用变分式。记 $q_1=p H_{h_c\psi_c}$、$q_2=pH_{\psi_c^2}$。则
$$
  p^{-1}(P_d\mathscr D_f B_d-B_d\mathscr D_f P_d)
    =\tau\chi(Z)F'(Z+\tau Q)\frac{q_2}{d}
       +\big[\chi(Z)(F'(Z+\tau Q)-F'(Z))-B_d\chi'(Z)\big]
                                                \frac{q_1}{d}.
$$
第一项非负，且在 $1\le Z\le2$ 时不小于 $c_{\psi,\tau}m_*/m$，因为 $F'$ 在所用正紧段离零。第二项绝对值至多 $C w(Z)^2 r_d$，用 $|q_1|\lesssim m$ 和 $t^2|F''(t)|\lesssim w(t)$。于是
$$
       \mathbb E_x\mathbf1_{\{d\le m\le2d\}}\frac{m_*}{m}
                \lesssim p^{-1}|\langle T_f z,v\rangle|+U V .       \tag{6}
$$
零分母继续取零。

## 光滑紧窗的热耗散

取大 $S$，在 $s\in[S/2,S]$ 内用 $p=e^s$。本节 $D$ 是一枚固定数，$0<D\le1$。有
$$
          \int_{S/2}^S\mathbb E_*\int
          \omega(c-w)\frac{|q|^2}{(D+m)^2}\,dc\,ds
                      \le C_x(1+\log(1/D)) .                        \tag{7}
$$
这是[平方根对数稿 (5)–(6)](dilution.md#热耗散只付一次对数)的光滑紧窗版本。$\psi=\phi'$ 消去常数，但 Fourier 支撑无须离零或有界。以下说明改动。

把 $\widehat\psi$ 作光滑二进分解，中心项 $|\xi|\le2$，其余第 $j\ge1$ 项 $|\xi|\asymp2^j$。中心项在零消失。把第 $j$ 项（中心项取 $j=0$）的 Fourier 乘子除以
$$
           i2^{-j}\xi\,\exp[-2^{-2j}\xi^2/2] .
$$
按所取卷积符号允许反射。所得反变换 $K_j$ 各固定阶 Schwartz 半范数至多 $C_{l,N}2^{-Nj}$，任意 $N$。中心项直接用消零，余下各项用 $\widehat\psi$ 的迅降。于是 $q$ 为
$$
           \sum_{j\ge0}\int K_j(v)Q_j(c+v/p)\,dv ,
           \qquad
           U_j=g_{r_j}*\Lambda,\quad Q_j=r_j\partial_c U_j,
                \quad r_j=2^{-j}/p
$$
的形式，$g$ 为标准 Gaussian。这里 $Q_j$ 只在本节使用。又
$$
       U_j(c+v/p)
               \le C 2^j(1+|v|)^{2n} m(c) ,
$$
因为 $g(2^j(u-v))\le C(1+|v|)^{2n}h(u)$。故 $q/(D+m)$ 的加权二次范数可由各 $Q_j/(D+U_j)$ 的同一范数乘 $C_l2^{-lj}$ 相加，$l$ 任意固定。确实平移权的损失仅为 $1+|v|$ 的固定幂。按热耗散公式，每份的时间积分平方上盖都为 $C_x(1+\log(1/D))$，热参数改为 $s+j\log 2$，整个正半轴的积分本就有此上盖。再用 Minkowski 即证 (7)。

## 全部密度档求和

可设 $N_0\le S/16$，否则 (1) 由平凡上盖及调大常数成立。令
$$
    J=\left\lceil(N_0+2\log S)/\log 2\right\rceil,\qquad
             d_\ell=2^{-\ell},\quad 0\le\ell\le J,\qquad D=2^{-J}.
$$
充分大的 $S$ 时 $d_\ell\ge p^{-1/4}$。以下 $\mathcal I$ 表按
$\omega(c-w)dc\cdot 2\,ds/S$ 在 $\mathbb R\times[S/2,S]$ 上积分，再按 $\ell$ 求和。由 $\sum_{\ell=0}^J w(m/d_\ell)^2\lesssim\min(1,m^2/D^2)$ 及 (7)，得
$$
 \mathcal I K_*^2\le C_x,\qquad
 \mathcal I V^2\le C_x (1+J)/S,\qquad
 \mathcal I(1)\le C(1+J) .                                          \tag{8}
$$
第一式中 $A^{-1}$ 直接按 $A=p^3/d_\ell$ 求和。$U,V$ 均不超过 $K_*$。在 (H) 主项中把 $U^{(1-\varepsilon)/2}(U^\eta+V^\eta)^{1/2}K_*^{1/2}$ 用
$C K_*^{1+(\eta-\varepsilon)/2}$ 控制。由三因子 Hölder，
$$
 \begin{aligned}
 \mathcal I\big(K_*^{1+(\eta-\varepsilon)/2} V^{1/2}\big)
     &\le (\mathcal I K_*^2)^{(2+\eta-\varepsilon)/4}
          (\mathcal I V^2)^{1/4}(\mathcal I1)^{(1-\eta+\varepsilon)/4}\\
     &\le C_x S^{-1/4}(1+J)^{(2-\eta+\varepsilon)/4}.
 \end{aligned}
$$
$\mathcal I(UV)$ 至多 $C_x\sqrt{(1+J)/S}$。于是 (6) 经 (H) 求和后给
$$
 \frac2S\int_{S/2}^S\mathbb E_x\int\omega(c-w)
        \mathbf1_{\{D\le m\le1\}}\frac{m_*}{m}\,dc\,ds
       \le C_{x,\varepsilon} S^{-1/4+\varepsilon}
                           (1+J)^{(2-\eta+\varepsilon)/4}.          \tag{9}
$$
取 $D_0$ 充分大以吸收可忽略项。$m>1$ 部分的 $m_*/m$ 至多常数倍的 $m_*/(1+m)$，其平均由平方根对数稿 (7) 取 $N_0=0$ 给出 $O_x((1+\log S)/\sqrt S)$。在 $m<D$ 时，$m_*\le 2^n m$，故 $m_*/(e^{-N_0}+m)\le 2^n S^{-2}$。因此 (9) 也给出平方根对数稿的 $X_p(e^{-N_0})$ 在该段的平均上盖。该稿 (8)–(9) 的微分和粗细比较把此界传至 $p=e^S$，热原函数端点的额外费用至多 $C_x(1+N_0)/S$，已受 (9) 右端控制。得到 (1)。

最后若 $\gamma<1/(2-\eta)$，可先增大至 $\gamma'$ 仍满足同一严格不等式，再选 $\varepsilon>0$ 充分小。取 $S=2^k$、$N_0=S^{\gamma'}$，(1) 右端关于 $k$ 可和。使用平方根对数稿的停止格证明即可得 (2)，按可数稠密的 $\gamma$ 取共同满测集。任意指定切线、任意固定向量及变形楔的推广同该稿 (3)–(4)，只需要 (1) 的趋零和标签平移版本。

**范围。** 本页没有证明额外输入 (H)，也没有在 $N_0$ 为 $s$ 的小固定倍时得到趋零。只有收敛结论通过了任意固定向量的稠密逼近，局域测试的定量常数没有按单位球控制。
