# 窄比值区间的一步磁荷运动

与[局部控制](window.md)配套。本页使用同端 skeleton 的[理想参数读数](../skeleton/switch.md)、[驻点更新 (1)–(10)](../skeleton/saddle.md)及[导数方差的校准](../skeleton/curve.md)。假定[首差 (1)](escape.md)，即 $m\ge2$，$Q_X$ 与 $Q_{\rho Y}$ 在一枚固定立方上匹配到 $2m-1$ 阶而下一奇阶不同。本文的 $X,Y$ 均指拉回单位立方的场。所有证明保留上游的候选状态。

## 两种小量

令 $\delta>0$ 充分小，$q=1+\delta$，$\eta=\delta^{m-1}$。在一个**固定紧区间** $I$ 内取参数 $z$。旧读数是一族 $g_z$，两磁荷为 $a(z)=\ell_X(g_z)$、$b(z)=\lambda\ell_Y(g_z)$。写
$$
       w=\rho a+b,\qquad r=\frac{b-\rho a}{\eta}.
$$
假定 $w,r$ 有任意所需固定阶一致光滑界，$-w'$ 有固定正下界，且
$$
   r'=z w',\qquad
     a'=\frac{1-\eta z}{2\rho}w',\qquad b'=\frac{1+\eta z}2 w',
                   \qquad R_z=b'/a'
                         =\rho\,\frac{1+\eta z}{1-\eta z}.           \tag{1}
$$
$R_z$ 在本页只表示比值。取有限等体积小胞 $D_i$，$\mu_i=|D_i|$，两场胞平均 $X_i,Y_i$。按[参数读数 (2)](../skeleton/switch.md)，一次复制给理想输入
$$
       G_i(z)=Z_i(z)+\sqrt\delta\, S_i(z),\qquad
                        S_i(z)=a(z)X_i+b(z)Y_i .
$$
独立高斯曲线 $Z_i$ 满足[驻点稿 (1)](../skeleton/saddle.md)，一阶方差 $H(z)/(q\mu_i)$，其中
$$
     H=(1+\theta) V_0,\qquad
                   V_0=d_X a'^2+d_Y b'^2,\qquad \theta>0
$$
取固定小常数。$d_X,d_Y$ 为两份常窗方差。二阶方差和三阶弱导数的多项式界均按驻点稿。$H$ 有统一正下界，因 $z$ 已按 $\eta$ 放大。

记 $\Phi=\Phi_0+\delta c(z)\sum_i\mu_i p_i$ 为该稿势，$h=\nabla_\mu\Phi_0$ 对 $p_i\sim N(0,H/\mu_i)$ 中心化，$\Phi_0,c$ 紧支于参数区间内部。内积取
$$
            \langle h,k\rangle=E\sum_i\mu_i h_i k_i
$$
于这一高斯律。$W_i=\sqrt{\mu_i/H}\,p_i$ 是标准白噪声对应的正交坐标。用[系数稿 (1)](coefficient.md)的 $T_X,U,D,\kappa,\zeta$，帽号表示每一空间槽都投到固定小胞常数。定义向量函数，$y\in D_i$，
$$
  \mathcal R_{z,i}(W)=
         \frac{4z}{6(1+\theta)D}\,
                         I_2[\widehat T_X(y;\cdot)]
       +\frac{1}{(2m+1)!(1+\theta)^m D^m}\,
                         I_{2m}[\widehat U(y;\cdot)] .              \tag{2}
$$
$I_l$ 按方差 $l!$ 倍张量平方范数定单位。

给 $G$ 作[驻点稿 (3)](../skeleton/saddle.md)的极大极小与奇部，作正磨光。以新尺度乘回读数，算得两磁荷，再按 (1) 前的变换记成 $\bar w,\bar r$。则有下列 $C^2(I)$ 中一致成立的展开，
$$
 \boxed{\begin{aligned}
     \bar w-w
        &=\delta^2(B+c w')+O(\delta^3),\\
     \bar r-r-z(\bar w-w)
        &=\frac{\delta^2 w'}2
                    \left(\|h\|^2-\langle h,\mathcal R_z\rangle\right)
                                               +O(\delta^3).
 \end{aligned}}                                                     \tag{3}
$$
$B$ 是确定的光滑函数，取 $c=0$ 时第一行二阶系数，只依赖当步固定的 $H,S,\Phi_0$ 和分区，在 $\Phi_0$ 恒为零的开区间上为零。所有常数允许依赖固定光滑界、区间、分区及驻点稿的二阶方差界。

第二行已经除过 $\eta$。若分别给两个未经缩放的磁荷 $O(\delta^3)$ 误差再相减，不能得到它。下文先在**同一**势值上同时展开两磁荷，使全部低阶匹配都可以使用。

## 用势的变化去掉未知的二阶方差

设 $\mathcal U(z;G)$ 是驻点奇部，$L(z;G)=\sum\mu_i G_i(z)$。把势乘上 $0\le s\le1$，记相应的驻点坡度为 $p_s$。在[驻点稿](../skeleton/saddle.md)的好事件上，
$$
        \mathcal U-L=\delta\int_0^1\Phi(z,p_s)\,ds,\qquad
                  (p_s)_i=G_i'(z+\delta s\nabla_{\mu,i}\Phi(z,p_s)).
                                                                    \tag{4}
$$
由该稿 (3) 两个 Legendre 变换对 $s$ 求导即可，最优点的变动项由驻点条件消去。$s=0$ 时移动为零。好事件和所有估计对 $s\in[0,1]$ 一致。

给定两场的胞平均，考虑 (4) 右侧对高斯曲线的期望。在该稿 (8) 的积分中，被积函数只读 $p$，行列式对每个二阶导数至多一次。条件均值只由 $H,H'$ 和 $S_i$ 决定。故在取均值时可将各高斯曲线的导数换为
$$
          \widetilde Z_i'(z)=\sqrt{H(z)/(q\mu_i)}\,W_i ,
$$
同一个 $W_i$ 用于所有 $z$。具体地，用两份输入分别套用驻点稿 (7)–(8)，其主积分相同，不要求替身二阶方差等于原方差。坏事件与替换误差在值上是任意幂小，先对胞平均和高斯共同积分。对任一磁荷也成立，因为固定立方上的磁荷有有界代表。$\mathcal U-L$ 的振荡估计不读曲线的初始常数。

在此替身上，计算固定阶展开只需普通光滑函数。更明确地，引入独立的小参数 $t$ 替代 (4) 的移动幅度及式外的 $\delta$，把 $S_i$ 前的 $\sqrt\delta$、$q$ 和势中 $\delta c$ 暂时固定。按 $t$ 在零处展开后取 $t=\delta$，得
$$
       \mathcal U-L
          \ \sim\ \delta\Phi(z,G')
             +\frac{\delta^2}2\sum_i\mu_i G_i''
                           (\nabla_{\mu,i}\Phi(z,G'))^2
             +\sum_{n\ge3}\delta^n L_n .                           \tag{5}
$$
这里 $\sim$ 只用于上述替身的期望展开。$L_n$ 只读 $G',\ldots,G^{(n)}$ 和势，不读 $G$ 的常值。第二项由 (4) 的 $s$ 积分给系数 $1/2$。各固定阶系数及其所需参数导数由固定多项式增长函数控制。可截到 $m+3$ 阶，余项的高斯及场均值为 $O(\delta^{m+4})$，也可再多截若干阶。证明可在好事件上对压缩方程求导，$0\le t\le\delta$ 时逆矩阵范数至多二。替身全部固定阶导数的上确界有任意固定矩，坏事件始终先以任意高次幂去掉。对 $z$ 求至预定阶时也可先在同一好事件用光滑解求导。

磨光用[驻点稿 (10)](../skeleton/saddle.md)，宽度取 $\delta^{m+10}$。任意幂小的替换误差虽未对 $z$ 求导，磨光后多付两次宽度倒数仍为任意幂小。对替身的光滑主项与 Taylor 余项，磨光不放大 $C^2$ 误差。取实际磁荷时还要除以 $\sqrt\delta$，对第二行再除 $\eta$，这也是选择上述宽度和截断阶数的原因。该稿关于二阶方差与磨光的同一估计仍成立，三阶导的多项式次数可固定为只依赖 $m$ 的大数。

## 低阶消去

$\bar w-w$ 按 $\delta^{-1/2}(\rho\mathcal L_X+\mathcal L_Y)$ 作用于 (5) 计算，第二行用
$$
          \frac{\mathcal D_z}{\eta\sqrt\delta},\qquad
          \mathcal D_z=(1-\eta z)\mathcal L_Y
                                   -\rho(1+\eta z)\mathcal L_X .
$$
分母外的常权复制在两份磁荷中恰好保持旧值。对 (5) 的各固定项再按信号幅度 $\sqrt\delta$ 展开，保留到 $2m+2$ 次即可。偶次项由磁荷翻号奇消失。对 $1\le h<m$，在 $(X+R_zY)$ 的 $2h+1$ 个线性读数的任何乘积上，$\mathcal D_z$ 的作用是 $O_{C^2}(\eta)$。事实上
$$
    \mathcal D_z=-\rho(1+\eta z)
                  (\mathcal L_X-R_z^{-1}\mathcal L_Y),
$$
而[投影稿 (2)](../skeleton/projection.md)中的差张量在 $R_z=\rho$ 时由低阶匹配为零。对固定胞指标可先在张量二范数中逼近。$R_z-\rho=O_{C^2}(\eta)$。每个 $S_i^{(l)}$，$l\ge1$，都是 $X_i+R_zY_i$ 的有界光滑倍数加上 $O(\eta)$ 系数的 $Y_i$。故同一消去适用于这些导数的低阶乘积，含一次项。特别地
$$
           \mathcal D_z S_i'=0,\qquad
                  \mathcal D_z S_i''=\eta w' .
$$
后一式由 $r''-zw''=w'$ 得到。

因此 (5) 中 $n\ge3$ 各项给第二行至多 $O(\delta^3)$。低阶信号的 $O(\eta)$ 抵消分母，更高阶信号至少另带 $\delta^m$。$n=2$ 时，作用在两个坡度因子的线性项为零，作用在 $G_i''$ 上恰给
$$
                       \frac{\delta^2}2 w'\|h\|^2 .
$$
此处从 $q$ 换到一、从势换到 $\Phi_0$ 只损 $O(\delta^3)$。$n=2$ 的其余项同样是 $O(\delta^3)$。第一行不带 $\eta$ 的分母。$n=1$ 的一次信号项由 $h$ 的中心化消去，$q$ 与一之差只贡献二阶系数，偏移 $\delta c$ 贡献 $\delta^2 c w'$。其余至二阶的贡献定义 $B$，得到 (3) 第一行。

## 首个和末个混沌

余下计算 $n=1$ 对第二行的贡献。在固定胞坐标上给 $G_i'$ 的高斯部分加 $\sqrt\delta S_i'$，按高斯平移公式取各阶。记
$$
       \mathcal A_{r,l}=
       D^l\big[(Q_X-Q_{rY})(f)\,E e^{X(f)+rY(f)}\big]_{f=0}.
$$
写 $\Gamma_1=a'/\sqrt H$，则把 $q$ 暂取一后，保留的表达式为
$$
 -\rho(1+\eta z)a'\,\delta
       \sum_{h_1=1}^m
            \frac{\delta^{h_1}\Gamma_1^{2h_1}}{\eta(2h_1+1)!}
       \left\langle h, I_{2h_1}[
            \widehat{\mathcal A}_{R_z,2h_1+1}(y;\cdot)]\right\rangle .
                                                                    \tag{6}
$$
为核对系数，标准高斯坐标的平移向量是
$\sqrt\delta\,\Gamma_1(\sqrt{\mu_i}(X_i+R_zY_i))_i$。将第 $2h_1+1$ 阶混沌中一个槽与势的一次导数作分部积分，产生 $\sqrt H\,h_i$ 及相应的空间体积权，故总因子 $\sqrt H\,\Gamma_1^{2h_1+1}=a'\Gamma_1^{2h_1}$。这里是对完全对称的核移动指定一槽，阶乘仍为 $(2h_1+1)!$。恢复 $q=1+\delta$ 会把 $\Gamma_1^{2h_1}$ 乘 $q^{h_1}$，并改变 $h$ 的高斯输入一个 $O(\delta)$ 的量。因低阶消去，这些改动总共只付 $O_{C^2}(\delta^3)$。偏移势是线性的，没有更高混沌。

$h_1=1$ 时差张量为 $4\eta z T_X+O_{C^2}(\eta^2)$。$1<h_1<m$ 时差张量为 $O_{C^2}(\eta)$。$h_1=m$ 时为 $U+O_{C^2}(\eta)$。用
$$
       \Gamma_1^2=\frac1{(1+\theta)(d_X+R_z^2 d_Y)},\qquad
           -\rho(1+\eta z)a'=-\tfrac12(1-\eta^2 z^2)w'
$$
代入 (6)，得 $-\delta^2 w'\langle h,\mathcal R_z\rangle/2+O_{C^2}(\delta^3)$。这与 $n=2$ 的项一起给出 (3) 第二行。这里要求 $m\ge2$，从而 $\eta\le\delta$。
