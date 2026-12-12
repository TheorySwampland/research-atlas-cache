# 真面能量中的标量动量与严格二次矩

沿用[单点能量与高度](gram.md)的空间 $\mathcal H_z$、$Q_z(t)$ 及全部候选输入。另用 t13t 的[刚体通量 (1)、(8)][flux]与[质量谱 (4)–(7)][mass]。与 c4-07 [真磁端重心 (1)][magnet]相比，本页用应力迹在真面的能量，允许交叉配对变号。以下 $z$ 为二维真面位置，$p$ 为水平动量，$t>0$ 为高度。证据范围同[入口](README.md)。

## 非尺度的严格代价

先固定一枚切线 $X$，$e_z^X$ 为真面在 $z$ 处的法向能量密度。取 $d\nu(m)=d\rho_0(m)/2=m^{-3}d\eta_X(m)$，于是 $\nu((0,r])\le C r$，且
$$
     k_X(t)=2\pi\int_t^\infty r b_X(r)\,dr
         =\int_{(0,\infty)}m^3 e^{-tm}\,d\nu(m).
$$
置 $E_p=\sqrt{m^2+|p|^2}$，$\Theta_t=\Theta(0,t)$。则有非负余量
$$
 \begin{aligned}
   J_X(t)&=\int |z|^2 e_z^X(\Theta_t,\Theta_t)\,d^2z,\\
   L_X(t)&= t^2\int\frac{d^2p}{(2\pi)^2}\int
                \frac{|p|^2}{E_p^2}m^4 e^{-2tE_p}\,d\nu(m),\\
   \boxed{\quad J_X(t)-L_X(t)\ge0 .\quad}                            \tag{1}
 \end{aligned}
$$
等号对每个 $t>0$ 都成立，当且仅当 $X$ 有尺度律。特别地，若 $X$ 无尺度律，则在一段正高度上严格。末节用[权稿 (1)–(3)](weight.md)推出，若 Comparator C 失败，同一非尺度轨道测度对每个 $t>0$ 满足
$$
  \boxed{\displaystyle
       \int J_X(t)\,d\mu(X)>\frac{3}{224t^5},\qquad
       \int\!d\mu(X)\int e_z^X(\Theta_t,\Theta_t)\,d^2z
                                 =\frac{3}{64t^7}.}                 \tag{2}
$$
故把此联合正测度归一化，位置的均方半径严格大于 $2t^2/7$。尚无相反上盖。

## 单点空间中的全部动量

取 $z=0$，在 $\mathcal H_0$ 的复化中，内积约定第一槽线性，记
$$
 V_t(p)=\int e^{ip\cdot x}[\Theta(x,t)]_0\,d^2x,
      \qquad N_t(p)=\int e^{ip\cdot x}[T_{33}(x,t)]_0\,d^2x .
$$
按[单点能量稿 (4)](gram.md)两积分绝对，且 $V_t$ 是关于 $p$ 的一阶 $L^2$ Sobolev 向量。事实上 $\|[\Theta(x,t)]_0\|\lesssim_t (1+|x|)^{-3}$，乘 $|x|$ 后平方可积。由[同稿 (6)](gram.md)的水平平移算法，加相位 $e^{ip\cdot(x-y)}$ 后，在同一动量有
$$
 \begin{aligned}
  \langle V_t(p),V_s(p)\rangle
          &=\int m^4 e^{-(t+s)E_p}\,d\nu(m),\\
  \langle N_t(p),V_s(p)\rangle
          &=-\frac{|p|^2}{2}\int m^2e^{-(t+s)E_p}\,d\nu(m).
 \end{aligned}                                                      \tag{3}
$$
第一行由[质量谱 (7)][mass]对正时间距离取负导，产生因子 $E_p$。第二行在 (4) 收缩第二对应力指标之迹，自旋二部分消失，标量部分有 $L_{33}=|p|^2$ 及 $\sum_i L_{ii}=2(|p|^2+u^2)$。在正时间距离先对 $u$ 逆变换，分子在 $u=iE_p$ 的值给出 $-2m^2$，多项式商只支在零高度差。两条均以反射后两点距离 $s+t$ 计算。

存在从 $L^2(\nu)$ 到同一个 $\mathcal H_0$ 的复线性等距嵌入 $W_p$，满足
$$
     V_t(p)=W_p\phi_{p,t},\qquad
     \phi_{p,t}(m)=m^2 e^{-tE_p},\qquad
     W_p^*N_s(p)=-\tfrac12 |p|^2 e^{-s E_p}.                        \tag{4}
$$
因 $\nu$ 在正半轴，$m\mapsto E_p$ 单射，$\phi_{p,t}$ 取正有理 $t$ 即线性张成稠密子空间。确实对正交补中的函数先乘 $m^2 e^{-E_p}$ 作有限测度，再按 $e^{-E_p}$ 推到 $[0,1]$，所有多项式积分均零。由 (3) 得 (4)。$W_p$ 强连续，因为在固定 $p_0$ 取上述稠密族，$V_t(p)$ 及 $\phi_{p,t}$ 都连续，且 $W_p$ 等距。记 $\Pi_p=W_p W_p^*$。由[单点能量稿 (1)](gram.md)的积分表示，
$$
                         Q_0(t)=W_0(e^{-tm}).                        \tag{5}
$$

## 一次空间权锁定投影内导数

对两枚高度分别为 $t,s$、水平位置为 $x,y$ 的迹点，按[刚体通量][flux]的仿射法向速度计算，有
$$
  \int z_j e_z(\Theta(x,t),\Theta(y,s))\,d^2z
    =\frac{s x_j+t y_j}{s+t}
                \int e_z(\Theta(x,t),\Theta(y,s))\,d^2z .           \tag{6}
$$
确实右端最后一项为 $-\partial_t b_X(\sqrt{|x-y|^2+(t+s)^2})$，左端在同一标量核上用 $-x_j\partial_t+t\partial_{x_j}$，得 (6)。对迹壳代表使用旋转时，要令该代表连同局部壳一起旋转。其与外读数的配对就是旋转后的迹点配对。也可以先用支在点附近的径向光滑应力窗，通过[分离 Ward][contact]在支撑邻域作刚体微分，再送至点。仿射权在此应用的绝对可积性由 (4) 型位置上盖得到。

对几乎每个 $p$，
$$
  \boxed{\quad
       \Pi_p\partial_{p_j}V_t(p)=W_p\partial_{p_j}\phi_{p,t},
       \qquad \partial_{p_j}\phi_{p,t}=-\frac{t p_j}{E_p}\phi_{p,t}.
       \quad}                                                       \tag{7}
$$
事实上在 (3) 左侧仅对第一向量求导，积分带 $ix_j$。严格做法是在双积分中用任意 Schwartz 动量测试，先截断 $x,y$，然后去截断。Fourier 变换的测试对 $x-y$ 快降，而在 $x\simeq y$ 的大半径处，两枚向量范数之积为 $O_t((1+|x|)^{-6})$，足以处理一次权。在动量一侧用 $H^1$ 及 $L^2$ 的强收敛传递。现在令 $r=x-y$，平移第一枚插入至零，第二枚在 $-r$，能量位置变为 $-x$。由 (6) 对能量位置积分，把 $i x_j$ 换成 $i t r_j/(t+s)$。于是
$$
   \langle\partial_{p_j}V_t,V_s\rangle
       =\frac t{t+s}\partial_{p_j}\langle V_t,V_s\rangle
       =\langle \partial_{p_j}\phi_{p,t},\phi_{p,s}\rangle .
$$
对正有理 $s$ 共用满测集，即为 (7)。这里无需 $W_p$ 在算子范数下可微。

由水平平移及 Plancherel，
$$
  \boxed{\displaystyle
    J_X(t)-L_X(t)=\sum_{j=1}^2\int
           \|(1-\Pi_p)\partial_{p_j}V_t(p)\|^2\frac{d^2p}{(2\pi)^2}.} \tag{8}
$$
这是 (1)。$J_X(t)$ 连续可由共同壳上点插入的连续性和平方可积的加权包络得到，$L_X(t)$ 是普通积分，故差连续。

## 等号迫使嵌入不动

现假设 (1) 在所有高度取等。由 (7)–(8) 有弱微分公式 $\partial_{p_j}V_t=W_p\partial_{p_j}\phi_{p,t}$。右端关于 $p$ 连续，因为 $W_p$ 强连续，所以是强 $C^1$ 微分。对整数 $k\ge1$，同样有
$$
   \partial_{p_j}(W_p E_p^{-k}\phi_{p,t})
              = W_p\partial_{p_j}(E_p^{-k}\phi_{p,t})
                                   \quad (|p|>0).                 \tag{9}
$$
这里 $E_p^{-k}$ 为质量变量上的乘子。将左侧未微分的向量写成 $\int_0^\infty a^{k-1}V_{t+a}(p)\,da/(k-1)!$，在离原点正距的紧集上由 (7) 和等号所得的指数尾可微分，给出 (9)。

固定 $p_0\ne0$，在其小邻域上 $|p|\ge b>0$ 且 $\delta(p)=|p_0|^2-|p|^2$ 满足 $|\delta|<b^2/4$。对每个 $t>0$ 展开
$$
      \phi_{p_0,t}=\phi_{p,t}
         \exp\!\left[-t\sum_{j\ge1}\binom{1/2}j
                               \delta(p)^j E_p^{1-2j}\right] .
$$
右边由 (9) 所用向量乘可微系数而成。展开指数和括号内级数后，乘子级数及其关于 $p$ 的一阶导数皆按上确界范数局部绝对一致收敛，因为 $|\delta|/E_p^2\le1/4$，各导数只多付次数乘固定常数。故用 (9) 逐项求导有 $\partial_{p_j}(W_p\phi_{p_0,t})=0$。由稠密性知 $W_p$ 局部恒定，穿孔动量面连通且在原点强连续，故 $W_p=W_0$ 对全部 $p$。

## 从接触配对消去迹

取紧支光滑 $g$，其支撑与能量位置零隔开。对 $s,t>0$，(4)–(5) 给
$$
 \left\langle\int g(x)[T_{33}(x,s)]_0\,d^2x,Q_0(t)\right\rangle
  =-\tfrac12\int\frac{d^2p}{(2\pi)^2}\,\widehat g(p)|p|^2
                              \int e^{-s E_p-tm}\,d\nu(m).
$$
可先取实 $g$ 并用 $\widehat g(p)=\int e^{-ip\cdot x}g(x)\,d^2x$。$s\downarrow0$ 时内积分上盖为 $C/t$，不再依赖 $p$，极限等于 $\tfrac12\Delta g(0)\int e^{-tm}d\nu(m)=0$。左边趋于 $\langle G_0(g),Q_0(t)\rangle$。平移后[单点能量稿 (9)](gram.md)即得 $H_X(t;f,g)=0$ 对所有分离面权和每个正高度成立。

按[法向一次矩稿][first]的 $H_X''$ 表示，[前稿](moment.md)所记的 $B_X(t,d)$ 在 $d>0$ 上为零。对几乎处处 $t>0$ 用[伸缩通量 (6)][trace]的极坐标式
$$
     0=-\int_0^\infty d^3 B_X(t,d)\,dd
                     =2\int_t^\infty(r-t)r b_X(r)\,dr .
$$
由 $b_X\ge0$ 及连续性得它在正半轴为零，故[迹判据][criterion]给本切线的尺度律。反之有尺度律时 $\nu=0$，由 (3) 和 Plancherel 得 $V_t=0$，(1) 两项皆为零。这里使用的是单条切线上的 (9)，没有把轨道平均的取等条件加给每条切线。

## 常数与轨道

由[可积上盖 (3)](weight.md)及[能量位置上盖 (4)](gram.md)，$J_X(t)\le C t^{-5}D(\sigma_{\log t}X)^2$，故 (8) 可对 $\mu$ 积分。按 $\int k_X(s)\,d\mu(X)=\pi/(2s^4)$ 及 Laplace 唯一性，有
$$
                      \int d\nu_X(m)\,d\mu(X)=\frac\pi{12}\,dm.
$$
故 $L_X(t)$ 的平均为
$$
 \frac{\pi t^2}{12(2\pi)^2}
     \int_{m>0,\,p\in\mathbb R^2}
           \frac{|p|^2}{E_p^2}m^4e^{-2t E_p}\,d^2p\,dm
       =\frac3{224t^5}.
$$
具体把 $m$ 当第三轴，角积分 $2\pi\int_0^1(1-u^2)u^4\,du=4\pi/35$，径向积分 $6!/(2t)^7$。总能量积分去掉 $t^2|p|^2/E_p^2$，角积分为 $2\pi/5$，给出 (2) 第二项。

积分的严格性另需一步。由相似换元，$J_X(t)-L_X(t)=t^{-5}(J_{\sigma_{\log t}X}(1)-L_{\sigma_{\log t}X}(1))$。这里对质量测度用 $\nu_{\sigma_{\log t}X}=t(m\mapsto tm)_*\nu_X$，由 $k$ 的换元即得。若 (2) 首式有一个正高度取等，由不变性及 (1)，几乎每条切线在全部正有理高度取等，连续性给全部高度。前节将其迫入尺度不动点集，与 $\mu$ 在非尺度开集上非零矛盾。故有严格下界。

本页识别了真面能量重心没有读到的一份非负二次矩余量。它不排除该余量确实严格正，也未证明任何未归一原格矩的极限。

[flux]: ../../../20261211-conformal-locality/choice/comparison/flux.md
[mass]: ../../../20261211-conformal-locality/choice/comparison/mass.md
[magnet]: ../../../20261211-ising-c4-07-radial-comparison/shell/bridge.md
[contact]: ../../../20261211-conformal-locality/stress/contact.md
[first]: ../../../20261211-ising-c4-05/energy/moment.md
[trace]: ../../../20261211-ising-c4-05/energy/trace.md
[criterion]: ../../../20261211-conformal-locality/stress/trace.md
