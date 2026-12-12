# 同楔的谱转置沿两条射线接合

Lacia，t16v，2026-12-12。采用[记录 (1)–(2)](record.md)、[离轴谱转置 (1)](offaxis.md)、[固定点探测器 (1)–(2)](fiber.md)、[推进内点 (1)–(3)](share-boost.md)及各自候选输入。以下在同一枚记录点波上同时使用两组参数。$0<\theta<\pi$ 是一枚测试的虚推进角；$l>0$ 是对过零剖面与剩余纵动量重新加权的实系数。

## 比值谱

$C,D$ 是同一右楔的有界平移光滑局域元，允许沿切线有共同紧支撑和各阶导数范数上盖。用原点横向点波 $W_i(b,k)=v_i$。记
$$
 \begin{gathered}
    \rho=e^{i\theta},\qquad \phi=\pi-\theta,\qquad
    w_\rho=U_{i\theta},\\
    0\le g\le1,\quad g(0)=0,\quad
    A=H_g,\qquad P_l=A+l(b-A).
 \end{gathered}
$$
$g$ 为有界实光滑剖面，各导数有界。$U_{i\theta}$ 只作用于有半圈图的真空腿。$P_l$ 与 $b$ 强对易，且
$\min(1,l)b\le P_l\le\max(1,l)b$。在
$\langle W_i,C w_\rho D\Omega\rangle$ 上，记外槽 $b$ 谱为 $B$，内槽的 $b,A$ 联合谱为 $\beta,a_0$。置
$$
    x=\beta/B,\qquad d=a_0/B,\qquad
    r=d+l(x-d)=P_l/B .
$$
外槽不含真空。以下用 $K_i(C,D)$ 表此谱配对。精确定义是插入形如 $h(B)j(\beta,a_0)$ 的乘子时，读取
$\langle \overline{h}(b)W_i,C j(b,A)w_\rho D\Omega\rangle$，再以光滑张量展开延拓。$K'_i$ 为 $K_i(D^*,C^*)$ 的共轭分布，即还须在共轭前把整个测试乘子共轭。其对应的谱变量加撇。

取 $\chi(B)=\exp[-c(\log B-c_0)^2]$，$c>0,c_0\in\mathbb R$，按 $\arg B$ 的连续分支读复值。写
$$
 \begin{aligned}
   R_{i,l}(r)
       &= (P_l/B)_*\big(\chi(B)K_i(C,D)\big),\\
   S_{i,l}(r)
       &=(l-P'_l/B')_*\big(\chi(e^{i\phi}B')K'_i\big).
 \end{aligned}                                                      \tag{1}
$$
用 $r$ 作两份推前共同的变量。第一份支在 $r\ge0$，第二份支在 $r\le l$。对 Fourier 变换 $\widehat u(\zeta)=\int e^{-i\zeta r}u(r)\,dr$，
$$
       \boxed{\quad
        \lim_i\big(\widehat R_{i,l}(\zeta)-
                         \widehat S_{i,l}(\zeta)\big)=0,
                                  \qquad \zeta>0.
               \quad}                                               \tag{2}
$$
因而任一共同分布极限之差为下半面 Hardy 型边值，这里只要求多项式增长。

说明测试定义。在 $B,\ 1+\beta$ 的二幂段上再将 $a_0$ 限在 $[0,\beta]$ 以外稍宽的区间，三变量按各自尺度换元到固定盒。取光滑过渡后逐盒作 Fourier 展开。内侧指数乘子在 $\mathcal G_s$ 仅花频率及 $1+\|g'\|_\infty$ 的固定幂，见离轴稿，来自剖面的指数只作用一次。外侧指数同 $b$ 图强交换，$B$ 端由记录稿上盖。大 $\beta$ 用真空腿的任意固定 $b$ 图，$B$ 两端用对数 Gaussian。因而 (1) 可用于快速下降测试，也可直接测试任意实 $\zeta$ 的指数及其固定阶 $\zeta$ 导数，代价为 $\zeta$ 的固定多项式。$B=0$ 在外腿没有真空，在 $0<B\le1$ 的二幂段还有 $\mathcal G_s^*$ 上盖 $C B^{1/4}$，由记录稿中先对 $k$ 积分的上盖即得。这里刻意没有把两个谱槽的配对先当作有限全变差测度。

## 两次纵移与一次虚推进

对 $t,y>0$，先在实推进 $s$ 用离轴转置，取外算子 $C$ 平移 $lt$，另一算子 $D$ 先平移 $ly$ 再推进 $s$，两者间放入过零剖面 $(1-l)(e^s y-t)g$。以 $B,\beta$ 两端分记，第一方的相位为
$$
                 l B t+P_l(e^s y-t).
$$
另一方将共同推进移到第一枚真空腿，利用 $U_s W_i=W_i$ 和剖面的一次齐次性，相位为
$$
                 -l B' y+P'_l(y-e^{-s}t).
$$
其中第二方是共轭配对。实边上两式之差趋零。移到 $s=i\theta$，便得到
$$
 \begin{split}
  \big\langle K_i,e^{\,i l B t+iP_l(\rho y-t)}\big\rangle
      -
  \big\langle K'_i,e^{-i l B' y+iP'_l(y-\rho^{-1}t)}\big\rangle
                    \longrightarrow0.                            \tag{3}
 \end{split}
$$

给出这次移线的图依据。第一方的 $U_s D\Omega$ 在推进上半圈解析，另一方在共轭之前用 $U_{-\bar s} C^*\Omega$。两个 $P_l$ 项在整个条带都是正半群的允许方向，因为 $P_l\ge0$。剖面酉 $e^{iuP_l}$ 在半图上代价至多 $C(1+|u|)$，在普通图上是酉。对虚部非负的复 $u$ 也有固定多项式代价。确实以 $(u+i)^{-2}$ 除去增长，先对普通向量测试用 Poisson 延拓，再在图的对偶稠密测试上取上界。$b$ 图权强交换。故在每个固定实 $t,y$ 上两式有共同的条带上盖 $C_{g,l,t,y}e^{N|\Re s|}$，可在实轴至任意内点使用两常数定理，按推进稿反向 Fatou 的步骤得到 (3)。

仍写 $w=t-\rho y$，(3) 在
$$
  \Im t>0,\quad \Im y<0,\quad
  \Im w<0,\quad \Im(\rho^{-1}w)<0
$$
内按局部一致极限成立。该域是凸的，实 $t,y>0$ 处后两个不等式已经严格，前两个正是源的非负谱条件。只须先在固定正实 $y$ 的小半盘对 $t$ 使用半盘两常数，再对 $y$ 同样处理，随后用正规族和唯一性。普通图的上盖如前段。

## 在两条射线上分别旋回

令 $z=l t/w$，$w$ 沿 $\arg w=-\phi/2$ 的射线取值，$z$ 在一个充分高的上半面小圆盘。则上述四个不等式成立。事实上 $t=zw/l,\ y=\rho^{-1}(z-l)w/l$，所需头两个条件为
$\Im(z e^{-i\phi/2})>0,\ \Im((z-l)e^{i\phi/2})>0$。两支相位分别成为
$$
          B w(z-r),\qquad
                  e^{i\phi} B'w(z-l+r'),\quad r'=P'_l/B'.
$$
对 (3) 沿该射线乘 $j(w)\,dw/w$ 积分，$j$ 为任一对数 Gaussian。第一支将射线转到正实轴，第二支转到 $\arg w=-\phi$。各自的源指数在旋转中都有衰减，$P_l$ 对应的指数均为收缩方向，余项按图估计至多多项式，故两端圆弧趋零。第一支换 $\zeta=Bw$，第二支换 $\zeta=e^{i\phi}B'w$，两者皆走正实轴。得到
$$
 \begin{aligned}
   \lim_i\int_0^\infty e^{i\zeta z}\big[
      \big\langle K_i,j(\zeta/B)e^{-i\zeta r}\big\rangle
       -\big\langle K'_i,j(e^{-i\phi}\zeta/B')
                            e^{-i\zeta(l-r')}\big\rangle
                         \big]\frac{d\zeta}{\zeta}=0 .
 \end{aligned}                                                       \tag{4}
$$
这些换元可先截 $B,B'$ 正紧带，视 $w$ 为第一槽参数后换元；频率与截断的撤去由下述上盖。对 $\zeta\le1$，外槽二幂段 $B\asymp \zeta$ 有 $O(\zeta^{1/4})$ 的负图上盖，在其余段上以 $j(\zeta/B)$ 的 Gaussian 衰减求和，$\zeta/B$ 带来的固定幂也可由该衰减吸收。大 $\zeta$ 只需固定多项式，外有 $e^{-\zeta\Im z}$。在正实轴的每个内紧段还可同样控制一阶导数。故可提取被积括号的局部一致子列极限，(4) 先给开圆盘上的零 Laplace 读数，解析唯一性及加一正指数阻尼后的 Fourier 唯一性使该极限恒零。对任给 $\zeta_0>0$，取 $j(w)=\chi(\zeta_0/w)$，在 $\zeta=\zeta_0$ 读取即得 (2)。

## 过零窗逼近常数时的内段

令 $g=g_\epsilon$ 为固定点稿的过零窗，$1-g_\epsilon$ 支在 $[-2\epsilon,2\epsilon]$。对于任一
$$
            I\Subset \big(\max(0,l-1),\min(1,l)\big),\qquad
                            0<l<2
$$
和 $\gamma<\sigma<1/2$，有
$$
  \boxed{\begin{aligned}
     R_{i,l}\big|_I
       &=x_*(\chi(B)K_i)\big|_I
                             +O_{\mathcal D'}(\epsilon^{1/2-\sigma}),\\
     S_{i,l}\big|_I
       &=(l-x')_*(\chi(e^{i\phi}B')K'_i)\big|_I
                             +O_{\mathcal D'}(\epsilon^{1/2-\sigma}).
  \end{aligned}}                                                      \tag{5}
$$
这些常数与 $i$ 一致，分布上盖只付测试的固定阶半范数。右侧的 $x=\beta/B$ 及 $x'=\beta'/B'$ 读数不再含剖面，故不依赖 $\epsilon$。

第一支中 $\min(1,l)x\le r\le\max(1,l)x$。测试窗落在 $I$ 时，$x$ 严格在 $(0,1)$ 内；测试 $x$ 时也如此。第二支同理用 $l-r$ 所在区间。每个外 $B$ 带上可对 $C$ 先作严格正的 $\alpha=B-\beta$ 转移截断，其余转移没有贡献。将 $f(r)-f(x)$ 写成
$$
       (l-1)\frac{\beta-a_0}{B}
       \int_0^1 f'\left(x+\tau(l-1)\frac{\beta-a_0}{B}\right)d\tau .
$$
可先添一枚 $x$ 的固定光滑内截断，支在上述两测试支撑的共同稍大区间。对 $f'$ 取普通 Fourier 反演，内侧波为 $(b-H_{g_\epsilon})$ 乘与 $b,H_{g_\epsilon}$ 有关的指数。指数在普通图上为酉。坏窗差乘该指数后的普通范数仍为 $O(\epsilon^{1/2})$，半图上限为 $O(\epsilon^{-1/2})$ 乘 Fourier 参数的固定幂。具体用[固定点稿 (2)](fiber.md)，额外指数作用于已乘坏窗的波时，导数至多多一个 $O(\epsilon^{-1})$ 乘最初的 $O(\epsilon^{1/2})$。外 $B$ 带上的 $1/B$ 只付二幂带尺度的多项式。若指数系数还依赖 $B$，先在该带的归一化 $B$ 上作 Fourier 展开。每次 $B$ 微分至多多付有限个 $b$ 图和 Fourier 参数幂，插值估计不变。故[固定点 (1)](fiber.md)给所写余幂。纵转移截断的常数按[端点 (2)–(3)](edge.md)至多为带尺度及其倒数的固定幂，最后由对数 Gaussian 求和。另一支取相同证明。

内段读数本身由[推进内点 (2)](share-boost.md)得到局部解析性，那里 $(\alpha\beta)^n$ 和外 $b$ 可在固定 $x$ 内窗中去掉，额外 $B$ 的实幂并入对数 Gaussian，横向点窗按下一段说明。式 (5) 还没有给两侧外段的共同有界性，因此不能直接将 (2) 中的完整下半面 Hardy 结论转给 (5) 的两个极限。

横向点窗的处理为，以宽度 $h$ 的光滑概率窗代替 $\delta_0$。记录稿 (2) 中将 $s$ 略减，或直接在 $k$ 积分中乘 $h^\eta|k|^\eta$，$0<\eta<2s-1/2-\gamma$，则点替换误差为 $O(h^\eta)$ 乘份额 Fourier 参数的固定幂。份额稿及推进稿的常数对光滑横窗只用其固定阶范数的多项式。取 $h=e^{-c|\xi|}$，$c>0$ 足够小仍有严格指数。若用复移的 $\chi(e^{i\phi}B)$，各二幂带及移线仍是同样的对数 Gaussian 界。
