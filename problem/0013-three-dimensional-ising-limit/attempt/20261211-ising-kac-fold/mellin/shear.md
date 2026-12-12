# 低磁质量的剪切读数与零转移薄层

Lacia，固定三维立方最近邻单位耦合、精确临界、零场无限体积自由态。用 t16w [剪切 Stieltjes 式 (1)–(5)][S]、[角轨道 (3)][E]，07 [全正虚度 (1)–(2)][sector] 和 08 [小虚度上盖 (1)][small] 的候选结论及其前提。固定正斜率的结果不需要最后一项。这里考察 02 [极点系数][coeff] 中所有阶均为一的分支。不假定剪切测度有符号方向，也不把有理函数测试的逼近读成总变差收敛。

## 直线族

取一枚实际磁切线 $X$，轴距一二点为一。设在它的伸缩轨道上有
$$
                  a_{X^{[q]}}(d)=1/d\qquad(q,d>0).                 \tag{A}
$$
用全正虚度的全纯性，这由轨道上每个固定阶 $c_j=1$ 推出。以下写 $N$ 为**磁**质量，$M$ 为**剪切**质量，$r=M^2$，$\rho$ 为单磁谱。令 $w=b'/b=1-v$，$0<v<1$，横动量差 $k>0$，用 [Stieltjes 稿][S] 的 $T,\Delta,Q,U_t,U_w$ 和两行剪切旋回系数
$$
    H=\frac{(\Delta^2-k^2)U_t+2k\Delta U_w}{(Q^2)^2}.
$$
$H$ 内含两种质量测度。设 $c>0$，取
$$
      k^2=v((1-v)c-N^2),\qquad T=N^2+vc,\qquad
      \xi=T-N^2-vr=v(c-r).
$$
$\xi$ 是两外动量差的 Minkowski 平方取负。以
$\mathscr H(M,N,v(c-r))$ 表 $H$ 在此参数中的读数，参数的替换指广义函数的拉回，体积元写成 $dv\,dc$。不要求在一枚给定的 $M,N$ 上有函数值。

取磁端 $N$ 的上截止 $\lambda\downarrow0$，令 $L=\log(1/\lambda)$，$u=(\log L)^{A+2}/L$，$A$ 用 [08 小虚度 (1)][small] 中的常数。也可以取任意 $u\le 1/4$ 且不小于此值。写 $v=uV$。固定 $V,c$ 的开盒 $B\Subset (1,2)\times(0,\infty)$，取 $\chi\in C_c^\infty(B)$。取 $\lambda_0=C_0\lambda$，令
$$
            Z=\rho((0,\lambda_0]),\qquad
                 h_X(l)=\sqrt{K_X(1/l)/l}.
$$
选固定 $C_0$ 使 $Z\asymp h_X(\lambda)^2$，见 [07 磁投影下盖][ratio]。令 $f$ 为该带磁质量的有界测试，$\|f\|_{L^2(\rho)}\le\sqrt Z$，记 $[f]=Z^{-1}\int f\,d\rho$。定义
$$
   \mathcal I(W)=\frac1{2\pi Z}
       \int_{B}\!\!dV\,dc\,\chi(V,c)vc
          \int_{M,N} f(N)W(M,V,c)
                             \mathscr H(M,N,v(c-r)).                \tag{1}
$$
$W$ 是下述滤波。也允许 $\chi$ 取复值。各式在磁测试上按线性书写。带边和单点零可用 $L^2(\rho)$ 逼近。

**结论。** 令
$$
     y=\frac{r-c}{r+c}.
$$
有 $b,\gamma>0$，使对全部 $n\le bL$ 和多项式
$P(y)=\sum_{j=0}^n p_j(V,c)y^j$，只要固定充分大阶 $m$ 下
$\sum_j\|p_j\|_{C^m(B)}\le 10^n$，就有
$$
 \boxed{\quad
       \mathcal I(P)=[f]\int_B\chi(V,c)\,p_0(V,c)\,dV\,dc+
                    O(\|\chi\|_{C^m}\lambda^\gamma).
       \quad}                                                       \tag{2}
$$
允许把 $10$ 换成任意事先给定的固定常数，随之缩小 $b$。主项与 $\mathscr H\,\mapsto\, 2\pi r^{-1}\delta(\xi)\,d r\,d\rho(N)$ 相同，这里用 $dr$ 表示推前到剪切质量平方后的模型密度。对实际测度没有作这一替换。

## 有理矩

先取核 $W_z=r/(r+c(1-z))$。实 $|z|\le 1/4$ 时，横频 $q^2=c(1-z)$。由 [Stieltjes 式 (1)][S]，
$$
        \int_M W_z\mathscr H(M,N,v(c-r))
                =2\pi(A_q R_{vc+v q^2})(N)\,d\rho(N),             \tag{3}
$$
$A_q=J^*\mu(e^{iqx})J$，$R_t(m)=(m^2+t)^{-1}$。这里用了输出参数 $T-N^2=vc$ 恰好与 $N$ 无关。横频也可依 $c$ 变化。确实先把 $q^2$ 另取正紧段，左侧在此参数的任意固定阶导数可按质量分带求和，右侧对 $q$ 有普通强连续性，测试 $k$ 改作 $c$ 后新虚度只含 $v,c,q$。于是等式可在参数 $q^2$ 与 $c(1-z)$ 的差上用近似单位，右侧用强连续，左侧用分布参数的光滑性。更明确地，在 (3) 右侧先把 $R_{vc+v q^2}$ 作 $v,c$ 的有限盒 Fourier 展开。对固定 $\lambda$，各系数任意快降，$A_q$ 只在 $L^2(\rho)$ 中作用。对 $c$ 积分后的连续代表足以应用近似单位。

此时 $d=(vc+v q^2)/q^2=v(2-z)/(1-z)$。由 (A) 和 [08 (1)][small]，换回 $\lambda$ 的单位后有
$$
        \|\mathbf1_{N\le\lambda_0}
                ((vc+v q^2) A_q R_{vc+v q^2}-1)\|
                 \le C\sqrt Z \lambda^{\gamma_0}
$$
对某 $\gamma_0>0$。实际 $d$ 若进入远离零的正紧段，只用 [07 (1)][sector]。于是
$$
      \mathcal I(W_z)=[f]\int_B\frac{\chi}{2-z}
                                   +O(\|\chi\|_{C^m}\lambda^{\gamma_0}).
                                                                    \tag{4}
$$
还有 $\mathcal I(1)=[f]\int_B\chi+O(\|\chi\|_{C^m}\lambda^2/u)$，因为 [Stieltjes (2)][S] 的无权积分是 $2\pi\,d\rho(N)/T$。

给出代入和复频所需的粗界细节。取 $M\asymp D$，按 [Stieltjes (4)–(5)][S] 的固定外能带做法，对任意模一以内的 $M$ 窗有
$$
 \left|\mathcal I_D(1)\right|
     \le C\, u^{-C}Z^{-1/2}\|\chi\|_{C^m}
       \begin{cases}
           D^{5/2},&D\le1,\\
           D^{\beta-3/2},&D\ge1 .
       \end{cases}                                                  \tag{5}
$$
确实在 $B$ 内 $k\asymp\sqrt u$，$w$ 离零，$\lambda_0^2\ll u$。改 $dc$ 为 $dk$ 只付 $u^{-C}$。$Q^2=((wr+T)^2-4rN^2)/(4r)\gtrsim (D^2+u)^2/D^2$。两行系数及任意固定阶用于张量展开的缩放导数，至多 $C u^{-C} D^2/(1+D)^4$。按 $M/D,N,k,w$ 及有界外动量在固定盒上分离，磁测试 $f$ 本身不微分，磁端只付 $\sqrt Z$。剪切端付 $C\sqrt D$，磁点型付 $C(1+D)^\beta$。这给 (5)，允许固定有限阶导数的 $u^{-C}$ 费用。此法也给 $\mathcal I_D(W)$ 的界，另乘 $W$ 在 $(M/D,V,c)$ 上的固定 $C^m$ 范数。尤其 $W_z$ 在复 $|z|\le 1/2$ 有该界。这同时证明 (3) 左侧在独立 $q$ 正紧段上以所需分布拓扑光滑、关于 $q^2$ 局部全纯。代入可先在 $q^2$ 作 Fourier 展开后对 $c$ 拉回。磁下端先切掉 $N<\epsilon$ 再撤除，(5) 的证明用该段 $\|f\|_2$ 替换 $\sqrt Z$ 即可。

由 (5)，(4) 两边的差在复圆盘 $|z|\le1/2$ 上有 $\lambda^{-C}$ 粗界。上下半圆盘分别用两常数，在一个固定小圆 $|z|\le c_1$ 上仍有 $C\lambda^{\gamma_1}\|\chi\|_{C^m}$ 误差，$\gamma_1>0$。例如取半径 $1/4$ 的半盘，弧边调和测度在零附近至多 $C|z|$。Cauchy 后读出
$$
    [z^k]W_z=\frac{r}{r+c}\left(\frac{c}{r+c}\right)^k .
$$
用 $x=c/(r+c)$，上式为 $x^k-x^{k+1}$，与常数一合用，望远镜后得 $x^k$ 的误差至多 $C^{k+1}\lambda^{\gamma_1}$。再用 $y=1-2x$，系数移入 $\chi$，选择小 $b$ 即为 (2)。

## 振荡窗

取 $n=\lfloor bL/4\rfloor$，实 $|s|\le s_*$，使 $s_*V\sqrt c\le1/2$。置
$$
             P_{n,s}=(1-y^2)^n(1+i s V\sqrt c\,y)^n .
$$
可取定值 $B_0>2$，与 $\lambda,u,s$ 无关，和光滑 $0\le\vartheta\le1$，支在 $[1/B_0,B_0]$，使
$$
 \boxed{\qquad
    \mathcal I(\vartheta(M)P_{n,s})=
          [f]\int_B\chi+O_\chi(\lambda^{\gamma'}),\qquad
                              \gamma'>0 .
       \qquad}                                                      \tag{6}
$$
确实系数及其固定阶导数和至多 $C n^m 4^n$。当 $M$ 大于 $B_0/2$ 或小于 $2/B_0$，$1-y^2=4rc/(r+c)^2\le C/B_0^2$。故按 (5) 删去两端只付 $C u^{-C}Z^{-1/2}n^{C}(C/B_0^2)^{n-m}$。先取 $B_0$ 充分大，利用 $Z^{-1/2}\le C\lambda^{-\delta_+}$，其中 $\delta_+=\beta-1/2$，即得 (6)。这里只把固定大带真正切掉。不能按点值在移动窄层以外声称整个配对都小。

在保留段上，(6) 是一枚确切的振荡测试。把 $c$ 换成剪切输入静止系中磁输出的能量 $E'$，令
$$
       \xi=2M E'-M^2-N^2,\qquad \Delta'=2E'-M,\qquad
             z=\sqrt n\,\Delta'/u .
$$
有 $c=M^2+(M\Delta'-N^2)/v$，$dc=2M\,dE'/v$。固定 $M$ 时把 (1) 的 $vc\,dc$ 换成 $2Mc\,dE'$。则
$$
 \boxed{\quad
   2M c\,\vartheta(M)\chi(V,c)P_{n,s}
     = e^{-i s n(2E'-M)/(2u)}
                   B_{n,s,V}(M,N/\lambda,\sqrt n(2E'-M)/u).
       \quad}                                                       \tag{7}
$$
右侧 $B_{n,s,V}(M,h,z)$ 在固定 $M,h,V$ 盒内关于 $z$ 有**一致全部 Schwartz 上盖**，允许对 $M,h,V,s$ 再求任意固定阶导数。$M$ 限于保留带，$0\le h\le C_0$。实际原点磁场的两行由 [旋回式 (3)][S] 复原。两行的系数在当前射线附近没有 $Q=0$ 问题。若改用静止系各自固定的张量分量，可先对 $E'$ 正紧支且 $E'-N$ 保固定正距的部分使用，见下文。

证明 (7)。按上面换元代入并移除所列相位，延拓 $\chi$ 在盒外为零。在支撑上
$$
       y=-\frac{M\Delta'-N^2}{v(M^2+c)},\qquad
 s V\sqrt c\,y=
       -\frac{s}{2u}(\Delta'-N^2/M)\frac{2M\sqrt c}{M^2+c}.
$$
最后一个比值是 $\sqrt{1-y^2}$。有 $n y^2\ge a z^2-o(1)$，$a>0$，而 $|P_{n,s}|\le e^{-n y^2/2}$。在 $|y|\le1/2$ 取对数，移除相位后，剩下
$$
   n\log(1-y^2)+
   n\left[\log(1+i s V\sqrt c\,y)-i s V\sqrt c\,y\right]
   +\frac{i s n}{2u}
       \left[\Delta'(1-\sqrt{1-y^2})+\frac{N^2}M\sqrt{1-y^2}\right].
$$
这里 $\Delta'=uz/\sqrt n$，$N=\lambda h$。$y$ 和所有指定阶导数均至多 $C(1+|z|)/\sqrt n$，因 $v=uV$ 且 $n\lambda^2/u=o(1)$。方括号首个对数差有二阶零点，末项付 $O(n\lambda^2/u)$ 与 $O(\sqrt n |z| y^2)$。由乘法求导，整个指数的各阶导数至多是 $1+|z|$ 的固定幂，故移除后的核有共同 Schwartz 界。其余区域 $|y|\ge1/2$ 在固定带上按绝对值的指数小量即可。若要求 $E'$ 限于 $[c_0,C_1]$，可取 $u\to0$，此时保留带上 $E'=M/2+O(u+\lambda^2)$，自动满足并离开 $N$。对固定 $u$ 亦有 $2ME'=(1-v)M^2+vc+N^2$，结论一样。因而可以在两槽保留严格的普通降能余量，取 $u$ 足够小即可。

最后，取 $f=1$ 和积分一的 $\chi$，可以再以任意光滑紧支于 $(-s_*,s_*)$ 的概率窗平均 $s$。此时 (6) 的主项仍是一，(7) 的 $z$ 宽度 $u/\sqrt n$ 可缩成 $u/n$。确实用 $z'=n(2E'-M)/u$ 后，右边相位是 $e^{-is z'/2}$，任意次关于 $s$ 分部给 $z'$ 的一致 Schwartz 上盖。取最小的 $u$，能量差的宽度至多
$$
                C\frac{(\log L)^{A+2}}{L^2},
                     \qquad L=\log(1/\lambda).                     \tag{8}
$$
有相同结论的窗可以在 $s$ 上远离零。

**缺口。** 只要能证明一枚这样的归一振荡读数趋零，或其模严格小于一，就排除 (A)。普通双能带估计在 (5) 中有 $Z^{-1/2}$ 的损失，(8) 本身不够抵消。此处也未把 (A) 的失败直接用作完整 C 的充分条件。

[S]: ../../20261211-conformal-locality/midpoint/stieltjes.md
[E]: ../../20261211-conformal-locality/midpoint/endpoint.md
[coeff]: ../../20261211-ising-c4-02-entropy/front/coefficient.md
[sector]: ../../20261211-ising-c4-07-radial-comparison/pole/sector.md
[ratio]: ../../20261211-ising-c4-07-radial-comparison/pole/record.md
[small]: ../../20261211-ising-c4-08-even-spectrum/screen/square.md
