# 两种任意宽度的窄团和方差

Lacia。对一条实际切线 $X$ 工作。用 02 [单团 (2)、(4)–(6)][cluster]、[点位选择 (2)][select]及本端[四个守恒读数](capture.md#将四枚读数移到输出)、[内段 (2)–(3)](interior.md)、[中点稿的测试类](focus.md#可用的波)和各自的候选输入。未假定磁二点为幂。这里用 $h$ 表一个位置窗半径，另记
$$
            m(l)=\sqrt{l K_X(l)},\qquad
     c\,(r/l)^{\delta_-}\le m(l)/m(r)\le C(r/l)^{\delta_+}
                  \quad (0<l\le r),\quad 0<\delta_-\le\delta_+<1/4 .
$$

## 结论

设开段缺陷 $D_X$ 不恒为零，给定两点分布 $p_{r,w}$ 的任一非空开参数片，$r>0,\ 0<w<1$。取左侧为指定的一团，右侧版本作横反射。可在开片内取小紧盒，左位置 $-rw$ 在负开段 $I$，右位置 $(1-w)r$ 在正开段 $J$，两权与零隔开。取 $0\le\theta\le1$ 光滑紧支，在 $I$ 邻域为零，在 $J$ 邻域为一，$|\theta'|^2\le C\theta(1-\theta)$。对内部位置概率 $p$ 记
$$
 \begin{gathered}
    W=p(\theta),\quad B=p(x\theta),\quad Q=p(x^2),\qquad
    u=-B/(1-W),\quad z=B/W,\qquad
    V=Q-(1-W)u^2-Wz^2 .
 \end{gathered}
$$
只在 $W$ 和 $1-W$ 均有固定正下界处使用。取紧盒略加大仍在开片内，称此条件及 $u\in I,z\in J$ 为 $K$，参数按 $(z-u,W)$ 读。可以把 $I,J$ 和开片预先取任意小。固定任意小常数 $e>0$。

存在固定 $C,c>0$ 和中点稿的零自旋迹波 $v\in\mathcal V_\ell$，对**全部** $0<h\le\sigma\ll1$ 有
$$
 \boxed{
 \begin{aligned}
  {\cal U}_{h,\sigma}
    &=\{p\in K,\ V\le C\sigma^2,\
          \exists t\in I:\ |t-u|\le C(\sigma^2+h),\quad p((t-h,t+h))\ge(1-e)(1-W)\},\\
       \|\mathbf1_{{\cal U}_{h,\sigma}} v\|^2
    &\ \ge\ \frac{c}{m(h)^2m(\sigma)^2}.
 \end{aligned}}                                                     \tag{1}
$$
同一结论也适用于剪切波 $Z$ 在该正长度紧片的限制。对 $K$ 中的谱点，按 $1-\theta,\theta$ 分配两团，有 $W_2(p,p_{z-u,W})\le\sqrt V$。式中中心误差 $C(\sigma^2+h)$ 比只用方差所得的 $O(\sigma)$ 更小。特别在 $\sigma^2\le h$ 时可以直接取左团质心 $u$，半径改为 $C'h$。中心可限为有理数，因无原子，在证明中将 $e$ 减半并把常数 $C$ 略增即可。两种宽度无需满足幂次关系。并未把左团的**整份**方差压到 $h^2$，只要求其任意固定比例的质量集中到半径 $h$。这与[两种方差宽度](unequal.md)的结论不同。

## 外磁腿

用 02 单团的三个横窗，分别是磁点 $y$、加回的横质心 $Y$、另一磁腿横质心 $Y'$，留 $y<Y<Y'$ 及固定余量。输入、输出的纵频 $b,b'$ 分别取固定正紧段，$0<b'<b$ 严格隔开，$b'/b$ 在目标权窗内。输入、输出取
$$
        \xi=i(b,Y)v,\qquad
        \psi_\sigma=j(b',Y')J\widehat\gamma(\sigma M),
$$
$i,j$ 光滑紧支，$J$ 在此表示单磁嵌入。$\gamma$ 为光滑实偶函数，支在 $(-1,1)$，积分一。可取实光滑紧支的点窗 $l$，使
$$
 \left|\int l(y)\langle\xi,\phi(0,0,y)\psi_\sigma\rangle\,dy\right|
                \ge c_1>0,\qquad
 \|\psi_\sigma\|+\sigma\|K_*\psi_\sigma\|\le C m(\sigma),
       \qquad \mathbf1_{\Lambda'\le\sigma}\psi_\sigma=\psi_\sigma ,
                                                                    \tag{2}
$$
其中 $K_*^2=k^2+M^2$，$\Lambda'$ 为输出内长度。确实先在缺陷同号的小开片用 02 单团 (4)–(5)。裸双磁配对只需保留该紧片的非零性。由内段 (2) 在零热时的正负图配对，可按中点稿 (5) 的稠密性把稳定截断的迹波换成一枚固定 $v$。此处不需要先乘内部截断，因为裸双磁配对只读精确两点，固定截断在全部所选几何上为一。也可直接保留稳定截断来证 $Z$ 版。由内段 (3) 缩紧横窗和输入 $b$ 窗后，$b'$ 可限在指定小段，负转移 Fourier 窗可在所用差集上为一。因而普通点型配对适用。右槽在该稿的负图中收敛到裸腿，给第一式。另两式由[磁谱及长度支撑 (1)–(2)](../light/scalar.md)和固定横窗给出。且 $\xi\in\operatorname{Dom}K_*^2$，所需常数与 $h,\sigma$ 无关。

## 磁点精确选择

取 $0\le\alpha\le1$ 光滑紧支于 $(-1,1)$，$\alpha(0)=1$。对每个固定 $y$ 记
$$
    L_y=b\,p(\alpha((Y+x-y)/h)).
$$
用实光滑乘子 $P_y$，由下列平台相乘构成。

* 在输入的 $W,B,Q$ 上选 $K$ 内的平台，以及 $V/\sigma^2$ 的固定紧支平台，后者在 $[0,C_2]$ 上为一。
* 将 $|u+Y-y|$ 限在 $C(\sigma^2+h)$ 内，平台在该宽度的一半内为一。
* 在 $L_y/b-(1-e)(1-W)$ 上用一枚固定下截断，非正处为零，在 $e\inf_K(1-W)/2$ 以上为一。

可使逐个 $y\in\operatorname{supp}l$ 都有
$$
              \langle\xi,\phi_y\psi_\sigma\rangle
                 =\langle P_y\xi,\phi_y\psi_\sigma\rangle .
                                                                    \tag{3}
$$
这里 $P_y$ 中的 $\theta$ 是内部剖面。移槽时取实验室坐标。对每个固定 $y$，取 $b$ 和 $Y$ 的小光滑盒分割输入，按盒中的中心 $Y_0$ 对剖面使用 $g(t)=\theta(t-Y_0)$ 及 $t g(t)$。守恒量为 $b(p(g(Y+x))-g(y))$，另两个读数对应 $t,t^2$。如两槽守恒值相同，则输入在这四枚实验室读数上的数值恰与
$$
                 (1-w')\delta_y+w' p'_{\rm lab},
           \qquad w'=b'/b,\qquad
             \int(t-Y')^2dp'_{\rm lab}\le\sigma^2
$$
一致。特别 $Y=(1-w')y+w'Y'$。在 $Y_0=Y$ 时，输入 $W=w'+O(\sigma^2)$，$(u,z)$ 靠近 $(y-Y,Y'-Y)$，且 $V\le C_3\sigma^2$，用 $y,Y'$ 作两团候选中心即可。左质心还有 $|u+Y-y|\le C_4\sigma^2$，因为 $1-\theta(t-Y)$ 在 $Y'$ 的固定邻域中为零，其支撑上 $|t-y|\le C|t-Y'|^2$。这正好保证第二个平台留有严格余量。$Y_0$ 与 $Y$ 相差 $\epsilon$ 时，对应内部两个有界读数另付 $O(\epsilon)$，在紧盒内传给 $V$ 也只付此阶。对每个固定 $\sigma$ 取 $\epsilon\ll\sigma^2$ 即可。

再加读数 $b-L_y$，它由 $1-\alpha((t-y)/h)$ 得到，在磁点严格守恒。输出侧此读数至多为 $b'$，从而输入 $L_y/b\ge 1-w'$。故第三个平台也有严格余量。取 $C_2>C_3+1$，依[四读数的移槽证明](capture.md#将四枚读数移到输出)，对每个盒插入这五个守恒量的光滑紧支函数，分开输出紧集与输入 $1-P_y$ 所能读到的闭集。若输入的 $Q$ 无界，由 $t^2$ 读数及外紧窗知不会靠近输出紧集。有限相加得 (3)。这些辅助函数的导数无须一致估计。这里只用守恒量与输出支撑，没有用带误差的一侧转移去分辨 $h$。

## 费用只从原输入算一次

以 $\mathcal G$ 表 $K_*^2$ 的平方梯度，含横平移项。在输入纵带，
$$
       |P_y|^2+h^2{\cal G}(P_y)
                    \le C\mathbf1_{\mathcal A_y}
$$
其中 $\mathcal A_y$ 为 (1) 中各条件以及 $t=y-Y\in I$、$L_y/b\ge(1-e)(1-W)$。事实上 $\mathcal G(V)\le C V$ 由[分团方差的梯度](unequal.md#分开两个方差窗)得到，去质心只使速度平方减小，$V$ 的截断代价为 $C/\sigma$。左质心窗的速度至多 $C/(\sigma^2+h)$，$L_y/b$ 的速度至多 $C/h$。其它固定门只付常数。可在外横段上应用此式，因 $y-Y\in I$ 已由外窗保证。

令 $m_y=\|\mathbf1_{\mathcal A_y}\xi\|$。在**未截断**的 $\xi$ 上应用平方型得
$$
  \|K_*P_y\xi\|^2
     = \langle\xi,{\cal G}(P_y)\xi\rangle+
             \Re\langle K_*^2\xi,P_y^2\xi\rangle
                    \le C h^{-2}m_y^2+C m_y .
$$
故 $\|P_y\xi\|+h\|K_*P_y\xi\|\le C(m_y+h^2)$。按 02 单团 (2) 在 $K_*\le1/h$ 合带，更高两槽各按二幂分档付一次图，因 $\beta<1$ 可和。联立 (2)–(3) 得
$$
       c_1\le C\,\sqrt{K_X(h)}\,m(\sigma)
                     \int_{\operatorname{supp}l}(m_y+h^2)\,dy .
$$
由于 $\sqrt{K_X(h)}m(\sigma)h^2\lesssim h^{3/2-2\delta_+}$，余项可丢。又
$\int (L_y/b)\,dy=h\int\alpha$，而在 $\mathcal A_y$ 上 $L_y/b$ 有正下界，故
$$
    \int m_y^2\,dy \ \le\ C h\,\|\mathbf1_{{\cal U}_{h,\sigma}}v\|^2 .
$$
Cauchy 即证 (1)。$Z$ 版只在 $K$ 的正长度紧带读稳定截断，完全同样。

[cluster]: ../../20261211-ising-c4-02-entropy/vertex/cluster.md
[select]: ../../20261211-ising-c4-02-entropy/infinite/selection.md
