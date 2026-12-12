# 单场斜率的最佳下盖

本端 ising-c4-01。候选。输入为 c4-09 [任意虚相移的磁化实部下盖 (1)][minimum]与 Lee–Yang 正实部表示。以下从这两条输入直接推导。有限铁磁图、题定原格和实际切线都适用。给[单场方差检测 (1)][half]一个与图和窗均无关的最佳下盖。没有证明跨格距的斜率有共同方向。

## 定理

给有限零场二体铁磁图或三维临界无限体积零场自由态，取非负有限支撑磁窗 $f$ 与非负探测窗 $g$。也可取实际切线及非负 Schwartz 窗。在同一场单位下记
$$
      m(t)=\frac{E[X(g)e^{tX(f)}]}{E e^{tX(f)}} ,\qquad
                   c=m'(0)=E X(g)X(f)>0 .
$$
原格时 $X$ 表站自旋和。还可取原格或实际切线的 $m(t)=Q_X(t f)$，此时 $c=M_f=\int f$ 或站权总和。对 $t>0$ 设 $a=a(t)>0$ 是唯一的解
$$
             \frac{\tanh a}{a}=\frac{m(t)}{c t}.
$$
则
$$
      \boxed{\qquad
            \frac{m'(t)}c\ \ge\ \operatorname{sech}^2 a(t) .
              \qquad}                                              \tag{1}
$$
等号在某一 $t>0$ 成立当且仅当存在 $b>0$ 使 $m(t)=c\tanh(bt)/b$ 对全部 $t$ 成立。特别地 $a(t)/t$ 非增，除等号族外导数处处严格负。

取 $g=f$，$U=X(f)$，$c=V=E U^2$。在磁化降至一半的唯一剂量 $t_*$，即 $m(t_*)=t_*V/2$，有
$$
       \boxed{\quad
          \frac{\operatorname{Var}_{t_*}(U)}{\operatorname{Var}_0(U)}
                  \ge \operatorname{sech}^2 a_*
                  = 1-\frac{a_*^2}{4}
                  \simeq 0.083186043875837 ,
              \qquad \tanh a_*=\frac{a_*}2,\quad a_*>0 .
          \quad}                                                    \tag{2}
$$
这个常数在原格单站取到。对 $g=f$，任何等号必有 $E e^{tU}=\cosh(bt)^N$，$N=c/b^2$ 为正整数。的确求对数积分得此式，整函数的对数导数在每个零点的留数是其正整数重数。实际切线中 $U$ 有[连续密度][density]，故 (2) 严格。对每枚固定非零正窗，归一切线紧性还给统一的严格余量。这里没有断言跨所有窗的严格余量。

## 正实部和沿虚轴的最低点

只用下列抽象条件证明 (1)。$m$ 是奇亚纯函数，正实轴为实，有表示
$$
       m(z)=\sum_n c_n\frac{2z}{z^2+y_n^2},
       \qquad c_n>0,\quad y_n>0,\quad
       0<c=\sum_n \frac{2c_n}{y_n^2}<\infty .                     \tag{3}
$$
$y_n$ 局部离散，无有限聚点。还要求
$$
               \Re m(x+i y)\ge m(x)\quad(x>0,\ y\in\mathbb R).     \tag{4}
$$
这些条件在 $m(z)$ 换成 $m(\gamma z)$ 后仍成立，$\gamma>0$。由 (3)，$m(t)/(ct)$ 从一严格降至零，故 $a(t)$ 已定义。

有限图的 (4) 是[磁化下盖 (1)][minimum]取非负组合。在无限格与实际切线，用指数矩在复紧集的收敛传递，分母在开右半平面无零。远端磁荷先用一枚远探针的正倍数，再用[远端传递 (3)][charge]，非紧支尾可按[远端稿][remote]的二幂截断。正实部和虚轴以外无极点给 (3)，可照[磁荷正实部 (2)][odd]的圆盘证法，各虚轴极点给正留数，若有抵消则不把它列入。唯一可能的额外项是 $\gamma z$、$\gamma\ge0$，只需排除 $\lim_{t\to\infty}m(t)/t>0$。有限支撑原格有界，实际切线普通磁化对 $g$ 用压力凸性，
$$
             0\le t m(t)\le \log E e^{t X(f+g)}
                                         \le C_{f,g}t^{4/3}
                        \qquad(t\ge1),
$$
来自[严格亚二次增长 (5)][ray]。远端磁荷用[带权热谱 (1)][magnetic]的同一截断。因而 (3) 成立。

## 由相移不等式分成两类正核

置 $F(z)=z\coth z$，在零处补一。记
$$
           G_d(x)=\Im F(x+i d),\quad 0<d<\pi,\qquad
           H_s(x)=F(x+s)-F(x-s),\quad s>0 .
$$
在 (3) 的单位下固定虚移 $\pi$，写 $h(s)=\Re m(s+i\pi)-m(s)\ge0$。有精确公式
$$
     \boxed{\quad
        m(x)=\frac{2}{\pi}\sum_{0<y_n<\pi} c_n G_{\pi-y_n}(x)
                    +\frac1{\pi^2}\int_0^\infty H_s(x)h(s)\,ds .
           \quad}                                                   \tag{5}
$$
在 $x$ 的实紧集上绝对收敛，允许取任意固定阶导数。特别允许在 $x=0$ 处求导。

给出系数核对。令 $P_x(y)=x/(x^2+y^2)$，单个极点对给出 $m_y(x)=2 P_x(y)$ 与
$$
                  h_y(s)=P_s(\pi-y)+P_s(\pi+y)-2 P_s(y).
$$
当 $s\to\infty$ 时 $h_y(s)=O_y(s^{-3})$，$s\downarrow0$ 时至多 $O_y(1/s)$，包含 $y=\pi$。取不带常数的半轴正弦变换，$\xi>0$，
$$
     \int_0^\infty h_y(s)\sin(s\xi)\,ds
            =\frac\pi2\big(e^{-|\pi-y|\xi}
                         +e^{-(\pi+y)\xi}-2 e^{-y\xi}\big).        \tag{6}
$$
这是 $\int_0^\infty P_s(v)\sin(s\xi)\,ds=(\pi/2)e^{-|v|\xi}$，$v=0$ 时用 Dirichlet 积分。

由 $\coth$ 的部分分式，或展开 $(\cosh(\pi\xi)-1)^{-1}=2\sum_{n\ge1}n e^{-n\pi\xi}$，得
$$
    \int_0^\infty\frac{1-\cos(z\xi)}{\cosh(\pi\xi)-1}\,d\xi
                    =\frac{F(z)-1}{\pi}\qquad(|\Im z|<\pi).
$$
其中实轴先逐项积分给 $2\sum_{n\ge1} z^2/(\pi(n^2\pi^2+z^2))$，再作解析延拓。故
$$
     H_s(x)=2\pi\int_0^\infty
                   \frac{\sin(x\xi)\sin(s\xi)}{\cosh(\pi\xi)-1}\,d\xi,
  \quad
     G_d(x)=\pi\int_0^\infty
                   \frac{\sin(x\xi)\sinh(d\xi)}{\cosh(\pi\xi)-1}\,d\xi .
$$
在 (5) 第二项代 $h_y$，因 $\int_0^\infty s|h_y(s)|\,ds<\infty$，两枚正弦在原点共给二次零，可作 Fubini。按 (6) 及
$$
 \frac{e^{-|\pi-y|\xi}+e^{-(\pi+y)\xi}-2e^{-y\xi}}
         {\cosh(\pi\xi)-1}
    =2e^{-y\xi}-
          \mathbf1_{y<\pi}\frac{2\sinh((\pi-y)\xi)}{\cosh(\pi\xi)-1},
$$
所得为 $2P_x(y)-\mathbf1_{y<\pi}(2/\pi)G_{\pi-y}(x)$。这就证明单个极点对的公式。

对 $y\ge2\pi$，按 $P_s$ 关于第二变量的二次差分，
$$
             |h_y(s)|\le C\,s/(s^2+y^2)^2 .
$$
故 $\int_0^\infty \min(1,s)|h_y(s)|\,ds\le C/y^2$。对 $x$ 在实紧集，$H_s$ 连同任意固定阶 $x$ 导数都是 $O(\min(1,s))$，用 $F$ 实轴光滑及无穷远的线性渐近即可。由 (3) 绝对求和得 (5)。从这一刻起才需要 (4)，让 (5) 的积分为正权。

## 切线型

固定任意 $x>0$，置
$$
 \begin{aligned}
       h_0&=\tanh x/x,& R&=\operatorname{sech}^2 x,&
       A&=\frac{2x R\tanh x}{h_0-R},&
       B&=A h_0-R,\\
       \mathscr D g&=g'(x)- A\,g(x)/x+B\,g'(0).
 \end{aligned}
$$
$h_0>R$，且 $B>0$，因为 $A h_0=2R(1-R)/(h_0-R)>2R$。$\mathscr D$ 在 $g(t)=\tanh t$ 上为零。将证
$$
        \mathscr D H_s>0\quad(s>0),\qquad
        \mathscr D G_d\ge0\quad(0<d<\pi),
        \quad\text{后式仅在 }d=\pi/2\text{ 取等}.                    \tag{7}
$$

用同一计算覆盖两列。令
$$
        X_0=\sinh^2 x,\quad L=\frac{\sinh(2x)}{2x},\quad
        C=1-A+B,\quad U=1+2X_0-A L+B .
$$
对 $d$ 实先置 $p=\sin^2 d$，$l=\sin(2d)/(2d)$。由于
$$
        \frac{G_d(x)}d=\frac{\sinh x\cosh x-xl}{X_0+p},
                     \qquad \frac{G_d'(0)}d=\frac{1-l}{p},
$$
直接微分给
$$
     \frac{\mathscr D G_d}{d}
       =\frac{1-p}{(X_0+p)^2}
             \left[(B X_0^2+C w)\frac{l-1}{w}-(U-C)\right],
                         \qquad w=-p .                             \tag{8}
$$
核对因子时，乘 $p(X_0+p)^2$ 的分子为
$$
       p[1+2X_0-A L-(1-A)l]\,(X_0+p)
       -2p\sinh x\cosh x(\sinh x\cosh x-xl)+B(1-l)(X_0+p)^2 .
$$
按 $1,l$ 分别看成 $p$ 的二次式，两式在 $p=1$ 都为零，利用 $B=A h_0-R$ 及 $A(L-1)=2x\tanh x$。常数项和二次项立即给 (8)。对 $d=i s$，使用 $G_d(x)=[F(x+i d)-F(x-i d)]/(2i)$ 的延拓，故 $G_{i s}(x)/(i s)=H_s(x)/(2s)$。此时 (8) 的 $w=\sinh^2s$，$l=\sinh(2s)/(2s)$，$s=x$ 用连续极限。

## 一个严格凹函数同时给出两个符号

对 $-1<w<\infty$，设
$$
    l_0(w)=\left[\int_0^1\frac{dv}{1+w(1-v^2)}\right]^{-1},\qquad
    r(w)=\left[\int_0^1\frac{1-v^2}{1+w(1-v^2)}\,dv\right]^{-1}-w
                        =\frac{w}{l_0(w)-1}.
$$
末式在零处取连续值 $3/2$。初等积分得 $l_0(\sinh^2s)=\sinh(2s)/(2s)$，$l_0(-\sin^2d)=\sin(2d)/(2d)$ 于 $0<d<\pi/2$。$r>0$ 且严格凹。事实上令 $a(v)=(1-v^2)/(1+w(1-v^2))$，有
$$
           r''(w)=\frac{2[(\int a^2)^2-(\int a)(\int a^3)]}
                             {(\int a)^3}<0
$$
由严格 Cauchy–Schwarz。$w\downarrow-1$ 时 $r(w)\to1$。

在 $w>0$ 时，(8) 中的方括号为
$$
                \frac{B X_0^2+C w-(U-C)r(w)}{r(w)} .
$$
左侧 $\mathscr D H_s/(2s)$ 在 $s=x$ 光滑，而外因子为 $(1+w)/(X_0-w)^2$，故分子在 $w=X_0$ 有至少二阶零点。也就是说
$$
       B X_0^2+C w=(U-C)\,[r(X_0)+(w-X_0)r'(X_0)] .                 \tag{9}
$$
取 $w=0$，左边严格正，右边的方括号由凹性至少 $r(0)=3/2$，故 $U-C>0$。现在 (9) 的右边是正倍的切线，严格上盖 $r(w)$ 的同一倍，除切点外严格。切点处除以 $(X_0-w)^2$ 后因 $r''(X_0)<0$ 仍严格。这给出 $\mathscr D H_s>0$ 及 $0<d<\pi/2$ 的严格正性。

对 $\pi/2<d<\pi$，同一 $w\in(-1,0)$ 下有 $l<0<l_0(w)$，所以 $(l-1)/w$ 更大，而其前面的 $B X_0^2+C w$ 由 (9) 为正。仍得严格正性。$d=\pi/2$ 时 $G_d(x)=(\pi/2)\tanh x$，故取等。证毕 (7)。

## 结论与等号

(5)、(7) 给 $\mathscr D m\ge0$。若取等，则 $h(s)=0$ 几乎处处，且内侧极点只允许 $y_n=\pi/2$，故 (5) 迫使 $m$ 为 $\tanh$ 的正常数倍。

给定原函数和剂量 $t$，在上面的计算中取 $x=a(t)$，应用于 $\widetilde m(z)=m(tz/x)$。此时 $\widetilde m(x)/(x\widetilde m'(0))=h_0$，所以 $\mathscr D\widetilde m\ge0$ 就是 (1)，等号分类也随之得到。最后记 $h(a)=\tanh a/a$，则
$$
        t\,h'(a)a'(t)=m'(t)/c-h(a)\ge R(a)-h(a)=a h'(a),
                              \qquad R(a)=\operatorname{sech}^2a .
$$
$h'(a)<0$，故 $a(t)/t$ 非增，严格性同 (1)。

例如若 $m(t)=ct-Pt^3+O(t^5)$，$P>0$，则 $a(t)/t$ 在零端趋于 $b_0=\sqrt{3P/c}$，对全部 $t>0$ 有
$$
             m(t)\ge \frac{c}{b_0}\tanh(b_0t),\qquad
             m(\infty)\ge \frac{c}{b_0}.                            \tag{10}
$$
取 $m=Q_X(tf)$，这是[条带稿 (3)–(4)][strip]的进一步改进，因 $b_0\le\pi F_X(f)/2$。若 $m$ 不属于等号族，(10) 两项均严格，后一项可固定一次严格下降后的 $a(t)/t$ 再送无穷。取 $m=K'$ 则 $b_0^2=-\kappa_4(U)/(2V)$。主不等式的常数与整个函数形状均在有限单站上取等。

[minimum]: ../../20261211-ising-c4-09/coefficient/minimum.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[remote]: remote.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[magnetic]: magnetic.md
[half]: half.md
[density]: ../../20261211-tangent-uniqueness/field/density.md
[strip]: strip.md
