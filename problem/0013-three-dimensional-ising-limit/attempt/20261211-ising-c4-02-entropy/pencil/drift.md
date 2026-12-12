# 负抛物线内的正能管曲线

ising-02，Lacia。设几何坐标 $2du\,dv-dy^2$，$W=\{u<0,\ v>0\}$。按 08 [连续剖面 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)及[剖面区域定义](../../20261211-ising-c4-08-even-spectrum/cut.md)，对 $\lambda>0$ 有
$$
    W_{-\lambda y^2}
          =\{u<0,\quad v>-\lambda y^2/(1-2\lambda u)\}.
$$
确实在实 $t$ 上对 $-\lambda t^2-(y-t)^2/(-2u)$ 取上确界即可。以下先给纯几何引理，再说明[上半圆盘模读数](../front/orbit.md)在这一个抛物线楔上的适用范围。物理部分采用同稿的三维临界自由态和候选前提。

## 轴心的刚性

取全纯曲线
$$
     f(r)=(u(r),v(r),y(r)),\qquad \Im r>0,
$$
使其虚部在开未来锥，并且在 $r>0$ 连续取实边值，整条实边在 $W_{-\lambda y^2}$ 内。条带坐标 $z$ 对应 $r=i e^z$，所以此处只使用从中线 $\Im z=-\pi/2$ 到实边的那半条带，实际 $r$ 域先为第一象限。若只有这份象限条件，下文另作说明。设
$$
     \Re u(i)=0,\qquad p=\Im u(i)>0,\qquad s=\Im y(i)/p .
$$
在**整个上半平面**的条件下，必有
$$
 \boxed{\quad
     u(r)=-p/r,\qquad y(r)=s u(r)+d,\quad d\in\mathbb R,\qquad
     f((0,\infty))\subset
                 W_{s y+s^2/(4\lambda)}\subset W_{-\lambda y^2}.
     \quad}                                                        \tag{1}
$$
这里 $W_{s y+s^2/(4\lambda)}$ 指 $u<0,\ v-s y+s^2u/2>s^2/(4\lambda)$。若中心虚向沿时间且 $\Re v(i)=0$，则 $s=0$ 且
$$
                f(r)=(-p/r,qr,d),\qquad q=\Im v(i)>0 .             \tag{2}
$$
特别中心的实横坐标可不为零。

证明用到标量 Pick 函数的简单形式。若 $F$ 在上半平面全纯且虚部非负，正实轴连续取实值，则其导数在正轴非负。若又有 $F<0$ 于正实轴，则
$$
       F(r)=a-\int_{[0,\infty)}\frac{d\nu(t)}{t+r},
             \qquad a\le0,\quad
                      \int\frac{d\nu(t)}{1+t}<\infty .              \tag{3}
$$
确实对正调和函数 $\Im F$ 用上半平面 Poisson 表示。该表示可由单位盘上半径趋于一时的边值正测度取弱极限得到，总质量由中心值控制，再用 Cayley 变换。无穷端的原子给非负斜率的线性项。实开段反射使其余测度支在非正半轴。取共轭后在 $r=1$ 相减，得非负线性项加 $\int[(t+1)^{-1}-(t+r)^{-1}]d\nu(t)$。这也给实轴的单调性。由 $F<0$，送 $r\to+\infty$ 消去线性项并得 (3)。于是 $\Re F(i)=0$ 强迫 $a=0$ 且 $\nu$ 只在零有质量。正实轴取正值且 $\Re F(i)=0$ 时，对 $-1/F$ 用同一结论即可。

取 $F=u$ 得 $u=-p/r$。矩阵
$$
                     \begin{pmatrix}u&y/\sqrt2\\ y/\sqrt2&v\end{pmatrix}
$$
虚部正定。对每个实线性组合的二次型取上面的 Poisson 表示，再极化，即得一个正半定矩阵值测度，线性系数矩阵也正半定。第一对角元只有零处原子，所以非对角元只有同一点的原子和实常数，故 $y=s u+d$。令 $v^\circ=v-s y+s^2u/2$。这是同一矩阵的正二次型，沿正实轴单调非降。由实际边值条件
$$
  v^\circ>-\frac{\lambda(su+d)^2}{1-2\lambda u}
                         -s(su+d)+s^2u/2
             \longrightarrow s^2/(4\lambda)\qquad(r\downarrow0).
$$
$v^\circ$ 在上半平面虚部严格正，故在正实轴严格递增，证 (1)。$\Re v(i)=0$ 且 $s=0$ 时对 $v$ 用 (3) 的正值版即得 (2)。

## 第一象限上的任意中心

[半圆轨道稿](../front/orbit.md)只须曲线在第一象限取值于正能管。其反射延拓针对附带模群的向量，不能默认坐标本身已延到上半平面。以下对这个更宽的条件给出另一结论。设 $f$ 在第一象限全纯，虚向量处处在开未来锥，正实轴连续实边在 $W_{-\lambda y^2}$ 内。要求在正虚轴连续取值，虚向量仍在开未来锥，在 $r=i$ 附近有全纯延拓。对中心 $f(i)=(u_0,v_0,y_0)$ 置
$$
          p=\Im u_0>0,\qquad s=\frac{\Im y_0}{p},
                 \qquad d=y_0-s u_0\in\mathbb R .
$$
记虚长平方 $D(f)^2=2\Im u\,\Im v-(\Im y)^2$。另作曲线
$$
  S=v-\frac{(y-d)^2}{2u}+\lambda d^2,\qquad
  \widetilde f=
           \left(u,\ S+\frac{s^2u}2-\lambda d^2,\ su+d\right).
$$
则
$$
 \boxed{\begin{aligned}
     \widetilde f(i)&=f(i),\\
      D(\widetilde f)^2-D(f)^2
         &=\frac{(\Im u\,\Re(y-d)-\Re u\,\Im y)^2}{|u|^2},\\
      \widetilde f((0,\infty))&\subset W_\ell,\qquad
                       \ell(y)=s y-s d-\lambda d^2 .
 \end{aligned}}                                                     \tag{4}
$$
第二行直接展开 $2\Im u\,\Im S$ 即得。右侧在中心消至二阶，故虚长一阶变化也相同。在实边
$$
 S-\left(v+\frac{\lambda y^2}{1-2\lambda u}\right)
                =-\frac{(y-d(1-2\lambda u))^2}{2u(1-2\lambda u)}
                    \ \ge\ 0 .
$$
所以 $S>0$，且 $\widetilde v-s\widetilde y+s^2u/2=S-sd-\lambda d^2$，得末式。一般不要求此处的比较楔 $W_\ell$ 与原区域之间有包含。若 $y_0=0$，比较楔就是 $W$。若 $y_0$ 实而不为零，比较楔为 $v>-\lambda y_0^2,\ u<0$。

## 模能量下界漏掉的量

这里使用[剖面模群 (1)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)、[逐切线二阶矩](../review/orbit.md)以及[上半圆轨道 (1)–(5)](../front/orbit.md)的标量磁场、管内点波和条带证明。取单磁点波 $\Psi(f)$，中心单位向量 $\phi=\Psi(f(i))/\|\Psi(f(i))\|$。任意这类曲线在轨道证明中给出的模能量下界，至多为
$$
 \boxed{\qquad
       \langle\phi,(B-sG+(sd+\lambda d^2)b)\phi\rangle ,
                   \qquad G=bY,\quad Y=i\partial_k .
       \qquad}                                                      \tag{5}
$$
$B$ 为 $W$ 的模生成元，$a,b,-k$ 为平移动量。写 $Q=b(Y^2+\kappa)$。在 $\phi$ 有有限 $Q$ 型的条件下，(5) 比原抛物线的模能量 $\langle B+\lambda Q\rangle_\phi$ 至少少
$$
                    \lambda\,\frac{|u_0|^2}{2p} .                   \tag{6}
$$
若只用 $Q$ 的非负型并允许期望无穷，同一差值下盖保持。特别对时间轴热心 $(ip,iq,0)$，原楔 $B$ 的期望为零，标准曲线 (2) 取 $d=0$ 已给零下界，因此本类单点曲线最优下界确为零。

说明 (5) 的准确适用范围。取 $r=i e^z$，$-\pi/2<\Im z\le0$。允许轨道证明中的任一共同标量全纯因子 $c(z)$，在下边为实，在中心使 $Z(z)=c(z)\Psi(f(r))$ 满足 $Z(0)=\phi$。假定上边范数至多一，在中线有局部实测试分布边值，并有该稿证明所需的指数增长及局部界，例如
$$
            \|Z(x+it)\|\le C e^{C|x|}
                         (1+|t+\pi/2|^{-\beta}),\qquad \beta<1 .
$$
实边曲线导数为未来类时即可使用通常的单磁分布边值。具体地，在 $r>0$ 的小实段，任一正能光向量同坐标函数的配对在邻域内反射全纯，且在上方虚部为正。由正调和函数的边界法向导数在零点严格正，曲线切向量为未来类时。也可在小半圆直接用正调和函数的 Poisson 核求导。对所有归一的零方向取紧性即得统一正下界。因而沿实轴的一维测试任意次分部，所得 Fourier 波在正能锥内有任意幂衰减，允许用实紧支时空近似获得实空间的真空向量。$\widetilde f$ 同理。标量因子在下边可取局部连续实边，这时同样反射全纯。

在这个范围内，轨道证明的下界为 $-i\langle\phi,Z'(0)\rangle$。把曲线改为 $\widetilde f$，保留同一 $c$。由
$$
             \|\Psi(f)\|^2=K_X(2D(f))
$$
及磁二点的单调性，上边范数、条带内增长及中线局部上盖都不增。中心向量相同。又
$$
         (\widetilde f-f)'(i)=(0,s\zeta,\zeta),\qquad
                         \zeta=s u'(i)-y'(i).
$$
该差与中心虚向量 Minkowski 正交。单磁谱在正锥内按标量壳测度分解，所以中心向量上的平均动量与中心虚向量平行。也可直接对管内二点函数在中心求导。故
$$
       \langle\phi,\widetilde Z'(0)\rangle
                             =\langle\phi,Z'(0)\rangle .
$$
现在对 $W_\ell$ 用同一条带反射，中心 $\phi$ 对仿射楔的模生成元有一阶图，因其只是 Poincaré 生成元且点波有正虚时间。证明中用到 $e^{-vK_\ell}\phi$ 的小 $v>0$ 存在性也可沿实际仿射推进作局部复变换，中心有开正锥余量。所给下界不能超过 $\langle K_\ell\rangle_\phi$。由区域公式 $K_\ell=B-H_\ell$ 即得 (5)。

最后在正 $b$ 标架，实坐标处的相位为 $e^{iau+ibv-iky}$，$2ab=M^2+k^2$。固定 $b,M$ 时，中心波的横动量概率正比于
$$
                     \exp[-p(k-bs)^2/b]\,dk .
$$
故 $\langle G\rangle_\phi=d\langle b\rangle_\phi$。$Y$ 作用在该波上等于乘 $y_0-u_0 k/b$，于是
$$
           \langle bY^2\rangle_\phi
                =d^2\langle b\rangle_\phi+\frac{|u_0|^2}{2p}.
$$
代入 (5)，用 $\kappa\ge0$ 即证 (6)。本节只排除了通过一条允许横向移动的正能管曲线来读出这份模能量。

## 多点线性组合的共同上盖

允许多点同取、相消、实有界单磁质量窗及普通向量极限时，仍有一个上盖。以下不要求各点沿同一条曲线。单磁空间取外变量 $b,Y$ 和磁质量 $m$，测度为固定常数乘 $db\,dY\,d\rho_X(m)/b$，$B=-ib\partial_b$。由单磁标量性所有 Poincaré 生成元在这里就是逐质量的标准作用。记 $C$ 为此表示中的普通复共轭。置
$$
  \mathcal V_0=\{\xi\in\operatorname{Dom}e^{-\pi B}:
                    e^{-\pi B}\xi=C\xi\},\qquad
           \mathcal V_g=e^{ibg(Y)}\mathcal V_0.
$$
这是标准实空间，因为 $C B C=-B$，$C e^{-\pi B}$ 为稠密定义的闭反线性对合。$\mathcal V_g$ 的模生成元为 $B-bg(Y)$，在共同光滑域使用这个表达式。取任意连续实剖面 $|g(y)|\le C_g(1+y^2)$。则
$$
  \boxed{\qquad
     X(F)\Omega\in\mathcal V_g,\qquad F\in C_c^\infty(W_g;\mathbb R).
         \qquad}                                                    \tag{7}
$$
允许加任意实有界质量窗，因为它与 $C,B,bg(Y)$ 都交换。这里的比较空间只在构造出的单磁空间上取，未将整个增广网的局域实空间投影后套用 (7)。证明是逐质量的零面传播，思路与[盘外质量分箱](../isolate/exterior.md)相近。

具体地，$F$ 点波的 $k\to Y$ 逆 Fourier 变换用一维 Fresnel 积分，再乘 $e^{-ibg(Y)}$，得到固定实常数乘
$$
 \int F(u,v,y)e^{-i\pi/4}\sqrt{\frac{b}{-u}}\,
     \exp\!\left(\frac{im^2u}{2b}
             +i b\left[v-\frac{(Y-y)^2}{2u}-g(Y)\right]\right)
                   du\,dv\,dy .
$$
支撑内 $u$ 取负紧段。方括号至少为 $c(1+Y^2)$，$c>0$ 依赖紧支撑。确实把 $u,v$ 都减小同一小正数，仍在开集 $W_g$ 内，代入区域定义再相减即可。令 $b$ 换成 $b e^{i\theta}$，$0\le\theta\le\pi$，根号连续，指数模至多
$$
           \exp[-c\sin\theta\,(m^2/b+b+bY^2)] .
$$
而且整个积分在闭条带中对每个 $n$ 有上盖
$$
               C_n b^{1/2}(1+m^2/b+b+bY^2)^{-n}.                   \tag{8}
$$
对 $\sin\theta\ge1/2$ 已明。余下在 $(\partial_u+\partial_v)$ 方向分部，去掉 $i$ 后的相位导数为
$$
     e^{-i\theta}\frac{m^2}{2b}
               +e^{i\theta} b\left(1+\frac{(Y-y)^2}{2u^2}\right).
$$
实部的模有 $c(m^2/b+b+bY^2)$ 下界，更高固定阶导数有同量的常数倍上盖。于此量大于一时反复分部，得 (8)。

由单磁质量的共同多项式增长，(8) 在所用测度下平方可积。零端 $Y$ 积分只付 $C b^{-1/2}$，平方根因子给 $b$，$d\rho_X$ 在有界段有限。故给出 $\log b$ 平移的强连续闭条带延拓，至 $\theta=\pi$ 时根号与 Fresnel 相位合成 $e^{i\pi/4}$，整式为原式的共轭。以 $B$ 的紧谱窗先验证上边值是 $e^{-\pi B}$ 作用，再穷尽即得 (7)。

设一份条带下界证明只用中线各实测试波为上述线性族的实闭包中向量，包括沿开域内未来类时曲线的实时间测试。后者可用实紧支薄管涂抹逼近。则同一证明可直接在 $\mathcal V_g$ 中运行。也可在单磁空间与其正交补的直和上取比较标准空间，后一项取任一标准实空间。对 $g=-\lambda y^2$，磁点中心 $\phi$ 有 $B+\lambda bY^2$ 的一阶图。若须负模能量端的指数矩，先用 $e^{i\lambda bY^2}$ 还原到 $B$，磁点波的 $\log b$ 小虚平移仍可积。确实上面 Fresnel 表达式的 $u,v,y$ 换成管内中心，初始 $m^2/b$、$b$ 及横向 Gaussian 形成严格正的衰减，$\lambda Y^2$ 的影响只改变连续的二次系数，故在小虚角仍成立。于是所有这类单磁线性轨道下界均满足
$$
       \boxed{\quad
         \text{下界}\ \le\ \langle B+\lambda bY^2\rangle_\phi
             =\langle B+\lambda Q\rangle_\phi
                            -\lambda\langle b\kappa\rangle_\phi .
         \quad}                                                     \tag{9}
$$
等式在两期望有限时使用。$bY^2$ 在零面传播基中只读外部横坐标，故 (9) 对应的比较仍漏掉真实内部二阶矩。对多点轨道没有再减去 (6) 的外变量项。此结论只约束上面指定的中线证明方式，未给一般非线性磁场读数同一上盖。

核对 (9) 的指数矩时还可直接算中心 Fresnel 波的模。乘回 $e^{i\lambda bY^2}$ 后，在实 $b>0$ 上为常数乘
$$
     \sqrt b\,\exp\!\left[
         -\frac{p m^2}{2b}
         -b\left(\Im v_0-\frac{(\Im y_0)^2}{2p}\right)
         -\frac{p b}{2|u_0|^2}(Y-d)^2\right].
$$
括号严格为正。将 $b$ 换成 $b e^{i\theta}$ 时只须令 $\theta$ 的绝对值足够小，就仍由三项均保留一半衰减的同型式控制。故闭条带论证适用于 $B$ 的两侧小角，亦足以给比较生成元的一阶图。
