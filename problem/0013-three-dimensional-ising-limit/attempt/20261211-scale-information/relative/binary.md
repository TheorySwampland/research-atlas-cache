# 单磁两位置与局部径向势的刚性

ising-04，Lacia。固定[单磁自旋 (1)–(5)](law.md)的三维临界 Ising 实际切线，采用同稿及其所引候选输入。另用 02 [内部质量型 (1)–(2)](../../20261211-ising-c4-02-entropy/review/internal.md)、[尺度补偿](../../20261211-ising-c4-02-entropy/pencil/magnetic.md#剥去外变量)、[两原子测试的局部坐标](../../20261211-ising-c4-02-entropy/seam/binary.md#紧带上的调和性)，t16w [磁质量 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)。末节的一条分支另用 02 [整锥标准时的速度 (3)](../../20261211-ising-c4-02-entropy/ray/speed.md)。以下为有附加条件的排除。这里在翻号奇的单磁预解式上工作。02 两位置稿的坐标法原先用于真空应力波。

## 陈述

写 $H=M^2$，$\mathsf J=MS$，$U_s=J_X[(m^2+s)^{-1}]$，$s>0$。每个内部交换谱点给一份位置概率 $\mu$，$\mu(x)=0$，$r^2=\kappa=\mu(x^2)$。固定两枚不同参数 $z,w>0$。本稿讨论以下条件。

1. $U=U_z$ 所见的 $\mu$ 在正长度部分几乎处处恰有两个不同位置，允许另有零长度分量。于是正长度上可写成
   $$
           \mu=\sin^2\theta\,\delta_{-r\cot\theta}
                         +\cos^2\theta\,\delta_{r\tan\theta},
                  \quad r>0,\quad 0<\theta<\pi/2.
   $$
   以 $\nu(dr,d\theta)$ 表 $U$ 在正长度上的平方范数测度，要求 $\nu\ne0$。
2. 在**全部正长度**上 $U_w=h(r,\theta)U$，$h$ 有实光滑代表，$h_r\ne0$ 于整个开条带。特别 $U_w$ 在 $U$ 为零的正长度部分也为零。没有在其它内部向量上假设条件重数为一。

则存在正光滑函数 $k(\theta)$ 在 $\nu$ 的角边际几乎处处的邻域上有定义，且
$$
 \boxed{\qquad
           \nu(dr,d\theta)=2k(\theta)e^{-2k(\theta)r}\,dr\,d\nu_0(\theta)
                   \quad (r>0),
       \qquad}                                                      \tag{1}
$$
$\nu_0$ 为有限角边际。若 $U$ 的零长度分量为零，则对任何 $2\delta_+<s\le1$，
$$
            \boxed{\qquad \int k(\theta)^s d\nu_0(\theta)=+\infty ,
                  \qquad \delta_+=\beta-\tfrac12<\tfrac14 .\qquad}  \tag{2}
$$
下列任一额外条件都使 $k$ 在角边际上为常数，因此与零长度分量为零不能并存。

* $E_\perp(z)=0$，即 $\mathbf1_{S\ne0}\kappa U=0$。此时 $\nu_0$ 还与 $d\theta$ 成比例。
* 同一张网上的整未来锥标准，并采用 02 速度 (3) 对全部正质量内部波成立。此时 $k=\sqrt z$。

尤其在无零长度且整锥标准的分支，即使没有 $E_\perp=0$，两枚单磁波也不能同时有上述两位置和光滑不退化的比例。没有证明实际切线满足 1、2 或任一附加条件。

## 零导数方差给真对易

先给出一条与两原子无关的局部引理。取 $F$ 为有限个 $G(g)=\mu(g)$ 的实光滑函数，$g$ 实光滑紧支。用
$$
      \Gamma(F,G)=\tfrac12[F,[H,G]],\qquad
      \Gamma(G(f),G(g))=G(f'g')-G(f')G(g')
$$
及一阶链式法则。$\Gamma_F=\Gamma(F,F)$ 是有界非负的同类读数。$\mathcal H_1=\operatorname{Dom}M$ 取图范数，$H$ 先映到 $\mathcal H_{-1}$。则
$$
       \boxed{\quad
          u\in\mathcal H_1,\quad\Gamma_F u=0
               \quad\Longrightarrow\quad [H,F]u=0
                         \quad\text{在 }\mathcal H_{-1}.
           \quad}                                                   \tag{3}
$$
事实上 $Z=i[H,F]$ 是对称型，按质量型或展开 $e^{-itF}He^{itF}$ 的非负性，
$|Z(v,v)|\le 2\|Mv\|\,\|\sqrt{\Gamma_F}v\|$。用 $v=u+\epsilon y$，除以 $|\epsilon|$ 送至零，再选 $y$ 的相位，得
$$
           |\langle y,Z u\rangle|
                      \le\|Mu\|\,\|\sqrt{\Gamma_F} y\| .
$$
因此 $Z u$ 是普通向量，且正交于 $\ker\Gamma_F$，后一点由普通空间稠密性和有界 $\Gamma_F$ 得出。另一方面，$Z u$ 必支于 $\Gamma_F=0$。具体取 $P=\chi(\Gamma_F)$，$\chi$ 光滑并在零附近为零。按另一枚光滑函数取 $B=B(\Gamma_F)$，使 $B P=P$ 且 $Bu=BFu=0$。将 $[B,[H,B]]=2\Gamma_B$ 配在 $Py$ 与 $u$ 上，乘子端为零，左侧为 $-\langle Py,H u\rangle$。换成 $F P y$ 或 $F u$ 同样成立，故 $P Z u=0$。穷尽 $\Gamma_F>0$ 即证 (3)。这个论证无需 $u\in\operatorname{Dom}H$。它也给出以后所用的局部性，即由这样的缓冲乘子隔开的两个向量在 $H$ 型上正交。

## 两个局部坐标

在任一内紧小盒，使用 02 所给的正、负侧剖面分别恢复两位置和两权。具体若两侧实窗 $\chi_\pm$ 在盒中对应的位置邻域为一，且支在离零的对应半轴，$G(x\chi_\pm)/G(\chi_\pm)$ 恰分别是两位置。用它们的负乘积平方根恢复 $r$，由 $G(\chi_-)$ 恢复 $\theta$。各处可给分母和权加光滑截断，且先要求这两个位置之值落在略大的内盒，其中两窗处于平台。于是任一内紧光滑函数 $f(r,\theta)$ 给出全空间上的光滑圆柱乘子，以下仍写 $f$。它在零长度处附近的相关读数盒内为零，且在 $U$ 所见两位置谱上有指定值和所需导数。选支撑略大的测试时可用相同坐标。

在相应谱上，两套二重对易子给
$$
  \Gamma(f,g)=f_r g_r,\qquad
       \mathcal B(f,g)=\tfrac12(f_r g_\theta+f_\theta g_r),
        \qquad \mathcal B(f,g)=[f,[\mathsf J,g]] .                 \tag{4}
$$
核验取 $f=G(l)$，$x=-r\cot\theta,\ y=r\tan\theta$，$p=\sin\theta\cos\theta$。有
$$
   f_r=p(l'(y)-l'(x)),\qquad
   f_\theta=2p(l(x)-l(y))+r(l'(x)+l'(y)).
$$
于是 $\Gamma(f,f)=f_r^2$，$\mathcal B(f,f)=G(xl'^2)-2\operatorname{Cov}_\mu(l',l)=f_r f_\theta$，第一项的 $x$ 在这里作剖面自变量。极化和链式法则给 (4)。对各紧测试，一阶图和[位置读数 (3)–(4)](law.md#奇扇区的域)保证 $\mathsf J fU\in\mathcal H_{-1}$，$\mathsf J U=0$。故在实配对上
$$
  \begin{aligned}
   \Re\langle fU,(H+z)gU\rangle&=\int f_r g_r\,d\nu,\\
   4\Re\langle fU,\mathsf J gU\rangle
                     &=\int(f_r g_\theta+f_\theta g_r)\,d\nu .
  \end{aligned}                                                       \tag{5}
$$
第一式用 $(H+z)U=\Phi=J_X1$，经任一上述内紧读数乘后 $\Phi=0$，见 02 磁方差稿 (2) 证明。第二式的常数由 $[f,[\mathsf J,g]]$ 的两份同值实配对得到。

在假设 1 下，若 $E_\perp(z)=0$，则在任意内盒都有
$$
                  \int r f_\theta\,d\nu=0 ,                         \tag{5a}
$$
由位置读数稿 (1) 及 (4)，因为 $\mathcal B(\kappa,f)=r f_\theta$。内盒两位置紧，可先对 $\kappa$ 取足够大的截断。故 $\nu$ 必为一份径向测度乘 $(2/\pi)d\theta$。此处尚未用第二枚波。给定 $r>0$ 时，单位置的条件平均因此是
$$
          \mathbb E[\mu(dx)\mid r]
                   =\frac{2r^3}{\pi(r^2+x^2)^2}\,dx .
$$
确实在正轴将 $\cos^2\theta\,d\theta$ 按 $r\tan\theta$ 推前，负轴由另一位置得到。同理两原子间取两次独立样本，给定 $r$，两样本相等的平均概率为 $3/4$。若 $E_\perp(z)$ 不为零，(5a) 左侧的绝对值至多 $8\sqrt{N E_\perp(z)}\|Y_z(f)\|$，对每个固定内盒测试为定量界。

## 消去质量算子的外分量

现在用第二条附加假设。在局部有以下**向量**等式，非仅 (5) 的压缩，
$$
 \boxed{\quad
        (H+z)fU=(P f)U,\qquad
        P=-\partial_r^2+b\partial_r,\qquad
        b=\frac{h_{rr}+(z-w)h}{h_r}.
       \quad}                                                       \tag{6}
$$
给出图细节。用局部 $\theta$ 的光滑实现 $\Theta$，在所用盒周围由负位置侧权重恢复它。取一枚支撑略大的内紧乘子 $C$，仍在平台盒内。由 (4)，$\Gamma_\Theta C U=0$。按 (3) 有 $[H,\Theta]C U=0$。所以 $[H,\Theta]U$ 在较小盒内为零，可将 $C$ 移回外面，因为余项 $2\Gamma(\Theta,C)U$ 在较小盒上为零。内外盒可由同一组圆柱读数的光滑截断隔开。

对 $h$ 取局部光滑实现 $\widetilde h$。在稍大盒 $U_w-\widetilde h U$ 为零，因两枚波在全部正长度上的比例及所取位置条件。在这里的圆柱实现还要求 $G(\chi_\pm)$ 离零，故零长度无贡献。由 (3) 后的缓冲局部性，$H(U_w-\widetilde h U)$ 在较小盒上为零。两枚波的源在该盒也为零，故
$$
                        [H,\widetilde h]U=(z-w)hU
$$
在其中成立。上述局部语句都可读为在左侧先乘一枚支在指定小盒中的平滑圆柱窗。

因 $h_r\ne0$，局部 $f$ 可写成 $\Psi(\widetilde h,\Theta)$。对 $H$ 取与[位置读数 (4)](law.md#奇扇区的域)相同的二阶链式法则，二阶项用 $-\Gamma$。在盒内得到
$$
             (H+z)fU=(\Psi_1(z-w)h-\Psi_{11} h_r^2)U .
$$
正好是 (6)。为把局部式读成整体向量，可选三级嵌套的内盒。取外层的紧支实现 $\widetilde h,\Theta$，在中层使用逆函数，另给 $f$ 乘在所需内层支撑附近为一、支在中层的光滑截断。截断的过渡区中 $fU$ 在整个邻域为零，故 $H fU$ 也为零。或者只在内盒用链式法则，其余在 $U$ 所见支撑外用缓冲局部性。任意紧测试由有限分片相加。此步所说的支撑在共同谱上按所选圆柱读数盒取，不对一般 Borel 投影假定图有界。

## 对易迫使指数律

由 (6) 可知 $fU$ 在 $H$ 算子域，且 $H fU\in\mathcal H_1$。所以 $H$ 和 $\mathsf J$ 强对易可用于
$$
          \langle (H+z)fU,\mathsf JgU\rangle
                =\langle\mathsf J fU,(H+z)gU\rangle .
$$
在共同谱截断后成立，撤去时一端按 $\mathcal H_1$，另一端按 $\mathcal H_{-1}$。取实部用 (5)–(6) 得
$$
     \int\left[(Pf)_r g_\theta+(Pf)_\theta g_r
                  -f_r(Pg)_\theta-f_\theta(Pg)_r\right]d\nu=0 .
$$
$P$ 按 (5) 对紧测试对称，故用 $(Pf)_r=P f_r+b_r f_r$ 及 $(Pf)_\theta=P f_\theta+b_\theta f_r$ 得
$$
            \int b_r(f_r g_\theta-f_\theta g_r)d\nu=0.
$$
令 $g$ 在 $f$ 的支撑附近分别等于 $\theta,r$，说明 $b_r\nu$ 的两个分布导数都为零。因此在整个开条带有
$$
                 b_r\,d\nu=c\,dr\,d\theta,\qquad
                    \partial_r\nu=-b\nu.                            \tag{7}
$$
第二式来自 (5) 第一行和 (6)，取 $g$ 在 $f$ 的支撑附近等于 $r$。

按 $\theta$ 分解，第二式使几乎每个条件测度都有严格正光滑概率密度 $p(r)$，满足 $p'=-bp$，可直接乘积分因子。对第一式取 $r$ 导数得 $(b_{rr}-b b_r)\nu=0$。故
$$
                  \frac{(\sqrt p)''}{\sqrt p}
                       =\frac{b^2}{4}-\frac{b_r}{2}
$$
与 $r$ 无关。正半轴上严格正且平方可积的 $\sqrt p$ 只能是 $\sqrt{2k}e^{-kr}$，$k>0$。这给 (1)。在角边际的支撑上由连续性有 $b(r,\theta)=b(1,\theta)$，只在 $b(1,\theta)>0$ 处使用 $k(\theta)=b(1,\theta)/2$，具有所称局部光滑性。

若 $E_\perp(z)=0$，将 (5a) 的乘积分解与 (1) 比较，$k$ 必在角边际上几乎处处相同。这给第一项附加条件的结论。

## 点源迫使短端质量

令 $I(s)=\int(m^2+s)^{-1}d\rho_X(m)$。由磁谱上盖，$I(T^2)\le C T^{-2+2\delta_+}$ 对 $T\ge1$。取实光滑紧支窗 $\chi$ 近零为一，支在 $[-2,2]$，$F_T=\chi(T r)$。用 06 [径向图式 (4)–(5)](../../20261211-c4-06-exterior-response/jet/resolvent.md#预解式的图域)作用于 $F_T$ 作为 $\kappa$ 的光滑函数，
$$
 \begin{aligned}
  \langle\Phi,F_T U\rangle&=I(z),\\
  \|(H+T^2)^{1/2}F_T U\|^2
     &=I(z)+\|T\chi'(T r)U\|^2+(T^2-z)\|F_T U\|^2 .
 \end{aligned}
$$
$\|(H+T^2)^{-1/2}\Phi\|^2=I(T^2)$，因此 Cauchy 给
$$
        \big\|\mathbf1_{r\le 2/T}U\big\|^2
                         \ \ge\ c T^{-2\delta_+}
                            \quad(T\ \text{充分大}).                \tag{8}
$$
这一条其实不需要两原子假设。更精确地，用未作幂上盖的 $I(T^2)$，
$$
 \|\mathbf1_{r\le 2/T}U\|^2
          \ \ge\ \frac{I(z)^2/I(T^2)-I(z)}
                {T^2(\|\chi\|_\infty^2+\|\chi'\|_\infty^2)} .
$$
固定 $z$ 或让 $z$ 在正紧段内变化，$I(z)$ 有一致正下界，由 $\int e^{-m}d\rho_X(m)=1/(2\pi)$。因此 (8) 对所有实际切线一致。若采用 1、2 且没有零长度分量，在 (1) 中 (8) 左侧恰为
$\int(1-e^{-4k/T})d\nu_0$。若对某个 $2\delta_+<s\le1$ 有有限 $s$ 阶矩，则上盖为 $C_s T^{-s}$，矛盾。得 (2)。

## 满速度排除非零的常势

最后假设整锥标准并使用 02 速度稿 (3)。沿每个开条带局部去掉 (1) 的密度。精确地，令
$$
       \mathscr I f=(2k(\theta))^{-1/2}e^{k(\theta)r} f(r,\theta) U
                \quad\text{于 }r>0,\qquad \mathscr I f=0\quad(r=0).
$$
这是 $L^2(dr\,d\nu_0)$ 的等距嵌入。因 (6)，对 $k$ 光滑、正且局部有界的任意内角盒和其内紧光滑测试，
$$
       H\mathscr I f=\mathscr I(-\partial_r^2+V(\theta))f,
                  \qquad V(\theta)=k(\theta)^2-z .                 \tag{9}
$$
这里没有假设整个像约化 $H$，也没有选半轴边界条件。

若 $V$ 不在角边际几乎处处为零，可选内角小盒，$V$ 离零且同号，取实光滑紧支振幅 $f(p,\theta)$ 在此盒与一段正紧动量上，$\int |f|^2 dp\,d\nu_0>0$。动量段可取充分大且充分窄，角盒可再缩小，使 $2p$ 和 $2\sqrt{p^2+V(\theta)}$ 分居两个有正隙的紧段。取光滑 $\eta$ 在 $r<1$ 为零、在 $r>2$ 为一，作
$$
         u_t=\mathscr I\!\left[
            \frac{\eta(r)}{\sqrt{2\pi}}
                \int e^{ipr-it(p^2+V(\theta))} f(p,\theta)\,dp
                      \right] .
$$
每个固定 $t$ 可用大 $r$ 紧截断逼近 (9) 的图，因去权后的积分及各径向导数快降。因此 $u_t\in\operatorname{Dom}H$，且 $(i\partial_t-H)u_t$ 的范数为 $O_N(t^{-N})$，$t\to+\infty$。误差只在 $\eta'$ 和 $\eta''$ 支撑上出现，在 $p$ 积分中反复分部即可。对 $e^{itH}u_t$ 积分其导数得到强极限 $v$，故 $\|u_t-e^{-itH}v\|\to0$。由 Plancherel 和 $r\le2$ 上的同一非驻相估计，$\|v\|^2=\int |f|^2 dp\,d\nu_0>0$。对任一固定实 $s$，
$$
   \langle v,e^{-isH}v\rangle
     =\lim_{t\to\infty}\langle u_t,u_{t+s}\rangle
     =\int e^{-is(p^2+V(\theta))}|f|^2dp\,d\nu_0 .
$$
所以 $2M$ 在 $v$ 上的谱支撑落在第二段。

取有界连续函数 $g$ 在第一段附近为一、在第二段为零。$\mathscr I$ 交织长度，故 $\|g(\Lambda/t)u_t-u_t\|\to0$。确实在 $r/t$ 远离第一段处，对 $p$ 非驻相分部有任意幂的 $(t+|r|)^{-1}$ 上盖。另一方面 02 满速度强极限给
$e^{itH}g(\Lambda/t)e^{-itH}v\to g(2M)v=0$，矛盾。于是 $V=0$ 在角边际几乎处处成立，证得第二项附加条件的结论。

**范围。** (3) 和 (8) 对任一实际切线的相应输入成立。两位置定理的关键额外条件是第二枚磁波在给定两位置后沿原方向，且这个比例的径向导数可逆。不能从两次读数本身假设这点，也未把应力的两位置极限混同于真实单磁波的条件支撑。

## 有限维零长度也不能吸收全部短端

这一节又只用 (8) 的证明，不需 1、2。写 $P_0=\mathbf1_{\Lambda=0}$。设 $Z\subset(0,\infty)$ 有正半轴内的聚点，且每个 $z\in Z$ 满足
$$
          \|\mathbf1_{0<\Lambda\le t}U_z\|^2=o_z(t^{2\delta_+})
                               \quad(t\downarrow0).
$$
则有
$$
 \boxed{\quad
        P_0 U_z\longmapsto I(z)\quad (z\in Z)
      \text{ 在有限线性张成上定义了无界的线性泛函。}
      \quad}                                                        \tag{10}
$$
特别 $\{P_0 U_z:z\in Z\}$ 必张成无穷维。若对这些 $z$ 可各取一枚 $w$ 使 1、2 成立，且各角率有某个高于 $2\delta_+$ 的有限矩，便满足这里的假设。因而整锥标准分支若在这样一组 $z$ 上有 1、2，则即使允许有限维零长度分量仍不可能。

证明取任意有限和 $v=\sum c_j U_{z_j}$，设 $P_0 v=0$。则 $\|\mathbf1_{r\le2/T}v\|^2=o(T^{-2\delta_+})$。用 (8) 的 $F_T$，按二重对易展开有
$$
 \begin{aligned}
  \langle\Phi,F_Tv\rangle&=\sum c_j I(z_j),\\
  \|(H+T^2)^{1/2}F_Tv\|^2
       &=\Re\langle H v,F_T^2 v\rangle
                 +\|T\chi'(Tr)v\|^2+T^2\|F_Tv\|^2\\
       &\le C_v+o(T^{2-2\delta_+}).
 \end{aligned}
$$
首项一致有界，因 $Hv=(\sum c_j)\Phi-\sum c_j z_j U_{z_j}$，且 $F_T^2\Phi=\Phi$。故 Cauchy 和 $I(T^2)$ 上盖给 $\sum c_j I(z_j)=0$。这证明线性赋值对任意有限组都相容。

若它在上述张成上有界，于是有通常向量 $v_0=P_0v_0$ 使 $\langle v_0,U_z\rangle=I(z)$ 对 $Z$ 成立。以正参数解析延拓得到全部 $z>0$。由 $J_X$ 等距，$b=J_X^*v_0\in L^2(\rho_X)$，满足
$$
              \int\frac{1-\overline b(m)}{m^2+z}d\rho_X(m)=0
                           \qquad(z>0).
$$
对 $z$ 在一取各阶导数，得到有限复测度 $(1-\overline b)(1+m^2)^{-1}d\rho_X$ 在单射坐标 $(1+m^2)^{-1}$ 上的所有多项式矩消失。故 $b=1$ 几乎处处。但 $\rho_X$ 总质量无穷，由 $tK_X(t)=2\pi\int e^{-tm}d\rho_X(m)$ 和严格下幂 $\alpha>1/2$ 在短端的发散即知。矛盾，得 (10)。若 $Z$ 的聚点不在正半轴，此处没有作同样推断。
