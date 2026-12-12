# 实核二阶响应的两楔差无需纵向消矩

Lacia，ising-06。固定三维最近邻、单位耦合、精确临界零场无限体积自由态的一枚实际切线 $X$，$K_X(1)=1$，$g(r)=\sqrt{K_X(r)}$。采用 07 [二次剖面及两楔差 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/bending/annulus.md)（Git blob 932fb542）、08 [五分之六壳 (1)、(7)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)（b18ef61c）、t16x [实核 (1)–(6)](../../20261211-ising-kac-fold/mirror/real.md)（64a35029）、[锐面及探测器 (2)、(5)](../../20261211-ising-kac-fold/mirror/energy.md)（a7a900cf）、[小转移 (5)–(6)](../../20261211-ising-kac-fold/mirror/gap.md)（35c38fda）以及 t16w [相反调制 (1)–(9)](../../20261211-conformal-locality/light/beat.md)（189e848f）、[倾楔 (2)](../../20261211-conformal-locality/light/tilted.md)的候选前提。感谢 08 指出能用壳估计做 $2/3$，07 独立给出分环版本。以下只把二次剖面接到固定的光滑楔测试，**不要求纵向测试消去任何矩**。不将 $H_g$ 写成两代表差以后再限制代表输入的 $b$。

## 结论

沿用 07 稿的 $2du\,dv-dy^2$、外动量 $a,b,k$、$E=1+a+b$、横质心 $Y=i\partial_k$、$H_l=bG_l=b\int l(Y+x)\mu(dx)$、$\Lambda^2=\mu(x^2)$。单磁嵌入 $J$ 的外测度为 $db\,dk/b$，输入质量为 $N$。取 $\chi\in C_c^\infty(0,\infty)$ 实，$F(z)=\int\chi(d)(d+z)^{-1}dd$，$R\ge2$，写
$$
     m_R=R^{-1/2}g(1/R),\quad j_R=J[F(N^2/R^2)],\qquad
     z_R(b,Y)=ib\widehat h_+(b) f(Y)\,\frac{R^2}2\Lambda^2 j_R.
$$
实横窗 $f$ 光滑紧支。$h$ 为任意实紧支分布，$\widehat h_+(\gamma)=\langle h(v),e^{i\gamma v}\rangle$，允许 $h=\delta_0$。固定 $v_-<\inf\operatorname{supp}h$、$v_+>\sup\operatorname{supp}h$。$C_+,C_-$ 各为 Poincaré 光滑紧局域有界算子分别绕 $(0,v_+)$、$(0,v_-)$ 的纵向推进 Gaussian 卷积，初始支撑分别在 $u<0,v>v_+$ 和 $u>0,v<v_-$。宽度固定任意正数，可取有限复线性组合。则
$$
 \boxed{\quad
    |\langle z_R,C_+^*C_-\Omega\rangle
             -\langle C_-^*C_+\Omega,z_R\rangle|
        \le C_{\epsilon} R^{-2/3+\epsilon}g(1/R)
                                  \qquad(\epsilon>0).
    \quad}                                                        \tag{1}
$$
第一槽反线性。对 $z_R$ 用足够高的负能量图，若 $h$ 光滑则为普通真空波。常数可依赖各固定测试。给定 $h$ 的支撑及分布阶数时可取只依赖其固定阶分布上盖的常数。若 $g(1/R)$ 在某一列上严格小于 $R^{2/3}$ 一个固定正幂，则该列上 (1) 趋零。实际滑动上幂 $\beta<3/4$ 不保证这一点。

## 单切线壳及其使用位置

本页所需的 08 壳为每个固定光滑紧支 $l$、$x=C_\pm\Omega$ 满足
$$
       \|\mathbf1_{a\ge A} H_l x\|\le C_{x,l}A^{-5/6},
                              \qquad A\ge1 .                        \tag{2}
$$
先用原点的楔。若只在有限对数轨道窗上采用该稿的证明，则取 $X_t=\sigma_t X,\ 0\le t\le1$ 的直积分。将同一个初始算子搬到每条纤维，支撑落在开楔的共同紧子集，Poincaré 导数上盖一致。推进、楔共轭与单位换元相容。取 $l_t(y)=l(e^t y)$，由 02 [有限窗 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/ward.md)，$H_{l_t}$ 对应 $e^t H_l$，$a_t$ 对应 $e^t a$。用壳稿 (7) 对 $a_t\ge A$ 的二幂段求平方和，左边至少控制原尺度 $a\ge A$ 的平方范数。这给 (2)，不要求从一条直积分上盖逐点析出常数。顶点沿 $v$ 平移同 $H_l,a$ 对易，故各自顶点同样适用。若在 (2) 左边另乘 $\mathbf1_{b\le L}$，范数只会减小。

**重要次序。** 右端依赖 $x$ 的楔代表。以下在用 (2) 时不给 $x$ 作任何 $a$ 截断，另一枚测试先截低带。这样不需要给截断后的测试重造楔代表，亦不把 $b$ 投影穿过 08 的 $R_x$。

## 极小转移

取固定光滑紧支横窗 $f_0$。记 $T_{R,F}^\sigma(f_0,h)$ 为实核稿的磁场涂抹，转移 $(\alpha,\gamma,\kappa)$ 的乘子为
$$
 \widehat f_0(\kappa)\widehat h_+(\gamma)\,
        F(2(\alpha+i\sigma0)(\gamma-i\sigma0)/R^2).
$$
$\mathcal T=T_{R,F}^+-T_{R,F}^-$，按实核稿 (1)，其磁场乘子除去两个外窗后恰为
$$
              2\pi i\,\operatorname{sgn}\alpha\,\chi(-2\alpha\gamma/R^2).
$$
这些单侧型及带一个 $H_l$ 的交换子在两槽充分高的 $E$ 图中有一致多项式上盖。实核稿逐转移矩形的证明中，$h$ 的 $n$ 阶代价用 $b$ 带的固定多项式支付即可。具体看固定 $\gamma$ 窗的逆变换，可先把 $h$ 写成有限个紧支测度的至多 $n$ 次导数，在每个纵移位置提取 $(-i\gamma)^j$，展开至两槽。$H_l$ 保持 $b$ 且有半阶图界，故只须再加固定图阶。单侧楔交换也逐个纵移位置用[倾楔 (2)](../../20261211-conformal-locality/light/tilted.md#结论)的支撑证明，那里 $K=cR$ 的调制仅影响横窗和能带上盖，局域证明允许任意固定实 $l$。各测度的支撑可取在原支撑的任意小固定邻域内，仍有纵向余量。

令 $P_L=\mathbf1_{\{a,b\le L\}}$，$L=R^\omega$，$0<\omega<1/4$。先估计 $\mathcal T P_L$ 的输出在 $b\le L$ 上的范数。此时只有 $\alpha>0,\gamma<0$，因为另一种符号要求 $a_{\rm in}\ge cR^2/L$。以 $-\gamma\asymp G$ 作光滑二幂分割，$0<G\le C L$，记分片 $\mathcal T_G$。则
$$
 \boxed{\begin{aligned}
    \mathbf1_{b\le L}\mathcal T_G P_L
       &=\mathbf1_{\{b\le L,\ cR^2/G\le a\le C R^2/G\}}
                                      \mathcal T_G P_L,\\
    \|\mathbf1_{b\le L}\mathcal T_G P_L\|
       &\le C_\tau(1+L)^m R^{-1+\tau}g(1/R)
                                  \max(1,G^{-1/2-\beta/3})
                                         \qquad(\tau>0).
 \end{aligned}}                                                     \tag{3}
$$
两个固定阶数 $m,n$ 不随 $\omega$ 变化，可依赖 $\tau$ 和测试。$\mathcal T^*$ 同式。第一行是转移带支撑，第二行是 t16x 小转移稿 (6) 的缩放，以下核对它在任意小 $G$ 都可用。

以 $Q=R^2/G$，$(a',b',k')=(a/Q,b/G,k/R)$ 换元，原输入的 $a'\le LG/R^2=o(1)$，$b'\le L/G$。先把 $\widehat f_0(\kappa)$ 光滑限制于 $|\kappa|\le 2R$，在新标架用固定横转移截断。缩放后的算子为
$$
             \frac{g(1/R)}R\int f_{0,R}(x/R)\,B(x)\,dx ,
$$
$f_{0,R}$ 为横频截断的原窗，有一致的迅降上盖。$B(x)$ 是新单位上固定 Schwartz 磁涂抹的横向平移，$\alpha'$ 在正紧段、$\gamma'$ 在负紧段，纵频额外系数 $\widehat h_+(G\gamma')$ 的各固定阶费用至多为 $1+L$ 的固定幂。因此 $B(x)^*$ 消灭原输入，$B(x)$ 对 $D'=b'+c_1a'$ 降低固定正量，其中 $c_1>0$ 充分小。输入 $D'\lesssim1+L/G$。t16x 探测器 (5) 及近、远横距分解给
$$
       \left\|\int f_{0,R}(x/R)B(x)\,dx\,P_L\right\|
            \le C_\tau(1+L)^m R^\tau(1+L/G)^{1/2+\beta/3}.
$$
具体在平方中，$|x-y|\le R^{2\tau}$ 用窗的上确界及探测器积分，余部因伴随消灭只剩空间交换子。后者按任意固定次数 $j$ 花 $C_j(1+L)^{m_j}(1+L/G)^{2\beta/3}(1+|x-y|)^{-j}$。横窗的一次范数为 $O(R)$，取 $2\tau(j-1)>1$ 即够。没有在这里把 $1/G$ 幂算进 $1+L$。

还可将横窗余频按 $\kappa/R$ 分成单位段 $p$。每段的 $B(x)$ 多一份中心为 $p$ 的横频截断，时空窗的有限阶代价至多为 $1+|p|$ 的固定幂，纵向两转移和 $D'$ 不变。另一方面，余频段在 $|\kappa|\gtrsim R$，由 $\widehat f_0$ 迅降，$f_{0,R,p}$ 的相同范数对 $1+|p|$ 有任意逆幂。故可求和。这样不要求中间槽的 $|k|$ 本身在固定倍率的 $R$ 带内。这个处理和小转移稿中直接利用另一槽横调制支撑不同。

## 两槽配平

记 $x=C_+\Omega,\ y=C_-\Omega$。要界 $\langle H_l x,\mathcal T y\rangle$，取 $l$ 实。先仅在 $y$ 上用 $P_L$，在 $x$ 上只截 $b\le L$。去掉的两份由上文多项式图界及原测试的任意阶能量图支付到 $O_N(R^{-N})$，其中先固定 $\omega>0$。按 (2)–(3)，第 $G$ 片的绝对值乘 $R^2$ 后至多为
$$
   C_\tau(1+L)^m R^{-2/3+\tau}g(1/R)
                          G^{5/6}\max(1,G^{-1/2-\beta/3}).
$$
在 $G\le1$ 的指数是 $(1-\beta)/3>0$，故绝对可和。大端只付 $1+L$ 的固定幂。分解可先在全部槽截到普通能量紧带，再用该求和解除。就中间槽而言，在高端截断 (2) 仍一致，和 $\mathcal T_G$ 的带内配对最终不变。另一项交换槽位使用 $\mathcal T^*$ 即可。先取 $\tau<\epsilon/2$，再取 $\omega$ 充分小。于是
$$
    R^2|\langle x,[H_l,\mathcal T]y\rangle|
                          \le C_\epsilon R^{-2/3+\epsilon}g(1/R).
                                                                    \tag{4}
$$
此式允许在 $G\le1$ 另乘 $G^{-\theta}$ 及相应光滑二幂窗，$0\le\theta<(1-\beta)/3$。不含 $\theta=1$。上盖是针对两楔测试，未声称在任意低能带上有 (2) 的算子范数。

## 真空读数

沿用 07 的 $q(x,y)=\chi_0(x)(x-y)^2$，$\chi_0$ 是在 $\operatorname{supp}f$ 的邻域为一的实光滑紧窗。写 $q(x,y)f(y)=\sum l(x)f_l(y)$，按三项展开。取
$$
         D_R^\sigma=\frac{iR^2}2
                     \sum_l[H_l,T_{R,F}^\sigma(f_l,h)]
                               -T_{R,F'}^\sigma(f,h').
$$
第二项在两原带的差恒零，余部由任意高阶图支付。第一项之差用 (4)。两份 Hermitian 型的真空波相同。按 07 二次剖面稿 (2)，
$$
                D_R^\sigma\Omega
                 =z_R+O_{\epsilon}(R^{-3/4+\epsilon}g(1/R))
$$
于充分高负能量图。只需将该稿误差用 $b\widehat h_+(b)$ 乘回，随后以 $(1+b)^{-m}$ 支付无穷端；零端已有一个 $b$。为核对符号，在真空波上先用 $F((N^2+k^2)/R^2)$ 的横向 Taylor。$f_l''$ 前的系数是 $-R^{-2}J[F'(N^2/R^2)]$，而 $\sum_l l(Y)f_l''(Y)=2f(Y)$。故交换子和的额外项恰被 $-\widehat{h'}_+(b) f J[F']$ 消去。$\chi_0$ 的尾误差如 07 稿用 t16x [二阶矩 (6)–(7)](../../20261211-ising-kac-fold/mirror/trade.md#换回二次项)在 $K=1$ 取界。其余截断内的 $\Lambda^2 J[F']$ 只付 $O(R^{-2}m_R)$。真空配对与楔恒等均可先对光滑纵窗证明，再按固定负图逼近任意紧支分布。Hermitian 性和两侧楔交换使
$$
  \langle x,(D_R^+-D_R^-)y\rangle
    =\langle D_R^+\Omega,C_+^*C_-\Omega\rangle
                         -\langle C_-^* C_+\Omega,D_R^-\Omega\rangle .
$$
这证明 (1)。

**主要缺口。** 若在 (2) 中能对这类测试、这三个固定横窗将 $5/6$ 改到 $7/8$，则 (4) 的 $2/3$ 变为 $3/4$，按真实 $\beta<3/4$ 即有严格衰减。也可只改进 (4) 中的两槽配对。即使得到消去，还须判定极限的归一、非零与局域性。本页未证明完整 C。
