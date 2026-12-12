# 一项光面应力迹检验与联络在泄漏方向的消失

采用[真长度联络型 (1)–(8)](../ward/connection.md)、[中心稿的角方程 (3)](../residue/center.md)、02 [质量余弦的有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)。物理解释另用[本目录的光面迹 (1)–(2)](flux.md)。以上均按候选前提。本页允许伸缩不变概率，也允许中心稿中总质量可无穷、迹积分有限的不变测度。只需 $c=\sqrt{\pi/2}\,d$ 为角型向量，既不要求整份无迹应力具有有限的积分谱系数，也不预设 $Cd$ 或 $Cv_1$ 有 Hilbert 向量代表。

## 结论

用 $H=\mathsf M^2,\ \lambda=\sqrt\kappa,\ x=\log\lambda,\ T=iC,\ \mathcal V=\operatorname{Dom}\sqrt A$。$T:\mathcal V\to\mathcal V^*$ 为斜 Hermitian 型，$A$ 作型时也从 $\mathcal V$ 到 $\mathcal V^*$。在正长度上用 $d\lambda$ 平凡化，$Z=c/\lambda$。用 $\mathscr D$ 表有紧正长度支撑、在全部质量幂域内的内部波，不要求零长度空间约化质量。定义
$$
 \begin{aligned}
   \mathcal J(\phi,\psi)
      &=\langle H^2\phi,\kappa\psi\rangle
        -2\langle H\phi,\kappa H\psi\rangle
        +\langle\kappa\phi,H^2\psi\rangle+8\langle\phi,H\psi\rangle ,
                         \qquad \phi,\psi\in\mathscr D.             \tag{1}
 \end{aligned}
$$
它是法向二阶交换子加八倍质量平方。按[光面迹 (2)](flux.md)即 $8b\,\mathcal P$ 的内部配对。取同一单位外部光滑波放在两槽，支于正紧 $b$ 带和有界横动量带，并把 $b$ 乘在一端，就能按该页的图延拓读出。

固定任意非空开区间 $I\Subset(0,\infty)$，记 $\mathscr D_I$ 为 $\mathscr D$ 中支撑紧含于 $I$ 的波。任选一枚 $\psi\in\mathscr D$，使 $\psi=Z$ 于 $\bar I$ 的某个开邻域。这样的 $\psi$ 总存在。则
$$
 \boxed{\quad
       Cd=0\ \text{于 }\mathcal V^*
       \quad\Longleftrightarrow\quad
       \mathcal J(\phi,\psi)=0\quad(\phi\in\mathscr D_I).
        \quad}                                                      \tag{2}
$$
事实上只需一列第一槽的单侧上界。置
$$
    a_0=9/4,\qquad L=A+3T-a_0,\qquad L^*=A-3T-a_0,\qquad
                I_j\phi=\int_0^\infty\lambda^{-j}\phi(\lambda)
                                                   \frac{d\lambda}{\lambda}.
$$
任选 $\beta>a_0$，可取 $\phi_n\in\mathscr D_I$ 使
$$
              I_0 H\phi_n+\beta I_2\phi_n\longrightarrow c
                       \qquad\text{于 }\mathcal V .
$$
对每一列这样的第一槽、同一枚第二槽 $\psi$，都有
$$
 \boxed{\quad
    \lim_n\Re\mathcal J(\phi_n,\psi)
       =24\left(\|\sqrt A z\|^2+(\beta-a_0)\|z\|^2\right),
           \qquad z=(L^*+\beta)^{-1}Tc .
       \quad}                                                       \tag{3}
$$
右边严格正当且仅当 $Cd\ne0$。这是交叉矩阵元的一列极限，不对任意应力迹矩阵元断言定号。未在 Ising 证明左侧不大于零。

## 正长度上的型运算

用 $D=\lambda\partial_\lambda$。按[联络型](../ward/connection.md)及[角方程](../residue/center.md)有
$$
       H=\lambda^{-2}\big[-D^2+D+A-\tfrac14-2T(D-\tfrac12)\big],
       \qquad Lc=0 .
$$
第一式对紧支、光滑的 $\mathcal V$ 值角测试按型读。特别对任意 $w\in\mathcal V$，
$$
    H(w/\lambda)=Lw/\lambda^3,\qquad
    HZ=0,\qquad H(\lambda c)=2(1-2T)c/\lambda .                     \tag{4}
$$
第二、三式只在开半轴内使用。测试 $\mathscr D$ 与相应的质量幂在 (1) 中均可直接配对，因为有限传播使 $H^j\phi$ 的支撑不超过 $\operatorname{supp}\phi$。具体在 $t=0$ 对 $\cos(t\mathsf M)\phi$ 取 $2j$ 次强导数，离支撑有正距的部分在小 $|t|$ 时为零。对于零长度端也适用这一结论。

下文的质量图为 $\mathcal W=\operatorname{Dom}\mathsf M$，图范数用 $(1+H)^{1/2}$。每段固定的紧正长度带中，$I_j$ 是从带支撑的 $\mathcal W$ 到 $\mathcal V$ 的有界映射。确实置 $v(x)=\lambda^{-1/2}\phi(\lambda)$，则联络型给
$$
     \|\sqrt A\,\widehat v(\xi)\|
        \le\sqrt{P(\xi)(\widehat v(\xi))}
                            +|\xi|\,\|\widehat v(\xi)\| .
$$
将 $v$ 与一枚紧支光滑标量窗积分，可在 Fourier 侧用迅降与 Cauchy 不等式。窗在带上取 $\lambda^{1/2-j}$ 即得所需结论。对任意紧正长度光滑窗 $l$，$l\phi$ 的 $\mathcal W$ 范数由 $\phi$ 的该范数控制，参见[联络稿 (4)–(5)](../ward/connection.md)。故所有用到的 $I_j(l\phi)$ 都连续。反向地，$w\mapsto l w$ 从 $\mathcal V$ 到 $\mathcal W$ 有界，直接用 $P(\xi)$ 的上盖。

在任意给定的紧正长度段，$\mathcal W$ 向量可以用 $\mathscr D$ 在略大开段内作质量图逼近。取 $r$ 为支在充分小时间的实偶光滑概率窗，以
$$
         k(m)=\int r(t)\cos(tm)\,dt
$$
对 $\mathsf M$ 作谱演算。其值域在全部质量幂域内，传播距离不超过时间支撑半径，令半径趋零即得逼近。在带上若还要对数长度光滑，可再作小的几何伸缩卷积。几何伸缩保持质量图并强连续，卷积后的一阶对数导数属于底空间，故按上述 Fourier 界有 $\mathcal V$ 值正则性，高阶同理。由此 (4) 在一端为紧支质量图向量的局部配对中仍成立。异带型正交也可用有限传播对余弦作零点二差直接核验。

## 保留调和区

用紧支光滑正长度窗 $\chi$ 使 $\chi=1$ 于 $\bar I$ 的一个稍大邻域。取
$$
        \psi=k(\mathsf M)(\chi Z),\qquad
        q(m)=\frac{1-k(m)}{m^2}
$$
并在 $m=0$ 取连续值。时间窗支撑半径取得充分小。$q$ 同样具有该半径的有限传播，因为
$$
         (1-\cos(tm))/m^2=\int_0^{|t|} (|t|-s)\cos(sm)\,ds .
$$
对支在较小邻域的底测试 $\xi$，$q(\mathsf M)\xi$ 在 $\operatorname{Dom}H$ 且支在 $\chi=1$ 的内侧。所以
$$
     \langle \xi,(1-k(\mathsf M))\chi Z\rangle
                    =\langle Hq(\mathsf M)\xi,\chi Z\rangle=0
$$
由 (4) 得到。故 $\psi$ 是所求 $\mathscr D$ 波。任何满足该局部条件的 $\psi$ 在该邻域均有 $H\psi=0$，从而 $H^2\psi=0$，后一步再用有限传播的局部性。

由此 (1) 只剩首项。以 $\mathcal V,\mathcal V^*$ 作配对，(4) 给
$$
 \boxed{\begin{aligned}
       I_0H\phi&=L^* I_2\phi\qquad \text{于 }\mathcal V^*,\\
       \mathcal J(\phi,\psi)
          &=2\langle I_0H\phi,(1-2T)c\rangle .
 \end{aligned}}                                                     \tag{5}
$$
第一式用 $w/\lambda$ 与 $H\phi$ 配对，把 $H$ 移到 $w/\lambda$，用 (4) 及任意 $w\in\mathcal V$ 即得。第二式是将 $H^2\phi$ 中一份 $H$ 移到 $\kappa\psi$，其在所测带上为 $\lambda c$。两式都可在广义波上加一个更大窗，所有导数窗边项因支撑分离消失。$I_0 H\phi$ 实际属于 $\mathcal V$，不需在第二式中配对两个角型的反对偶元素。

## 角图的稠密性

关键是
$$
             \overline{\{I_0H\phi+\beta I_2\phi:\phi\in\mathscr D_I\}}
                                      ^{\ \mathcal V}=\mathcal V .    \tag{6}
$$
只在角向 Hilbert 空间中取闭包不足以使用 (5)。假设 $w\in\mathcal V^*$ 湮灭左侧。由上面 $I_0$ 的图界，
$$
       \langle u,\Psi\rangle=\langle I_0 u,w\rangle
$$
在紧正长度带是质量一阶图的连续反对偶值，即局部 $\mathcal W^*$ 波。这里可先在每个带上取紧支光滑窗 $l$，置 $\langle u,\Psi_l\rangle=\langle I_0(l u),w\rangle$，得全局 $\mathcal W^*$ 元素。由湮灭条件，
$$
              \langle H\phi,\Psi\rangle+
                  \beta\langle \lambda^{-2}\phi,\Psi\rangle=0
                                 \qquad(\phi\in\mathscr D_I).        \tag{7}
$$

实际有 $\Psi\in\mathcal W$ 在 $I$ 内局部成立。固定一个紧含于 $I$ 的闭段，选 $l$ 在稍大且闭包仍含于 $I$ 的邻域为一。取上节的 $k,q$ 具有小于该余量的传播距离。对支在原段内的 $\phi\in\mathscr D$，$q(\mathsf M)\phi$ 在较大段内仍属于 $\mathscr D_I$。由 (7) 有
$$
   \langle\phi,\Psi\rangle
      =\langle k(\mathsf M)\phi,\Psi_l\rangle
         -\beta\langle \lambda^{-2}q(\mathsf M)\phi,\Psi_l\rangle .
$$
第二项的乘子 $\lambda^{-2}$ 可取一次更大紧带的光滑延拓，故在 $\mathcal W$ 及其反对偶上有界。$k(\mathsf M),q(\mathsf M)$ 都将 $\mathcal W^*$ 有界地送入 $\mathcal W$，因为 $(1+m^2)(|k(m)|+|q(m)|)$ 有界。于是右侧由 $\mathcal W$ 向量表示。按前述小传播逼近，该表示对原段内部的全部紧支质量图测试有效。

在该带上对 $u=l_0(\lambda)v$ 测试，$v\in\mathcal V$，取紧支实光滑 $l_0$ 使 $I_0 l_0=1$。由局部表示，$\langle v,w\rangle$ 是 $v$ 与一枚局部质量图向量的标量窗积分的配对。该积分属于 $\mathcal V$，由与 $I_j$ 相同的 Fourier 界即得。因此 $w\in\mathcal V$。这时 $\Psi=w/\lambda$ 作为普通局部波，(4)、(7) 给 $(L+\beta)w=0$。具体由 (7) 先得 $\langle I_2\phi,(L+\beta)w\rangle=0$，而 $I_2\mathscr D_I$ 在 $\mathcal V$ 稠密，只需对 $l_0 v$ 作小传播逼近，并改取 $I_2 l_0=1$。最后
$$
    \Re\langle w,(L+\beta)w\rangle
           =\|\sqrt A w\|^2+(\beta-a_0)\|w\|^2
$$
强制 $w=0$，证 (6)。这也证明 $I_2\mathscr D_I$ 在 $\{\eta\in\mathcal V:L^*\eta\in\mathcal V\}$ 的图中稠密。事实上 $L^*+\beta:\mathcal V\to\mathcal V^*$ 连续且强制，故有有界逆。对 (6) 作此逆，再用 (5)，即得 $\eta$ 与 $L^*\eta$ 两个 $\mathcal V$ 范数同时收敛。

## 严格符号

按 (6) 取结论中的 $\phi_n$。由 (5) 及刚得的图稠密性，
$$
   I_2\phi_n\longrightarrow \eta=(L^*+\beta)^{-1}c,\qquad
   I_0H\phi_n\longrightarrow L^*\eta=c-\beta\eta
                   \quad\text{于 }\mathcal V .
$$
由 $Lc=0$，有 $L^*c=-6Tc$，所以
$$
       \eta=\beta^{-1}(c+6z),\qquad L^*\eta=-6z,
              \qquad \langle L^*\eta,c\rangle=0 .
$$
代入 (5)，实部趋于 $24\Re\langle z,Tc\rangle$，而 $Tc=(L^*+\beta)z$，正是 (3)。所有量可取实结构的实向量，复测试时保留实部。若 $Tc=0$，对每个 $\phi$ 直接在 (5) 用 $\langle L^* I_2\phi,c\rangle=0$，得 (2) 的另一方向。

## 一枚固定迹波

第二槽还可直接用一枚应力迹的质量波。取 $0<r<\inf I$，令 $F$ 是实偶光滑紧支函数在正半轴的限制，支于 $[0,r]$，且 $\int_0^\infty F=\sqrt{\pi/2}$。置
$$
       \psi_F=-\tfrac12J_\ell\,\mathcal C F,\qquad
       (\mathcal C F)(m)=\sqrt{2/\pi}\int_0^\infty\cos(mt)F(t)dt .
$$
此处 $\mathcal C F(0)=1$。由[余弦尾 (3)–(5)](../tail.md)及[中心稿 (2)](../residue/center.md)，$\psi_F$ 在 $\lambda>r$ 恰为 $Z$。$J_\ell$ 有界即可，不需 $J_t$ 也有界。因而
$$
     \boxed{\quad
       \mathcal J(\phi,\psi)=\mathcal J(\phi,\psi_F)
               =-\tfrac12\langle \kappa H^2\phi,J_\ell\mathcal C F\rangle
                           \qquad(\phi\in\mathscr D_I).
       \quad}                                                       \tag{8}
$$
右侧所有 $\kappa$ 都移到第一槽。事实上 $\psi_F$ 在每阶质量域中，但若 $d\ne0$ 则不在 $\sqrt\kappa$ 域中。在 (1) 的另三项中，$H\psi_F$ 和 $H^2\psi_F$ 都在 $I$ 上消失，因 $\psi_F-\psi$ 在更大开段消失。合法的延拓口径是先把第一槽固定为 $\phi$，在第二槽只用 $H^2$ 的图范数。给 $\psi_F$ 乘有界长度截断并不自动给该图收敛。可先作 Hilbert 逼近，截在 $0\le\lambda\le R$，再对两边用同一固定小时间的余弦磨光。结果在有上界的长度带，属于所有质量幂域，质量平方的各阶整数次幂也在同一长度带。按固定磨光先令 $R\to\infty$，再撤去磨光，即给图逼近。允许零长度端，因为 (1) 的公式在这些波之间仍有定义。

在物理表示中，固定上述第一槽后，亦可直接在[光面迹 (7)](flux.md#压力的图延拓)把 $Q$ 全移到第一槽，因紧正长度支撑及外部 $k$ 的光滑性，三枚 $a^j\phi$ 的外部张量均在 $Q$ 算子域内。第二槽只需 $a^2$ 图。因 $\ell=-\Theta/m^2$，可先将 $\mathcal C F$ 乘正质量紧截断，用动量空间的光滑紧支应力迹测试除以 $m^2$ 实现这一槽，再在质量四阶图中解除截断。这里仍按有序图延拓使用压力公式，未将未截断的迹原函数认作局部场。

**适用边界。** 数学部分只需正长度上的质量型、有限传播及 $Lc=0$。它没有使用角谱的联合分解，也没有把无穷总质量情形换成有限剪切概率。在 [02 的回归测度](../../20261211-ising-c4-02-entropy/balance/return.md) 上，若 (3) 左端不正，即可应用[中心稿](../residue/center.md)转到有限不变概率片。这里尚缺该不正上界，并且即使 $Cd=0$，仍须在有限片上消去非零泄漏。
