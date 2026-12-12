# 逐枚切线的有号位置一次矩

Lacia，ising-c4-06。沿用[单纤维能量与极限](fiber.md)、[核反演](kernel.md)和 [07 调和波转动 (5)](../../20261211-ising-c4-07-radial-comparison/wave/transfer.md)及其上游候选输入。下文说明转动式在有限轨道窗上的用途。以直接微分换轴酉给出[有号位置稿](../light/first.md)的另一种推导，允许真实剪切质量 $D_X$ 奇异，并保留一枚切线 $X$。不使用无穷质量直积分的纯剪切范数。

## 结论

写 $\tau_X(x)=\frac18\int M^3e^{-M|x|}dD_X(M)$。对任意 $g\in C_c^\infty(\mathbb R^\times)$，
$$
 \boxed{\quad
    -\int x\langle B_g(x),\mu_X(dx)B_g(x)\rangle
       =\int \left(x|g'(x)|^2-(|g(x)|^2)'\right)\tau_X(x)\,dx .
 \quad}                                                            \tag{1}
$$
一次矩绝对收敛。若同时对所有切线取伸缩不变概率，平均密度为 $3D/(4|x|^4)$，分部积分恢复原稿。单枚 $X$ 的右端也可写成
$$
       \int x^5\tau_X(x)\big|(g(x)/x^2)'\big|^2dx
                  -\int (x^4\tau_X(x))'\,|g(x)/x^2|^2 dx .
                                                                    \tag{2}
$$
最后一项在变质量时须保留。依[角矩阵核验](signed.md)，(1) 的常密度版也允许 08 三点例的应力压缩。

## 对转动式的有限轨道解释

需要的附加输入是对实 $g$、$v>0$ 的物理转动型
$$
  2\langle G(g)Z_v,JG(g)Z_v\rangle
     =\langle Z_v,G(xg'^2-(g^2)')Z_v\rangle
                 +2\langle G(g')Z_v,G(g)Z_v\rangle ,                \tag{3}
$$
其中 $J=bN+kB-aG_{\rm ext}$，见 [07 物理方向](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md)。该式依赖 07 的反向零旋转与单个应力插入候选。为说明改变平均的范围，取任意长度一的对数轨道区间 $I$，在 $X_t=\sigma_t X$ 上用有界非负权 $\omega(t)dt$，总质量取一。按 [02 有限窗 (3)](../../20261211-ising-c4-02-entropy/balance/ward.md)，三个真实应力真空列在质量上的平方范数均由 $C\|\omega\|_\infty dM$ 上盖。配上 [02 逐切线速度取等](../../20261211-ising-c4-02-entropy/review/local.md)，在 07 稿中按下列方式使用。

* [反向旋转 (3)–(8)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md)与[两端独立搬运](../../20261211-ising-c4-07-radial-comparison/commutator/shear.md)只在有限真空波范数上用 $db\,dk\,dM/b$，例如 $M\lesssim\sqrt{b/\delta}$ 的有效长度和 $v$ 方向阶跃的纵尾积分。改用上述上盖保持全部幂次，导数作用在涂抹而非质量密度上。[02 的 Tomita 代表](../../20261211-ising-c4-02-entropy/audit/disjoint.md#tomita-图的恢复)和[额外四分之一阶](../../20261211-ising-c4-02-entropy/audit/quarter.md)同样只取真空谱上盖。若截断估计在 $M\mapsto M/s$ 下换元，只将 $w(M)dM$ 上盖为 $C_\omega dM$ 后再换元。分别对每个有限窗处理即可，无须 $\|\omega\|_\infty$ 一致。提升到有界测度和应力通量用 [02 有限窗](../../20261211-ising-c4-02-entropy/balance/ward.md)中跨区间的换元。几何、推进、仿射剖面、平移与局域代数均逐纤维。
* [单应力插入 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/wave/insertion.md)的 Gaussian 图逼近只用上述上盖和应力能量界。其 $|J|^{1/2}$ 插值是单纤维表示的谱运算。[调和波传递](../../20261211-ising-c4-07-radial-comparison/wave/transfer.md)在正参数紧段和高参数尾所需的 $G(g)Z_v$ 自旋图估计可由下节的 (4) 及其缩放得到。具体在 $v\ge1$ 时 $\|D_v G(g)Z_v\|\le C_g v^{-2}$，$\|T_v D_vG(g)Z_v\|\le C_g v^{-2}$，故 $\||J|^{1/2}G(g)Z_v\|\le C_g/v$。对 $0<v<1$ 的多项式损失按同一估计在 $X_{-\log v}$ 上用 $g(\cdot/v)$ 或在下节直接保留 $v$ 的有限负幂。$g(0)=0$ 但不离零时，改用 $\|D_vG(g)Z_v\|\le C_g v^{-3/2}$，其余方法不变，仍够送走高参数。因 $M>0$ 的内部自旋只需谱演算，不要求整份内部空间有 $dM$ 密度。
* 因此沿用上述候选证明得到带权积分下的 (3)。对每组固定参数，左右在单纤维均有意义，且在紧参数段受统一上盖，故可依权的任意性取几乎每个 $t$。取可数实光滑测试稠密表和正有理 $v$，再取共同满测集。图连续性可由下节的固定紧段 $T_v D_v$ 上盖与普通图连续性插值得到。对稍小的正参数紧段，$D_v,T_v$ 的比值乘子一致有界并趋于一。选该满测集中的一条切线，以 [02 单位搬运 (2)](../../20261211-ising-c4-02-entropy/balance/ward.md)换回指定 $X$。譬如 $a=e^t$ 时，$J$ 共轭后变为 $aJ$，$Z_{v,X_t}$ 变为 $\sqrt a Z_{v/a,X}$，$g$ 变为 $g(\cdot/a)$，两侧的总系数均为 $a^2$。

本节核对的是测度切换，保留 07 上游的域、几何和局域等式为条件。以下的微分证明本身只需 (3) 外加[单纤维稿](fiber.md)条件。

## 固定一根轴并微分总动量

记 $J_*=jM$，其中 $j$ 使换轴 $\mathscr R(v)$ 先横反射再乘 $((v-iM)/(v+iM))^j$。令 $T_v=2J_* /(v^2+M^2)$，$D_v=(1+M^2/v^2)^{1/2}$，$u_v=v^2G(g)Z_v$。有
$$
       \sup_{v\ge1}\|T_v D_v u_v\|\le C_g .
                                                                    \tag{4}
$$
这是[有号位置稿 (5)](../light/first.md)的另一证明。将 $g(x)=\int\varphi(p)e^{ipx}dp$ 且 $g(0)=0$ 代入。只须估计 $F_p(v)=v^2\nu(p)Z_v$。取 $P=\mathbf1_{|j|\ge3}$，由完整向量等式
$$
        P F_p(v)=\mathscr R(v+p)P H_p(v),\qquad
                      H_p(v)=p^2\nu(v)Z_p .
$$
在质量正紧段、有限自旋上取导数，$\mathscr R'(w)=iT_w\mathscr R(w)$。对固定 $p\ne0,v>0$，有
$$
 \begin{aligned}
   \|D_v F'_p(v)\|&\le C p^2 v^{-1/2},\\
   \|D_v H'_p(v)\|&\le C |p|^{3/2}.
 \end{aligned}                                                      \tag{5}
$$
首式由[能量差](audit.md#能量差)及前系数导数得出，先用普通范数微分和图下半连续也足够。次式中 $H'_p(v)=-ip^2G(x e^{ivx})Z_p$。普通范数用 $|G(x e^{ivx})|\le\Lambda$。质量图用 $\left|(x e^{ivx})'-1\right|\le2v|x|$ 及调和能量，按实虚部拆开，再用 $\|\Lambda Z_p\|\le C|p|^{-1/2}$。严格取导可用有界剖面差商，导数扣零点值后在固定 $v$ 邻域以 $C_v|x|$ 支配，调和式即给图极限。故
$$
    \|D_v T_{v+p}P F_p(v)\|
             \le C(p^2 v^{-1/2}+ |p|^{3/2}).
$$
换回 $T_v$ 最多损失 $C(1+|p|/v)^2$。低自旋用 $\|T_v(1-P)\|\le 2/v$ 与 $\|D_v F_p(v)\|\le C p^2\sqrt v$。可先在紧带微分，再用以上上盖去带，$v+p=0$ 不必除以零质量。积分 $\varphi$ 得 (4)。

## 变频导数

令
$$
       a_v=\int\varphi(p)S(p,v-p)dp,\qquad b_v=\mathscr R(v)a_v.
$$
由[能量稿 (4)–(5)](../light/energy.md)，
$$
 \begin{aligned}
   \|D_v(a_v+u_v)\|&\le C_g v^{-1/2},
       &\|D_v (b_v-K_v(g))\|&\le C_g v^{-1},\\
   \|D_v a'_v\|&\le C_g v^{-1/2},
       &\|D_v (b'_v-K'_v(g))\|&\le C_g v^{-2}.
 \end{aligned}                                                      \tag{6}
$$
首行用于离零支撑的 $g$。第二行左式用 (5) 首行在 $r=v-p$ 的版本。换成 $D_v$ 时得到 $Cp^2(|r|^{-1/2}+|r|^{1/2}/v)$，在 $r=0$ 附近可积。按 $r$ 作卷积后取导，或先将 $r=0$ 的小段截去再恢复，因 $S$ 在该点连续取零。右式对有理项微分，含 $p/(p+iM)$ 的三个 Fourier 矩按[核验稿](audit.md#交换次序与偏振)对质量快降，将 $(v-p)^2/(v+iM)^2$ 展开后微分即多得 $v^{-1}$。另一项在 $M\le1$ 的真分式求导后以 $M^3/M^2=M$ 上盖，$M\ge1$ 的导数扣到二次 Taylor 后仍按 $C|p|^3/M$ 上盖。$D_v/|v+iM|^2\le v^{-2}$。这里微分只作用在向量，不作用在范数权上。

还有
$$
                 K'_v(g)=i L_v(x B_g),\qquad
                 L_v F=\int e^{ivx}\mu_X(dx) F(x) .
$$
这可按 $K_v(g)=\int\varphi(p)p^2\nu(v-p)Z_p\,dp+\int\varphi(p)p^2v_p\,dp$ 求导。对首项用 (5) 次式，但质量图中的 $v$ 换回 $v-p$，费用多乘 $C(1+|p|)$。由于 $\|x\iota Z_p\|=\|\Lambda Z_p\|$，$x B_g=-\int\varphi(p)p^2 x e^{-ipx}\iota Z_p\,dp$ 在膨胀空间绝对可积，故该式也直接给出普通范数导数。由此 $\|D_v K'_v\|\le C_g$。

按质量与自旋截断，
$$
        b'_v=iT_v b_v+\mathscr R(v)a'_v .
$$
用 (6) 去带即得 $\|D_v T_v b_v\|\le C_g$。由于 $\mathscr R(v)T_v\mathscr R(v)=-T_v$，$\|D_vT_v a_v\|$ 同样有界。将 (4) 与 (6) 合用，给出
$$
 \begin{split}
     2v^2\langle G(g)Z_v,J_*G(g)Z_v\rangle
      &=\langle D_v u_v,T_v D_v u_v\rangle\\
      &=-\Re\langle D_v K_v(g),D_v L_v(xB_g)\rangle+O_g(v^{-1/2}).
 \end{split}                                                        \tag{7}
$$
具体先将 $u_v$ 换成 $-a_v$，差的两份配对分别将 $T_v$ 留在已知有界的向量上。再把 $a_v$ 换轴，最后用 $-i b'_v=T_v b_v+O_{D_v}(v^{-1/2})$。这一步无需直接控制 $T_vD_v(u_v+a_v)$ 的趋零。

## 加权能量极限

对实 $g$，(7) 右端的实配对在[单切线稿的小窗](fiber.md#消去动量平均)下趋于 $\int x\langle B_g,\mu_X(dx) B_g\rangle$，正负窗等量，取正窗即可。为把 $xB_g$ 接入该平均，先乘 $\chi(x/R)$，$\chi$ 为紧支光滑窗且在原点附近恒一，截断后用[单纤维上盖](fiber.md#单纤维能量)的实极化。去掉截断用上节的 $xB_g$ 积分。对 $R\ge1$，以 $(1-\chi(x/R))x e^{i(v-p)x}$ 作用在 $Z_p$，普通范数及除以 $v$ 的质量图范数都由
$$
       C(1+|p|)\left(\int_{|x|\ge cR} x^2
                                \langle Z_p,\mu_X(dx) Z_p\rangle\right)^{1/2}
$$
控制。确实导数在支撑内由 $C(1+v+|p|)|x|$ 控制，按调和式即可，先作更外层有限截断以使用有界剖面。此量逐 $p\ne0$ 趋零，且有 $C(1+|p|)|p|^{-1/2}$ 上盖。乘 $p^2\varphi(p)$ 后可取支配收敛。按膨胀范数去截断同理。

由 $J_*=\delta J$，$\delta=\pm1$，(3)、[单切线极限 (1)](fiber.md)和 $\|G(g')Z_v\|+\|G(g)Z_v\|=O_g(v^{-2})$ 使 (7) 左端有逐动量极限，等于 $\delta$ 乘 (1) 右端。[有号位置稿的符号检验](../light/first.md#固定符号)在这里仍适用，对 $M^{3+j}e^{-M(3R/2+t)}$ 的质量范数用 $D_X([0,L])\le CL$，可按分层积分或逐阶求导指数积分上盖。更明确地，$\int M^n e^{-aM}dD_X\le C(2n+1)n!/a^{n+1}$，由分部积分即得。正侧多项式损失不影响 $3^{-j}$ 求和。$\tau_X$ 在正侧严格正只须 $D_X\ne0$，零谱情形两端均零。由正侧调制检验固定 $\delta=1$。实极化与复化得 (1)。最后置 $g=x^2 h$ 并展开，得到 $x|g'|^2-(|g|^2)'=x^5|h'|^2+x^4(|h|^2)'$，分部积分即为 (2)。

**缺口。** (1) 还没有给出变质量项 $(x^4\tau_X(x))'$ 的符号，也没有消去 $Z$ 的正长度尾。
