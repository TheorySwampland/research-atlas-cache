# 两个横窗各自仿射时的光面速度

沿用 t16w [双楔代表 (1)–(9)][twin]及其[低光向动量上盖 (1)][vertex]，02 [分离横窗 (3)–(13a)][two]和[双楔复核][audit]，08 [单个锐时插槽 (1)][charge]及其实应力和荷的前提。均为同一实际切线上的候选推导。双楔代表稿已处理剖面在两个横窗附近都为零。这里允许两个不同的斜率和截距。另用向量值分布在固定能带上的[类空点对][shift]、[双磁负阶界][pair]。只需 $2\beta-1<s<1/2$。

## 结论

按 $2du\,dv-dy^2$，平移相位 $au+bv-ky$，能量图为 $\mathcal E_s=\operatorname{Dom}(1+a+b)^s$。$H_g=bG_g$，$g$ 为实光滑紧支横窗。内积对第二槽线性。$I<J$ 为有正距的有界区间，$\eta\in C_c^\infty(I\times J)$。定义
$$
     B_\eta=\iint\eta(y,z)\phi(0,0,y)\phi(0,0,z)\,dy\,dz,
       \qquad Z_\eta=(B_\eta-\langle B_\eta\rangle)\Omega
                                             \in\mathcal E_{-s}.
$$
下文把中心化的双磁插入简记为 $B$、$Z=Z_\eta$。先对实 $\eta$ 作证明。这里没有将 $B$ 当作有界算子。令 $\psi=A\Omega$ 是双楔代表稿的测试，$A$ 由右楔紧局域、有界、光滑、中心化、翻号偶的 Hermitian 测试 $A_*$ 关于原点作纵向推进 Gaussian 卷积得到。允许有限复线性组合。

设 $g$ 在两个横窗支撑的邻域分别仿射，斜率为 $c_1,c_2$。置
$$
                Z' = Z_{(c_1\partial_y+c_2\partial_z)\eta}.
$$
对实 Gevrey 阶 $1<\sigma<2$ 的紧支窗 $\lambda$，支于 $(-1,1)$，写 $\lambda_\delta(u)=\delta^{-1}\lambda(u/\delta)$，不要求积分为一。则存在 $\gamma>0$ 使
$$
 \boxed{\quad
    \left\langle -\int\lambda_\delta'(u)e^{iua}H_g e^{-iua}\psi\,du,
                                                   Z\right\rangle
           = -i\left(\int\lambda\right)\langle\psi,Z'\rangle
                                             +O(\delta^\gamma).
 \quad}                                                            \tag{1}
$$
这是 $K_g=i[a,H_g]$ 在该分布上的法向平均。再有
$$
 \boxed{\quad
    \langle H_g\psi,e^{-h a}Z\rangle
        =\langle H_g\psi,Z\rangle
         -h\big(\langle H_g a\psi,Z\rangle+\langle\psi,Z'\rangle\big)
                                           +O(h^{1+\gamma}).
 \quad}                                                            \tag{2}
$$
(1) 的常数可对共同的 Gevrey 上盖一致，允许缩小 $\gamma$。两个端点附近各自为常数时 $Z'=0$，即使这两个常数不同。若两个斜率都取一，$-i Z'=kZ$，这给出仿射符号的检验。没有断言 $K_g Z$ 是 Hilbert 向量，亦没有对所有能量光滑测试给一致误差。

## 用第二种薄流

写 $x_0=A_{0,\delta}\Omega$、$x=A_\delta\Omega=D'_\delta\Omega$，为[双楔代表 (5)–(6)][twin]中随顶点移动的代表。$x_0-x$ 在任意固定图内比每个正幂小，$x_0-\psi$ 为 $O(\delta)$。$A_{0,\delta}$ 在 $u<-\delta,v>\delta$，$D'_\delta$ 在 $u>4\delta,v<-4\delta$ 的对侧代表区域。后者一般并不自伴。

取光滑紧支 $\omega$，在 $[-1,1]$ 为一，支于 $[-2,2]$。先固定 $d_0>0$ 充分小，$L=d_0/\delta$。用 02 的第二种流
$$
    P_\delta=-\int\lambda_\delta'(u)e^{iua}H_g e^{-iua}du,\qquad
    C_\delta=-\iiint\lambda_\delta(u)\omega(v/L)g'(y)
                                 T_{vy}(u,v,y)\,du\,dv\,dy .
$$
按[分离横窗 (5)–(13a)][two]及[复核末节][audit]，
$$
    P_\delta x_0=C_\delta x_0+D'_\delta r_+ + A_\delta r_-
                                       +O_n(\delta^n),\qquad
                  C_\delta\Omega=-r_+-r_- .                         \tag{3}
$$
$r_\pm$ 用 $\mathbf1_{\{\pm v>0\}}(1-\omega(v/L))$ 替代 $\omega(v/L)$ 后作用在真空。第一式的余项可取在 $\mathcal E_s$，先用普通范数的任意幂再与半阶图的多项式上盖插值。$P_\delta$ 的该图上盖由 $H_g$ 的半阶保图式乘 $\|\lambda_\delta'\|_1$，紧流的上盖由 08 平滑应力。这里在 $T_{vy}$ 上的尾只用
$$
 \begin{split}
      &\|r_\pm\|\le C,\qquad \|r_\pm\|_{\mathcal E_s}\le C\delta^{-s},\\
      &\|\mathbf1_{\{b>U\delta\ \mathrm{或}\ a>U/\delta\}}
                    r_\pm\|_{\mathcal E_s}\le C_n\delta^{-s}U^{-n}
                                      \quad (U\ge1).
 \end{split}                                                       \tag{4}
$$
这是[复核 (2)][audit]的加权版。用 $b^{-1}(1+Lb)^{-n}$ 的纵窗和 $C b\sqrt{ab}$ 的偏振上盖，换 $b=\delta b_0,\ a=a_0/\delta$ 即得。逐切线的应力质量只需 $\rho_j([0,R])\le CR$，在 $b_0$ 小时按 $k,M\lesssim\sqrt{a_0 b_0}$ 积分。这里 $k$ 是横动量，$M$ 是质量。若 $\int\lambda=0$，(3) 对任意积分归一的薄流作线性组合即可。

任一满足 (4) 且去真空的波 $w_\delta$，与 $A_\delta^{(*)} Z,A_{0,\delta}^{(*)} Z,D_\delta'{}^*Z$ 的配对均为 $O(\delta^\gamma)$。先按[双楔代表 (6)][twin]换回固定代表，费用 $O(\delta^{1-s})$。取 $U=\delta^{-q}$，$q>0$ 充分小。低段按[双磁软输出 (1)][vertex]取 $d=U\delta,D=U^2$，费用 $C\delta^\theta U^{2m+\theta}$，高段按 (4) 和负阶界花 $C_n\delta^{-s}U^{-n}$，取 $n$ 足够大。用 $A_{0,\delta}$ 与两磁窗的类空交换，得到
$$
   \langle P_\delta x_0,Z\rangle
      =\mathcal C_\delta(C_\delta)+O(\delta^\gamma),\qquad
   \mathcal C_\delta(C)
       :=\langle Cx_0,Z\rangle-\langle A_{0,\delta}Z,C\Omega\rangle .
                                                                    \tag{5}
$$
$\mathcal C_\delta$ 在实 Hermitian 紧流上是 $\langle x_0,[C,B]\Omega\rangle$ 的型记号。第二项用 (3)–(4) 估计。定 $\delta$ 时，可按[双楔代表 (7)][twin]先取等时纵窗逼近。有界截断时 $B x_0=A_{0,\delta}B\Omega$，去截断后两边的所有配对只需 $\mathcal E_s,\mathcal E_{-s}$。特别，紧流与两个横窗均类空时 $\mathcal C_\delta$ 恰为零。

## 从光面换到倾斜的类空面

令 $\alpha=4/d_0$，$q=\alpha\delta^2$，取
$$
 \begin{aligned}
    \widetilde C_\delta
       &=-\iiint\lambda_\delta(u+q v)\omega(v/L)g'(y)
                                (T_{vy}+q T_{uy})\,du\,dv\,dy,\\
    R(u,v)&=\int_{-\infty}^{u/\delta}\lambda(s)ds
                   -\int_{-\infty}^{(u+qv)/\delta}\lambda(s)ds .
 \end{aligned}
$$
由 $\partial_u T_{vy}+\partial_v T_{uy}=\partial_y T_{yy}$ 得
$$
  C_\delta-\widetilde C_\delta
     =-\iiint R\,\omega(v/L)g''(y)T_{yy}
       +\iiint R\,L^{-1}\omega'(v/L) g'(y)T_{uy} .                  \tag{6}
$$
积分均用 $du\,dv\,dy$。第一项在 $\mathcal C_\delta$ 中恰为零。确实 $v>0$ 时 $R$ 的支撑有 $u\le\delta$，$v<0$ 时有 $u\ge-\delta$，而 $|v|\le2L$，故 $2uv\le4d_0$。取 $4d_0$ 小于 $\operatorname{supp}g''$ 至两个横窗的距离平方。

把第二项按 $v$ 正负写成 $C_+,C_-$。两份真空波均满足 (4)。可在坐标 $u'=u/\delta,\ v'=\delta v$ 下计算，$du\,dv$ 不变，$T_{uy}$ 变换的 $\delta^{-1}$ 正好抵消 $L^{-1}$ 的 $\delta$。余下光滑紧支窗固定，能量各阶图有界。变回即得 (4)，真空分量为零。对 $C_+$，支撑有 $u\le\delta,\ v\ge L$，故与 $D'_\delta$ 交换；对 $C_-$，有 $u\ge-\delta,\ v\le-L$，故与 $A_{0,\delta}$ 交换。于是
$$
   C_+ x_0=D'_\delta C_+\Omega+O_n(\delta^n),\qquad
   C_- x_0=A_{0,\delta} C_-\Omega .
$$
误差在 $\mathcal E_s$，只需把 $x_0$ 换成 $x$ 后使用紧流的多项式图界。这样 (5) 中两项分别可用 (4) 后的软输出估计，无须把整个纵向截断边缘与双磁窗交换。得到
$$
             \mathcal C_\delta(C_\delta)
                =\mathcal C_\delta(\widetilde C_\delta)
                                             +O(\delta^\gamma).    \tag{7}
$$

在 $u'=u/\sqrt q,\ v'=\sqrt q\,v$ 的标架中，倾斜流正是横向动量的时间平均，时间变量 $s'=(u'+v')/\sqrt2$，时间窗为 $\sqrt{2q}\lambda_\delta(\sqrt{2q}s')$。负号和 $g'$ 仍在，空间截断为 $\omega(v'/(\sqrt q L))$。该标架固定两枚磁点。时间支撑 $|s'|\le1/\sqrt{2\alpha}$。在该段和横窗的因果交中有 $|v'|\le\sqrt2 |s'|\le1/\sqrt\alpha$，而 $\sqrt q L=4/\sqrt\alpha$。所以截断恒一，$g'$ 分别是 $c_1,c_2$，两处小因果区互离。因而 08 [单插槽的刚体平移荷][charge]给
$$
              \mathcal C_\delta(\widetilde C_\delta)
                        = -i\left(\int\lambda\right)
                                            \langle x_0,Z'\rangle . \tag{8}
$$
为说明对双磁乘积的适用性，先在倾斜标架用共同等时纵向近似单位。将流切成两份，在两因果区分别保持原流，余片类空。每份流的计算可在[单插槽证明][charge]中保留另一枚严格分离磁窗。对等时积与平滑应力的两种次序，先按两个磁点共同等时，在分离区用[能带内类空点对的多项式上盖][vertex]控制任意高能量图测试的配对。单复时间变量移动的是整份局部流。守恒后侧壁与两窗均类空，故两边界的差为常数，欧氏接触式只在所选小管的一枚磁槽上微分，正是 08 证明的空间平移项。两磁窗同在时间零时可先在管内加厚，分离壳核允许在其余磁字仍留严格时间余量时取等时值。再由能量图稠密性延至 $x_0$。这只对乘积的矩阵元使用接触式。取共同纵窗趋点，可在此标架用 $Z,Z'$ 的负阶界，标架变换对每个固定 $\delta$ 保持所有所需图，且原点横轴的双磁波在纵向推进下不变。这里 $x_0$ 中心化，所以可在导数后也扣去真空项。按 $e^{-iky}$ 相位，$-T_{s'y}$ 的荷给 $i\partial_y$，移到测试上是 $-i\partial_y\eta$。

## 移去平均

按[双楔代表末节][twin]，在 $\mathcal E_{3/2}\to\mathcal E_s$ 有
$$
       \|e^{iua}H_g e^{-iua}-H_g\|\le C |u|^{1/2-s}.
$$
$\int\lambda_\delta'=0$，故在 (5) 中把 $x_0$ 换回 $\psi$ 至多花 $C\delta^{1/2-s}$。(5)、(7)、(8) 给 (1)。令
$$
   F(t)=\langle H_g\psi,e^{-ita} Z\rangle,\qquad
             R_0=\langle H_g a\psi,Z\rangle+\langle\psi,Z'\rangle .
$$
因内积对第二槽线性，
$$
     \langle e^{ita}H_g e^{-ita}\psi,Z\rangle
            = F(t)+it\langle H_g a\psi,Z\rangle+O(|t|^{3/2-s}).
$$
先在光滑槽对 $e^{-ita}\psi$ 作一次 Taylor，再移外层相位，余项用同一半阶上盖。于是对 $F_0(t)=F(t)-F(0)+itR_0$ 有
$$
              \left|\int\lambda_\delta'(t)F_0(t)dt\right|
                                                   \le C\delta^\gamma .
$$
任意共同 Gevrey 上盖的紧支窗 $\chi$，$\chi(t)-2\chi(2t)$ 有同类紧支原函数。故 $\int\chi_\delta F_0$ 与半尺度的积分之差是 $O(\delta^{1+\gamma})$。由连续性及 $F_0(0)=0$ 求和得同一上盖。最后用[双楔代表 (9) 后][twin]的下半平面有理核和二幂分割，极点阶数取至少四，其零次矩是一、一次矩为 $-i$，恢复 $e^{-h a}$ 得 (2)。

若要将 (2) 换成 t16w [同频应力测试][packet]，同一截断论证对 (2) **两侧的差**适用。在 $R$ 盒内楔余量至少 $R^{-1}$ 时取 $\delta<cR^{-2}$，代价仍是 $R$ 及有界测试图常数的固定幂。新增的 (6) 第二项在固定标架下有统一紧窗图上盖，(8) 只对固定横窗求一次导数。其余 $\delta$ 段用普通图估计。(2) 左边减去右侧常数及一次项，在高能量图测试上是连续的，故按该稿 (4)–(5) 的应力截断和快速逼近可取 $\psi$ 为其中 (1) 的波，$k=0$ 附近仍按该稿规定加下截断。这里未推导与角动量荷的另一次交换。

[twin]: ../../20261211-conformal-locality/shellflux/twin.md
[vertex]: ../../20261211-conformal-locality/light/vertex.md
[two]: ../../20261211-ising-c4-02-entropy/audit/disjoint.md
[audit]: ../../20261211-ising-c4-02-entropy/review/pair.md
[charge]: ../../20261211-ising-c4-08-even-spectrum/ward/charge.md
[pair]: ../../20261211-conformal-locality/shellflux/pair.md
[shift]: ../../20261211-conformal-locality/shellflux/shift.md
[packet]: ../../20261211-conformal-locality/shellflux/packet.md
