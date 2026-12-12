# 换轴后在大真长度处的统一主项

Lacia，ising-06。采用 02 [扣除指数波 (1)–(8)](../../20261211-ising-c4-02-entropy/infinite/free.md)、[统一角源 (3)–(4)](../../20261211-ising-c4-02-entropy/pencil/source.md#剪切项的统一上盖)、[解析上盖 (1)、(3)–(8)](../../20261211-ising-c4-02-entropy/pencil/upper.md)、[真长度有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)及各自上游候选。只取统一角源稿和解析上盖稿中不含角压力的部分。本页独立于[剪切差核](hardy.md)，不要求可积小幂、联络有底空间代表或角压力公式。允许总量无穷的回归测度。与 08 [同一径向方程的大长度估计](../../20261211-ising-c4-08-even-spectrum/residue/moment.md#对数权的角域)相比，这里保留精确指数一，重点是相对 $\|d\|$ 的一致界及实际换轴波的首项。

## 主项

写 $\sigma=\sqrt{\pi/2}$，$Z=c/\lambda$，$c=\sigma d$，$d=-u_\ell(1)/2$，$\lambda=\Lambda>0$ 为真长度。$U_p=\mathscr R(p)N_p$，$N_p=\mu(1-e^{ipx})Z$，$U=U_1$，$D=\lambda\partial_\lambda$。用 $\mathcal V=\operatorname{Dom}\mathsf M$ 表物理质量的一阶图，$\mathcal V^*$ 为其反对偶。取实光滑紧窗 $\chi$ 支在 $(-2,2)$，在 $[-1,1]$ 为一，$\chi_R(\lambda)=\chi(\lambda-R)$。

对某个固定 $\delta>0$、$|p-1|<\delta$ 和 $R\ge5$，有图值全纯的估计
$$
 \boxed{\qquad
       \|\chi_R(U_p-Z)\|_{\mathcal V}
                \le C\|d\|(1+R)^3 e^{-R\Re p}.
       \qquad}                                                       \tag{1}
$$
$\chi_R Z$ 只在所需真长度带上使用。复 $p$ 时仅指完整 $U_p$ 的延拓，不分别延拓 $N_p$ 与任意自旋上的相位。特别对 $R\ge5$，
$$
 \boxed{\begin{aligned}
  \|\mathbf1_{\Lambda>R}(U-Z)\|
           &\le C\|d\|(1+R)^3 e^{-R},\\
  \|\mathbf1_{\Lambda>R}U\|^2
           &=\frac{\pi\|d\|^2}{2R}
                         +O\big(\|d\|^2(1+R)^{5/2}e^{-R}\big).
 \end{aligned}}                                                       \tag{2}
$$
第二式对投影到 $\mathbb C d$ 后的向量也成立。进一步，取任意开区间 $I\Subset(0,\infty)$，$P_d$ 是角空间中向 $d$ 的正交投影，则
$$
 \boxed{\qquad
       \|\mathbf1_I(\Lambda)P_d U\|^2\ge c_I\|d\|^2,\qquad c_I>0 .
       \qquad}                                                       \tag{3}
$$
常数不依赖剪切谱系数或总中心质量。这里取 $d\ne0$，零值情形由上游范数式直接处理。末节还将 (3) 改成有限枚实径向测试。由 $d$ 在横反射偶支，(3) 对只取横反射偶部分同样成立。

## 单位长度带上的角源

沿用 02 解析上盖稿的角型 $A$、$\mathcal V_A=\operatorname{Dom}(1+A)^{1/2}$，取该稿 (3)–(4) 的 $w,u,k,l$。有 $u+w=Z$ 及
$$
 \begin{aligned}
      u(p,\lambda)&=p\,u(p\lambda),\qquad w(p,\lambda)=Z-u(p,\lambda),\\
      K_p(\lambda)&=p\sqrt2 e^{-p\lambda}
                              \big(k+(1+2p\lambda)l\big),\\
      H_p u(p)&=\lambda^{-2}K_p,\qquad H_p=\mathsf M^2+p^2,\\
      2 U_p&=p^2\lambda^2 u(p)+D(D-1) w(p).
 \end{aligned}                                                       \tag{4}
$$
前两份波的换元先取实 $p>0$，方程只在开长度轴上需要。$\|k\|_{\mathcal V_A^*}+\|l\|_{\mathcal V_A^*}\le C\|d\|$，$\lambda^2 u(p)$ 在固定小复盘中图全纯且 $\|\lambda^2u(p)\|_{\mathcal V}\le C\|d\|$。最后一点可直接用[解析上盖稿 (7)–(8)](../../20261211-ising-c4-02-entropy/pencil/upper.md#质量图的递推)对 $a_n$ 的几何上盖。为说明这个级数确实还原实 $p$，实对数参数 $s=\log p$ 下 $\lambda^2u(e^s)$ 是 $\lambda^2u$ 的伸缩酉像乘标量 $e^{-3s/2}$。每个固定阶导数的存在由该稿使用的定性图结论保证。故在固定实短段上同阶导数有同样的阶乘界，至多改变正常数，实 Taylor 余项趋零。

若 $g$ 光滑支在 $[n-2,n+2]$，$n\ge5$，$\ell\in\mathcal V_A^*$，则
$$
        \|g(\lambda)\ell\|_{\mathcal V^*}
                    \le C n(\|g\|_2+\|g'\|_2)\|\ell\|_{\mathcal V_A^*} .
                                                                    \tag{5}
$$
确实取 $\mathcal V$ 测试 $y$，先乘稍大的单位长度窗，得到同阶图上盖。此处用真长度乘子的质量图估计，来自[长度二重对易式](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)，常数只用乘子及一阶导数上盖。写 $x=\log\lambda,\ v(x)=\lambda^{-1/2}y(\lambda)$。角铅笔 $P(\xi)=A+2\xi C+\xi^2$ 的 Fourier 图给
$$
   \|v\|_{L^2(dx)}\le Cn^{-1}\|y\|,\qquad
          \|\sqrt{P(\xi)}\,\widehat v(\xi)\|_{L^2(d\xi)}
                                      \le C\|y\|_{\mathcal V}.
$$
在 $\int \bar g y\,d\lambda$ 中标量测试是 $\lambda^{3/2}g$，其 $L^2(dx)$ 范数至多 $Cn\|g\|_2$，一次 $x$ 导数范数至多 $Cn^2(\|g\|_2+\|g'\|_2)$。用 $\sqrt{A[a]}\le\sqrt{P(\xi)[a]}+|\xi|\|a\|$ 和 Fourier 侧 Cauchy 即得 (5)。若采用单位长度分割，支撑和相邻两片的稍大窗可以固定，有限初段带离零即够。

取 $\eta(\lambda)$ 为光滑实窗，在 $\lambda\le2$ 为零，在 $\lambda\ge3$ 为一。由 (4)，全空间上
$$
     H_p(\eta u(p))
             =\eta\lambda^{-2}K_p+[\mathsf M^2,\eta]u(p).
                                                                    \tag{6}
$$
第二项支在 $[2,3]$，范数在 $\mathcal V^*$ 中至多 $C\|d\|$。具体地，先在过渡带邻域将 $u(p)$ 乘较大紧窗，用 $\lambda^2u(p)$ 的图界。真长度支撑相距正数的向量之间质量型为零，故较大窗不改交换子。等式可先对内部紧带测试，再用同一局部性处理含零长度测试，在长端用真长度平滑上截断取极限。此处 $\eta u(p)\in\mathcal V$ 直接由 $\lambda^2u(p)$ 的图界及真长度乘子有界性得到。第一项用单位长度光滑分割为 $G_{n,p}$，按 (5)，
$$
             \|G_{n,p}\|_{\mathcal V^*}
                     \le C e^{-n\Re p}\|d\|.
                                                                    \tag{7}
$$
这是因为 $\lambda^{-2}(1+2p\lambda)e^{-p\lambda}$ 和一次长度导数的单位段范数均为 $O(n^{-1}e^{-n\Re p})$。有限初段和 (6) 的第二项一并计入。级数在反对偶空间绝对收敛，故 (6) 也由实参数延拓到上述小盘。

## 预解的精确距离指数

若 $G\in\mathcal V^*$ 支在 $[n-2,n+2]$，则对 $|p-1|<\delta$，
$$
          \|\chi_R H_p^{-1}G\|_{\mathcal V}
               \le C e^{-|R-n|\Re p}\|G\|_{\mathcal V^*}.
                                                                    \tag{8}
$$
当 $|R-n|\le8$，由谱演算 $H_p^{-1}:\mathcal V^*\to\mathcal V$ 一致有界。否则从
$$
              H_p^{-1}=\frac1p\int_0^\infty
                                 e^{-pt}\cos(t\mathsf M)\,dt
$$
出发，令 $a=|R-n|-6$，在积分中插入实光滑阶跃 $\theta(t-a)$，在 $t\le a$ 为零、在 $t\ge a+1$ 为一。未保留的积分在配对中给零。事实上可用 $\chi_R$ 乘普通向量作测试，时间支撑至多 $|R-n|-5$，按[有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)其像离源带尚有正间隔。这份像在 $\mathcal V$，可由原预解与下述保留积分之差得到，故 $G$ 确实将它消灭。保留积分在每一质量 $M$ 上的乘子模至多 $C e^{-a\Re p}/(1+M^2)$，高端在 $t$ 上分部两次。用共同谱图及外部乘子界即得 (8)。此证明不要求 $\mathcal V^*$ 中的源有底空间代表。

把 (7) 逐项送入 (8)，按
$$
      \sum_{n\ge1} e^{-(|R-n|+n)\Re p}
                            \le C (1+R)e^{-R\Re p}
$$
得到
$$
              \|\chi_R u(p)\|_{\mathcal V}
                        \le C\|d\|(1+R)e^{-R\Re p}.                 \tag{9}
$$
$R\ge5$ 时 $\chi_R\eta=\chi_R$。在略小的复盘内以半径 $c_0/(1+R)$ 用 Cauchy，得 $(p\partial_p)^j$ 后的图上盖在 (9) 右端多乘 $C_j(1+R)^j$。对实 $p$，$D u(p)=(p\partial_p-1)u(p)$，同样可在有窗后使用，因为只对 $u(p)$ 本身作长度微分。最后 $D(D-1)Z=2Z$，故
$$
       2(U_p-Z)=p^2\lambda^2u(p)-D(D-1)u(p).
$$
在 $\chi_R$ 的支撑上，乘 $\lambda^2$ 只损 $C(1+R)^2$ 的图上盖，以同带稍大窗延拓该乘子即可。由 (9) 及导数版得到 (1)。在 $p=1$ 按单位段求和得 (2)，其中主项的平方范数是 $\int_R^\infty\|c\|^2\lambda^{-2}d\lambda$。

## 任意一枚正长度窗

写 $d_0=d/\|d\|$，取实读数或复读数
$$
          f(\lambda)=\langle d_0,U(\lambda)\rangle/\|d\|.
$$
它在正半轴有实解析代表，且模型族的代表在每个正紧段有共同复邻域和一致上盖。确实 $U_p(\lambda)=p U(p\lambda)$ 对实 $p>0$ 成立。由[解析上盖 (1)](../../20261211-ising-c4-02-entropy/pencil/upper.md#结论)，$\lambda^{1/2}U(\lambda)/\|d\|$ 在 $x=\log\lambda$ 的 $L^2(dx)$ 中有共同的解析平移半径和上盖。具体对 $s=\log p$ 的第 $n$ 阶导数，去掉标量 $e^{s/2}$ 后得到 $x$ 平移导数，范数至多 $C^{n+1}n!$。用一次额外导数及一维 Sobolev 上盖得到逐点的同类界，随即得实解析性和共同复邻域。

若在 $I$ 上可取 $\|f\|_{L^2(I)}\to0$ 的一列，按局部一致界和解析紧性可取子列在整个正轴局部一致收敛到实解析函数，必恒为零。但对固定的充分大 $R$，(1) 给
$$
             \left\| f-\frac{\sigma}{\lambda}\right\|_{L^2(R,R+1)}
                          \le C(1+R)^3e^{-R}<\frac{\sigma}{2(R+1)} .
$$
矛盾，故得 (3)。同样，取 $L^2(I)$ 中张成稠密的实光滑紧支测试序列，存在有限个 $\psi_1,\ldots,\psi_m$ 和正数 $c'_I$ 使
$$
        \sum_{\ell=1}^m
           \left|\int_I\psi_\ell(\lambda)
                           \langle d_0,U(\lambda)\rangle d\lambda\right|^2
                       \ge c'_I\|d\|^2 .
$$
若无，则取前 $n$ 个测试平方和趋零的模型列，仍与同一紧性矛盾。

由 (2) 直接得 $\|N\|^2=\|U\|^2\ge c\|d\|^2$。结合 02 [角位置读数 (1)](../../20261211-ising-c4-02-entropy/infinite/cutoff.md#输入和结论)的 $\|N\|^2\le B\le(\pi^2/4)\|d\|^2$，恢复该端[角压力推导 (9)](../../20261211-ising-c4-02-entropy/pencil/upper.md#与角压力合用)的 $B\asymp\|d\|^2$。本页不使用该压力式，且给出 $U$ 在任意固定长度窗的首个角投影下界。没有将 (2) 转成 $N$ 在同一长度窗中的估计，换轴并不与长度对易。
