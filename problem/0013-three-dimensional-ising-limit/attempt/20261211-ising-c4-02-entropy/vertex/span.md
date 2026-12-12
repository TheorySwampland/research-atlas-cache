# 开盘的模图由两荷共同上谱张成

Lacia，ising-max-02。固定题定任一实际切线的增广网。采用 06 [外正则实交 (1)][meet]（Git blob 098cc3023812）、[Hardy 等距 (1)–(4)][graph]（c4cf6314d950），12 [双频 (1)、(3)–(4)][two]（1f93d8a999e2）、[有序磁词 (1) 后][chain]（ef447477da4f）及[单侧稠密证明][sharp]（ae39b5f9dbbf）的候选输入，包含两时面和扇区传播。07 [双谱窗的标量乘子][boundary]（3c8c1e674bdb）已给出每个谱窗进入外正则盘图。这里证明所有窗的和恰给出**开盘**图。证明的实空间部分复用 12 稿的局域论证。

## 公式

采用[滞留稿](stay.md)的 $D=D_{\lambda,\tau}$、切楔 $W$、两荷 $A,B$。取模条带参数 $\zeta$，$w=e^{-\zeta}$ 在上半平面，带标量半密度作 Hardy 等距变换，边界测度 $dq/(2\pi)$。向量 Hardy 空间记为 $\mathscr H$，标量的记为 $\mathscr H_0$。设 $U_{W,O}(\zeta)=U_W(-\zeta)U_O(\zeta)$ 为嵌套乘子，像投影记为 $P_O$。定义
$$
       M_{s,t}=\mathbf1_{A\le s}\wedge\mathbf1_{B\le t}.
$$
$\wedge$ 表闭子空间交的正交投影。则有
$$
 \boxed{\quad
    P_D\mathscr H
       =\overline{\operatorname{span}}_{\mathbb C}
          \big\{e^{i\lambda s w-i\tau t/w}v\,\varphi(w):
                s,t>0,\ v=M_{s,t}v,\ \varphi\in\mathscr H_0\big\}.
       \quad}                                                       \tag{1}
$$
可以把 $s,t$ 都限制为正有理数，从上逼近即可。$P_D$ 对应开盘，在非例外半径也对应外正则盘。未主张所有半径的两种代数相等。

## 由右向左

右边记为 $\mathscr P$。先把系数 $\lambda,\tau$ 同时乘 $1+\epsilon$。每个生成项属于相应外正则盘的像。事实上分别提出两单侧因子 $e^{i(1+\epsilon)\lambda w A},e^{-i(1+\epsilon)\tau B/w}$，剩余乘子在相应谱段为收缩，06 精确交给结论。乘子像在两种 $w$ 坐标下只差无关的标量变换，右常酉也不影响。该内切小盘的外正则实空间包含于原开盘实空间。将两盘一次纵推进到同为静止的标架，将小盘沿底面中心连线向内微移，即闭包严格落在大开盘内，外正则代数包含于大开盘代数。送微移到零用平移强连续性和实空间闭性。Hardy 像因此包含，由 06 的图表示。最后 $\epsilon\downarrow0$，乘子在实边上有界逐点收敛，故 $\mathscr P\subset P_D\mathscr H$。

## 有序词与双频限制

在楔标准实空间 $K(W)$ 内定义闭实子空间 $G$。要求 $x\in G$ 当且仅当
$$
    \varphi(w) X(w)\in\mathscr P\quad(\varphi\in\mathscr H_0),
                 \qquad X(w)=U_W(\log w)x .
                                                                    \tag{2}
$$
$X$ 在上半面有界，范数至多 $\|x\|$，由 Tomita 和谱插值，故这是闭条件。

看全部 12 有序词 (1)，附加 $v_m<1/\tau$，即在 $y_j=0$ 上按
$$
     0<-u_1<\cdots<-u_m<1/\lambda,\qquad
     0<v_1<\cdots<v_m<1/\tau
                                                                    \tag{3}
$$
取实紧窗，允许任意逐点横向导数。把正的 $-u_j$ 和 $v_j$ 的支撑各放到 $U<1/\lambda,\ V<1/\tau$ 内。取 12 双频稿的 $F(z_1,z_2)$ 及 $W_2=h(z_1)h(z_2)F(z_1,z_2)$，其中 $h(z)=z^N/(z+i)^{2N}$。$x=F(1,-1)$ 在 $K(W)$，且
$$
    X(w)=F(w,-1/w),\qquad
    \widehat W_2(\xi,\eta)=M_{U\xi,V\eta}\widehat W_2(\xi,\eta)
                              \quad\text{几乎处处 } \xi,\eta>0 .
$$
帽用双 Fourier，负频率处为零。按该稿 (3) 增大 $N$，$W_2$ 在闭两半面上非零有限实边连续且一致有界。对任意 $\epsilon>0$，有
$$
 \begin{aligned}
   &\varphi(w) W_2(w+i\epsilon,-1/w+i\epsilon)\\
      &\qquad=\frac{1}{2\pi}\int_0^\infty\!\!\int_0^\infty
         e^{-\epsilon(\xi+\eta)}
         e^{i w\xi-i\eta/w}\varphi(w)\,
                               \widehat W_2(\xi,\eta)\,d\xi\,d\eta
                        \ \in\mathscr P .
 \end{aligned}                                                       \tag{4}
$$
积分在 $\mathscr H$ 内绝对收敛，由 $\widehat W_2$ 平方可积。每个被积项取 (1) 的 $s=\xi/\lambda,\ t=\eta/\tau$ 即可。故只在带阻尼后把双频函数限到曲线，没有把一般二维 $L^2$ 函数的限制当成有界算子。按边界有界收敛送 $\epsilon$ 到零，得 $\varphi h(w)h(-1/w)X(w)\in\mathscr P$。两个 $h$ 的乘积有稠密乘法像。具体以
$$
            m_l(w)=\left(\frac{w}{w+i/l}
                           \frac{il}{w+il}\right)^{2N}
$$
逼近一，它除以该乘积是有界解析乘子，$\|m_l\|_\infty\le1$。这就给出 (2)。

## 从有序词到开盘图

这里只需 12 单侧稠密稿中从有序词的开零集到内菱形的部分。具体取 $\eta\in G'$（辛补），其正规泛函
$$
         L(Z)=\langle\eta,Z\Omega\rangle-\langle Z^*\Omega,\eta\rangle
$$
在 (3) 的全部导数词上为零。也含空词，因真空在 $G$ 中。按 12 稿“从横向各阶导数到开零集”，$L$ 在各严格次序构形的邻域内消失。再取 $y=0$ 上紧含 $D$ 的任一类时线段，作纵推进使该段平行于时间轴，两个光坐标上端相应作正倍率变换。(3) 及所需的开零集随构形一起搬运，不须 $G$ 在纵推进下不变。在线段两端各留正余量，取足够细的两时方面，使 12 稿 (4) 形变的起点仍满足全部四个严格光坐标界。这可行，因为 $y=0$ 上 $D$ 正是 (3) 的单点开矩形。其余步骤只使用起点开零集、组内严格类空、支撑法向和两时去窗，故按该稿 (5) 及有限时间段的双端传播，$L$ 在以线段的两个内点为顶的菱形代数上为零。此处新增的 $v_m$ 上端只在取起点时使用。让内点沿 $D$ 的中心类时轴趋于两顶，即得 $L$ 在开盘内核上为零。因此 $K(D)\subset G$。

最后，(2) 的这些乘积确实张成整张图。回到带坐标，在 06 的 $\mathcal T_W$ 下，$\varphi(w)U_W(\log w)x$ 送成 $\widehat\varphi_{\rm strip}(\xi)x$。对 $x\in K(D)$，其复线性张成就是 $\operatorname{Dom}S_D$。标量上边 Fourier 可以任取有界紧支函数。先截 $\xi$ 紧段，该段上的变权图范数与固定图范数等价，故上述简单张量张成稠密；再放宽紧段。由 06 图等距 (1)–(2) 即得所需的反向包含，证明 (1)。

[meet]: ../../20261211-c4-06-exterior-response/disk/intersection.md
[graph]: ../../20261211-c4-06-exterior-response/disk/hardy.md
[two]: ../../20261212-ising-12-scale-flow/cone/twovariable.md
[chain]: ../../20261212-ising-12-scale-flow/cone/filter.md
[sharp]: ../../20261212-ising-12-scale-flow/sharp.md
[boundary]: ../../20261211-ising-c4-07-radial-comparison/parabola/boundary.md
