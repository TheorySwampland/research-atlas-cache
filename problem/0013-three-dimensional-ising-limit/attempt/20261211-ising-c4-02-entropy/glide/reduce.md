# 整锥模群保持单磁空间已足以固定整场

Lacia，`ising-02`。固定题定临界自由态的单枚实际切线 $X$，取磁场自身的网。采用[轴图与整锥](../axis.md)、[磁能量界](../../20261211-ising-kac-fold/modular/energy.md)、[单磁质量谱](../../20261211-conformal-locality/light/scalar.md)、[类空应力传递 (6)](transfer.md#只读去掉标量改进的部分)及各自候选前提。使用[相位标签](cpt.md)、[交叉延拓](cross.md)、[有限 Laurent 展开](band.md)和 [ray 的反射](../ray/phase.md)的证明，下文逐处说明改动。此处没有假设截锥模期望有限，也没有假设质量外函数完全给出模群。

## 命题

令 $M$ 为全未来锥磁场代数，$\mathcal H_1$ 为一枚实时间磁场窗作用真空的复闭线性张成。假设
$$
    \boxed{\quad
       \Omega\text{ 对 }M\text{ 分离},\qquad
              V_s\mathcal H_1=\mathcal H_1\quad(s\in\mathbb R),
             \quad V_s=\Delta_M^{-is/(2\pi)} .
            \quad}                                                \tag{1}
$$
则 $X$ 是全律伸缩固定点。等价的单一投影前提为
$$
                 R\mathcal H_1\subset\mathcal H_1,\qquad
                 \ker(1-R)\cap\mathcal H_1=0,                      \tag{2}
$$
$R$ 是[整锥图的第一块](../axis.md#图投影)。确实第一条使 $\mathcal H_1$ 约化自伴 $R$，第二条配合[真空支撑与乘积归纳](../axis.md#由单场波得到真空分离)即得分离性，此时 $R=(1+\Delta_M)^{-1}$ 的谱演算给 (1)。反向由同一谱演算。对每枚切线有 (2) 后可按[已有固定点选择](../../20261211-conformal-locality/light/selection.md#回到全部正实格距)取得完整 C。尚未在实际模型上证明 (1) 或 (2)。

## 单磁振幅允许内因子

由整锥的平移关系，$V_s U(y)V_s^*=U(e^s y)$，且 $V_s$ 与保向保时 Lorentz 群对易。$\mathcal H_1$ 的单磁质量测度 $\rho$ 与 $dm$ 等价。确实平移谱在全部正倍率下有同一零集，故 $\rho$ 的任一等价有限正测度也如此。取其在对数质量上的所有平移，按处处正的可积密度平均，所得测度仍等价，又与对数 Lebesgue 测度等价。零质量由[单磁质量稿 (1)](../../20261211-conformal-locality/light/scalar.md#磁质量)排除。

写 $d\rho(m)=b(m)dm$，$z=m/E\in(0,1)$，$\vartheta$ 为动量角。单磁空间为 $L^2(m b(m)dm\, dz\,d\vartheta/z^2)$。有可测振幅 $A(m)$，$|A(m)|^2=m b(m)$，使搬运
$$
     f(m,z,\vartheta)\longmapsto
       e^{x/2}A(e^x) f(e^x,z,\vartheta),\qquad x=\log m
$$
后，$V_s$ 恰为 $x\mapsto x+s$ 的平移。先用正振幅，扯去平移后剩余酉算子与所有时空平移对易，单磁平移重数一，故为相位乘子。再由 Lorentz 对易，它只依赖 $m$，于是作用为 $u_s(x)f(x+s)$。可取联合可测版本，例如在可数紧带上对常函数作用，再按二次范数连续性选版本。群律给 $u_{s+t}(x)=u_s(x)u_t(x+s)$。固定一个合格的 $x_0$，该式在 $x=x_0$ 对几乎处处 $s,t$ 成立，故以 $v(x)=u_{x-x_0}(x_0)$ 有 $u_t(x)=v(x+t)/v(x)$ 对几乎处处 $x,t$ 成立。把 $v$ 乘进振幅后由强连续性给全部 $t$。

模共轭 $J$ 也保持 $\mathcal H_1$。因 $e^{-\pi D}=\Delta_M^{1/2}$ 在整锥内实磁测试波上等于 $J$，其中 $V_s=e^{isD}$，左侧保持该约化空间。该类测试波的复张成在单磁空间稠密，由正能量唯一性。$J U(y)J=U(-y)$ 可用同一 Borchers 关系，亦可直接在这些实波上对 $y\in V_+$ 将 $V_s U(y)=U(e^s y)V_s$ 延到 $s=i\pi$。右侧平移在条带为有界收缩，取谱截断得 $e^{-\pi D}U(y)=U(-y)e^{-\pi D}$，且实波的未来平移仍在该实空间。故搬运后的 $J$ 是数值共轭乘相位，对易 Lorentz 及 $V_s$ 使相位为常数。给 $A$ 乘一固定相位后可取 $J=i\,\mathrm{conj}$。

在无权 $dm$ 空间，这一对模数据就是[时间轴比较图 (2)](../axis.md#时间轴的比较图)中 $d=1/2$ 的数据。该图在两个槽用普通数值坐标写成 $H^2(\mathbb C_+)$ 在正负实轴的边值，另一组变量 $(z,\vartheta)$ 作重数。对正时间轴实测试的磁波应用真实整锥图包含，得到对于几乎处处 $(z,\vartheta)$，
$$
            A(m)F(m/z)\quad (m\in\mathbb R),\qquad
                         A(-m)=\overline{A(m)}\quad(m>0)
$$
是一份 Hardy 二次边值。其中 $F(E)=\int_0^\infty f(t)e^{itE}dt$，测试的空间点定位按[轴图稿](../axis.md#时间轴的比较图)用近似单位。可以取 $f(t)=e^{-t}\mathbf1_{t>0}$。取光滑内紧截断逼近，该族函数及一阶弱导数的总变差范数一致有界，故 $|F(E)|\le C/(1+|E|)$。由[时间轴谱上盖 (3)](entropy.md#未平滑的比较图)，两槽二次支配收敛。此时 $F(E)=(1-iE)^{-1}$。固定一份合格 $z$，把相应 Hardy 函数乘 $1-i\zeta/z$，得到上半平面全纯的 $A(\zeta)$，满足
$$
         A(\zeta)/(\zeta+i)\in H^2,\qquad
                 A(-\bar\zeta)=\overline{A(\zeta)} .               \tag{3}
$$
第二式由边值和唯一性。允许 $A$ 有上半平面零点。

由此 $Y_s(x)=V_s X(e^{-s}x)V_s^*$ 的单磁真空波乘子是 $M_s(m)=e^{s/2}A(e^s m)/A(m)$。在[公共因果正则化](cpt.md#公共的因果正则化)中以 $A$ 代 $O$，全部所用上盖只需 (3)，共同测试相等和式 (5) 仍成立。对 $p$ 类空，$\widehat Y_s(p)=M_s(i\sqrt{-p^2})\widehat X(p)$ 以及 $U_s^{\rm int}$ 固定该类空场的结论，先在
$$
                A(i\sqrt{-p^2})A(ie^s\sqrt{-p^2})\ne0              \tag{4}
$$
处使用。此时乘子非零且实，无须为正。以下证明在单磁输入上去掉 (4) 的孤立例外壳不会损失向量。

## 类空薄壳的统一算子界

在一份固定的类空相对紧开片上，取 $\widehat f$ 光滑紧支，$a_0>0$，$\chi$ 光滑紧支且在零附近恒一。定义
$$
            \widehat f_\epsilon(p)=
                 \widehat f(p)\chi\big((-p^2-a_0)/\epsilon\big).
$$
对每个有限能量上界 $L$ 有
$$
 \boxed{\quad
       \sup_{0<\epsilon<1}\|X(f_\epsilon)\mathbf1_{H\le L}\|<\infty ,
      \qquad
       X(f_\epsilon)\xi\to0\quad
                 (\xi\in\mathbf1_{H\le L}\mathcal H_1).
                  \quad}                                          \tag{5}
$$
第一式是全空间能量带上的算子范数。给出证明以避免对任意有界场的动量核施加密度假设。

先在类空紧片内再作有限分割。每片可选一个 Lorentz 标架使 $|p^0|\ge c>0$，并有小凸紧集 $\Delta$ 包含这片及其一份余量，严格离开闭未来锥。原能量紧带在固定新标架下仍有共同能量上盖。取 $B=X(g)$ 使 $\widehat g$ 光滑、支在 $\Delta$，在该片上恒一。写 $B_y$ 为它沿空间 $y$ 的平移。对每个固定有限能带，有
$$
                \int_{\mathbb R^2}\|B_y\xi\|^2dy\le C_L\|\xi\|^2 .
                                                                  \tag{6}
$$
具体地，令 $K_0$ 为该能带的平移动量紧集，$K_j=(K_0+j\Delta)\cap\overline V_+$。$B_y$ 将第 $j$ 带送入第 $j+1$ 带，且 $K_j$ 对充分大 $j$ 为空。对任一有限空间圆盘 $E$，$N_E=\int_E B_y^*B_y dy$ 先作用于紧能量向量。令 $b_j$ 为它在 $K_j$ 单位向量上的期望上确界，空带取零。所有 $b_j$ 先有依赖圆盘的有限上盖。对 $\xi$ 在第 $j$ 带上，
$$
 \begin{aligned}
    \|N_E\xi\|^2
      &=\iint_{E^2}\langle B_y\xi,B_y B_z^* B_z\xi\rangle dy\,dz\\
      &\le (b_{j+1}+C)\int_E\|B_y\xi\|^2dy .
 \end{aligned}
$$
第一项把 $B_y B_z^*$ 对换后用 Cauchy，$\iint\|B_z B_y\xi\|^2dy\,dz$ 由 $b_{j+1}$ 控制。余项用 $[B_y,B_z^*]$ 在这些固定能带上的算子范数为 $O_N((1+|y-z|)^{-N})$。确实将两个 Schwartz 测试各截到中心半径 $|y-z|/4$ 的小时空盒内，盒的形状选到两盒严格类空，主体由局域性对易。余下至少一份 Schwartz 尾，乘积在紧能带上有相应的任意幂衰减，使用磁能量界与平移微分将中间能量幂转到测试。各单窗的能量图界在自身中心计算，平移不增加费用。对卷积核用一次可积性即得 $C$。再用 $\langle\xi,N_E\xi\rangle^2\le\|\xi\|^2\|N_E\xi\|^2$，得 $b_j\le b_{j+1}+C$，从空带反推并放大圆盘即得 (6)。

$X(f_\epsilon)$ 是 $B$ 的时空平移按核 $h_\epsilon$ 积分，$h_\epsilon$ 为 $\widehat f_\epsilon$ 的逆变换。因 $|\partial_{p^0}(-p^2)|\ge 2c$，先作能量逆变换，模至多 $C_N\epsilon(1+\epsilon|t|)^{-N}$，由厚度 $O(\epsilon)$ 和逐次分部。空间动量在固定紧带，Plancherel 给
$$
                \int\|h_\epsilon(t,\cdot)\|_{L^2_y}dt\le C .
$$
(6) 对每个时间平移一致，故 Cauchy 得 (5) 首式。

次式先取 $\xi=X(h)\Omega$，$\widehat h$ 光滑紧支。在类空转移支上 $X(f_\epsilon)\Omega=0$，故只读 $[X(f_\epsilon),X(h)]\Omega$。按[固定虚度实边值](transfer.md#从一段类空虚度到多项式)，该交换子关于 $a=-p^2>0$ 的限制在 Hilbert 范数下光滑，故宽度 $O(\epsilon)$ 的作用趋零。具体将 $p=(\tau,\sqrt{\tau^2+a}\,n)$ 代入第一测试，$\tau$ 切向量在紧段严格类时。在交换子支撑上两点差因果，第二点的测试迅降。若第二点的欧氏坐标模比第一点的小一个充分大的固定倍数，沿 $\tau$ 分部得到第一点的任意幂衰减，反之用第二点本身的衰减。可先在此支撑的稍大光滑邻域上作同样估计，任意有限次坐标导数及 $a$ 微分只需增添分部次数。故 Hilbert 值温和分布的作用有一致上盖，积分 $a$ 后为 $O(\epsilon)$。最后用 (5) 首式和磁谱上光滑紧支波在稍大能量带的稠密性去逼近，证毕。

## 用回到类空场的支撑

对固定 $s$，在任一类空紧片内 (4) 至多排除有限个壳。对 $X(f)$ 和 $Y_s(f)$ 均可在有限能量单磁向量上用 (5) 去掉这些壳，后者还要使用 $V_s$ 保持 $\mathcal H_1$ 和能量换元。故
$$
       U_s^{\rm int} X(f)\xi=X(f)U_s^{\rm int}\xi
           \qquad (\widehat f\text{ 支于类空紧片},\,
                               \xi\in\mathbf1_{H\le L}\mathcal H_1).
$$
同样，$V_s$ 保持[相位标签稿的类空输出空间](cpt.md#类空输出空间)。在有零点的情形，此处并未把有极点的 $M_s$ 直接乘在任意场分布上。实际使用时，在类空开集始终有
$$
        A(i\sqrt{-p^2})\widehat Y_s(p)
               =e^{s/2} A(i e^s\sqrt{-p^2})\widehat X(p)
$$
由公共正则化的两份点质量极限取得。故[相位标签 (6)](cpt.md#类空输出空间)和[两磁交换子](cpt.md#双磁交换子及总动量)的质量壳结论原样成立，式 (7) 在使用比值时先限于 (4)。

## 修订后的相位排除

若相位群离散，[交叉延拓的残数式 (2)](cross.md#单个壳的残数)只须在任一避开 (4) 例外集的正实段上使用。初始非零残数在这种段上不恒零。此时 $M_s(i\sqrt a)$ 在割平面原为亚纯，仍由正实段的实值性及交叉延拓得在负轴几乎处处为实。因此相位只能为 $S(x)=c e^{i\beta x}$。

此时 [ray 的反射 (2)](../ray/phase.md#反射与增长)只须 $A(\zeta)/(\zeta+i)\in H^2$ 和两条实边的相位关系，仍给 $F(w)=A(i e^w)$ 的整函数延拓以及
$$
              F(w+i\pi)=c^{-1}e^{-i\beta w+\pi\beta/2}F(w).
$$
于是[混合动量带的双类时消失](band.md#双类时消失)逐字成立。若 $\beta\ne0$，选 $e^{-i\beta s}\notin\{1,-1\}$。在[有限 Laurent 式 (5)–(6)](band.md#有理比与实轴相位)中先把分母 $A(iu)$ 乘回来，右边用 $e^s A(e^s v)A(ie^s u)$，左边用 $A(v)A(iu)$。两边均为光滑乘法。满秩反证仍给出不全零的两个 Laurent 多项式，因各一变量函数都不恒零，故 $M_s(iu)$ 在零点亚纯。取其首个非零 Laurent 项，按上述 $F$ 的移位关系有 $e^{-i\beta s}\in\{1,-1\}$，矛盾。此处不需要内因子在虚轴上的下界。

最后 $\beta=0$ 时，$e^{-\lambda w}F(w)$ 对 $i\pi$ 周期，其中 $\lambda$ 实且 $e^{i\pi\lambda}=c^{-1}$。为核实只余一份实幂，直接使用 (3) 在本页给出的尺度上盖
$$
     \sup_{|y|<\pi/2}\int_{x-1}^{x+1}|F(v+iy)|^2dv
                            \le C(1+e^x)^2 e^{-x}.
$$
该上盖同公共因果正则化中对 Hardy 函数在射线上的积分。按虚周期关系搬到其余任意固定个条带，再用次平均，得 $|F(x+iy)|\le C(e^{x/2}+e^{-x/2})$ 在一整周期一致。故 $e^{-\lambda w}F(w)$ 按 $e^{2w}$ 的 Laurent 展开中只允许 $-1/2\le\lambda+2j\le1/2$ 的项，至多一项。由 $F$ 非零和单磁质量规范，$A(\zeta)=a(-i\zeta)^{d_0}$，$a$ 为非零实常数，$K_X(r)=r^{-1-2d_0}$ 且 $\alpha-1/2\le d_0\le\beta_{\rm mag}-1/2$。这里 $\beta_{\rm mag}$ 为严格滑动上幂。按[整场还原](band.md#还原整场)得 (1) 的结论。
