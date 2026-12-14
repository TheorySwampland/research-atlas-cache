# 一条零射线在有限模参数带已经留下严格信号

本篇只用实际切线本身。采用 06 [条带与 Tomita 图 (1)–(2)][hardy]、12 [嵌套条带 (1)、(4)][strip]、02 [固定盘外射线 (2)–(3) 及每段取等][old]及所引候选前提。与 02 的差别在于只要对射线测一份**弱配对**，测试有高物理能量正则性，且正参数只取一个有限紧段。这样才能和[磁薄窗 (2)](packet.md)的条件互信息上界合用。没有把一份平方范数下界直接当成固定测试不消失。

## 1　要恢复什么

用[磁薄窗第 4 节](packet.md)的 $u_0,v_0,y$，即盘左端在零。$I=[r_0,r_1]\Subset(0,\infty)$ 是任意非退化闭段。$W=\{u_0<0<v_0\}$，$D_r$ 在此标架的下顶、上顶为 $(-2r,0,0),(0,2r,0)$。令 $C_r$ 为[削角稿](notch.md)的完整未来截锥，$\widetilde C_r$ 为相切的反向截锥，均已平移。记
$$
     k_r=1/(2r),\qquad
     A=b(Y^2+\Lambda^2)/\sqrt2,\qquad
     B=a(Y_-^2+\Lambda_-^2)/\sqrt2 .
$$
这是 02 [射线稿][old]的两枚荷。$b$ 与 $A$ 强对易。$D_r\subset C_r,\widetilde C_r\subset W$，两份主要条带像去掉右端常酉后分别为 $e^{-k_r z A}\mathscr H$ 和 $e^{-k_r B/z}\mathscr H$，$z$ 为右半平面变量。仍记 $R_O(p)=(1+p\Delta_O)^{-1}$，$H$ 为物理时间能量，内积右线性。

**结论。** 若 $X$ 非固定，则存在实 $\psi\in C_c^\infty(0,1/4)$、有限 $V>0$、两份 $\nu\in[-V,V]$ 上的连续向量 $Z_1,Z_2$，在 $1+H$ 图上有共同上盖，满足以下两项。对 $p=e^{2\pi\nu}$ 置
$$
     \mathcal T_O(\nu;\xi)=
        \langle Z_1(\nu),R_O(p)\xi\rangle
                 +p^{-1/2}\langle R_O(1/p)\xi,Z_2(\nu)\rangle .
$$
第二项的槽位有意相反。

1. 对每个 $r\in I$、所有 $\xi$ 属于 $D_r$ 交换子代数的 Tomita 实空间，
$$
                     \mathcal T_{D_r}(\nu;\xi)=0.                   \tag{1}
$$
2. 对[磁薄窗 (4)](packet.md)的 $\xi_0(r)$，有某个非退化子段 $I'\subset I$ 和 $c>0$，使
$$
 \boxed{\qquad
       \int_{-V}^V|\mathcal T_{C_r}(\nu;\xi_0(r))|\,d\nu\ge c
                         \qquad (r\in I').
       \qquad}                                                       \tag{2}
$$
在 (2) 左边用 $\xi_{\lambda,\epsilon}(r)$ 替换 $\xi_0(r)$，当 $\lambda,\epsilon\downarrow0$ 时收敛，亦在 $L^1(I')$ 收敛。(1) 适用于这些有厚度的波，即使波不在 $W$ 的交换子实空间内。坐标移回居中盘后，测试向量只是随 $r$ 作平移，故其一阶 $r$ 导数也有共同上盖。

## 2　正预解与图配对

取 $-\pi<\Im\zeta<0$，$z=-i e^{-\zeta}$。右半平面采用 02 的 Hardy 范数，评价向量 $k_1(z)=\sqrt2/(1+z)$。转成条带用因子 $e^{-i\pi/4}e^{-\zeta/2}/\sqrt{2\pi}$，使两条边用 $ds$，中心的因子实正。以 $K_W=-(2\pi)^{-1}\log\Delta_W$，$V_W(s)=e^{isK_W}$，对条带测试 $F$ 记
$$
 Z_1(\nu)=\mathcal F_s\{V_W(s)F(s)\}(\nu),\qquad
 Z_2(\nu)=J_W\mathcal F_s\{V_W(s)F(s-i\pi)\}(\nu)
                    =e^{\pi\nu}S_W Z_1(\nu).
$$
这里 $S_W=J_W\Delta_W^{1/2}$，Fourier 为酉规范、负相位。末式按[图酉 (1)][hardy]先对几乎处处成立。两条带向量的内积以首槽的普通傅里叶内积加上第二槽的**反序**内积积分表示，因 $J_W$ 反酉。

令 $P_O$ 为 $O\subset W$ 对应的条带像投影。若 $F\perp P_O\mathscr H$，则 $Z_1,Z_2$ 在几乎每个 $\nu$ 上与 $S_O$ 的加权图正交，即
$$
         \langle Z_1,u\rangle+
                   \langle \sqrt p S_O u,Z_2\rangle=0
                         \qquad(u\in\operatorname{Dom} S_O).       \tag{3}
$$
这是 06 图酉的直积分，亦可对图稠密的可数测试乘任意有界频段指示取到。若 $\xi$ 在交换子实空间，$J_O\xi=\Delta_O^{-1/2}\xi$，代入
$$
               S_O R_O(p)\xi=p^{-1}R_O(1/p)\xi .
$$
故 (3) 取 $u=R_O(p)\xi$ 就是 (1)。下文测试的两份 $Z_j$ 连续，固定 $\xi$ 后可从几乎处处提升到每一 $\nu$。

另一方面设 $\xi$ 在 $W$ 的交换子实空间，$\eta=\Delta_W^{-1/4}\xi$。$P_O k_1\eta$ 在上述图中的首槽恰为
$$
                         \sqrt2\,p^{1/4}R_O(p)\xi .                 \tag{4}
$$
确实，$k_1$ 转成条带后上边 Fourier 变换是 $\sqrt2 e^{\pi\nu/2}/(1+e^{2\pi\nu})$，可由中心评价及范数一直接得出。乘 $V_W$ 后按 $K_W$ 的谱变量平移，故首槽为 $\sqrt2\,p^{1/4} R_W(p)\Delta_W^{1/4}\eta$。$\Delta_W^{1/4}\eta=\xi$。从 $W$ 图向 $O$ 图投影正是把第一槽的 $R_W(p)$ 换成 $R_O(p)$，因 $S_O\subset S_W$，图内积对每个 $O$ 图测试的值不变。于是
$$
       \langle F,P_O k_1\eta\rangle
           =\sqrt2\int_{\mathbb R}p^{1/4}
                          \mathcal T_O(\nu;\xi)\,d\nu .              \tag{5}
$$
下面只对 $O=C_r$ 把 (5) 送到奇异的射线，不对 $D_r$ 这样做。

## 3　测试选在另一个像的正交补

在反向标架中取单磁测试 $v$，在 02 的 $(a,n,m)$ 表示光滑紧支于 $a,m>0$ 和 $n\ne0$，其中 $n$ 为 $k/a$ 的 Fourier 变量。$B\ge n^2/(\sqrt2 a)$ 且保留 $a,n$。故可选 $d_0>0$ 使
$$
                         \mathbf1_{k_r B<d_0}v=0
                                             \qquad(r\in I).
$$
$v$ 在 $b$ 的大端任意幂快降，且在任意固定次推进导数后仍然如此。因为回到 $k$ 时为 Schwartz 尾，$a,m$ 在正紧带，$2ab=m^2+k^2$。给 $\varphi\in C_c^\infty(0,d_0)$，以
$$
           F(z)=z^{-1}\!\int_0^{d_0}e^{-x/z}\varphi(x)\,dx\, v       \tag{6}
$$
定义右半平面测试。倒数换元和 Laplace 等距使 $F$ 正交于 $P_{\widetilde C_r}$ 的像，因后者支在 $x\ge k_r B$。于是也正交于 $P_{D_r}$ 的像，(1) 已证。

说明 $Z_j$ 的正则性。转入条带后两边的标量因子均为常数乘 $e^{s/2}\widehat\varphi(\pm e^s)$。连同任意阶 $s$ 导数，在 $s\to+\infty$ 任意指数下降，在 $s\to-\infty$ 可先只有 $O(e^{s/2})$。可令
$$
                        \int x^j\varphi(x)dx=0,\qquad j=0,1,2 ,
                                                                    \tag{7}
$$
把后一端也提升到 $O(e^{7s/2})$。因此两边乘上推进后在 $1+H$ 图内仍是 Schwartz 函数，$J_W$ 保持该图。事实上推进使能量至多多出 $e^{|s|}$，所有固定次数的推进导数仍有 $v$ 的上述上盖。于是 $Z_j$ 在此图连续且快速降幂。第 5 节将验证加上 (7) 不丢掉检出能力。

## 4　只在完整截锥取射线极限

对 $\alpha$ 如[磁薄窗 (4)](packet.md)，$R_{C_r}(p)$ 在 $(1+b)^\alpha$ 图上有界，在 $p$ 的正紧段一致。事实上 $C_r$ 的模算子由 $\exp(i k_r A)$ 共轭楔模算子得到，前者与 $b$ 对易。对楔，$R_W(p)$ 是 $K_W$ 的函数 $(1+p e^{-2\pi k})^{-1}$。其 Fourier 核除原点的常数项外是常数乘模一相位和 $\operatorname{pv}(1/\sinh(s/2))$，可由 07 [预解核 (5)][fourier]换元。把 $b^\alpha$ 换过 $V_W(s)$ 只多 $e^{-\alpha s}$，故与原核的差绝对可积。先在 $b$ 的正紧带测试，再用闭性即可。以对偶给负阶图的结论。

因此 $\mathcal T_{C_r}(\nu;\xi_0(r))$ 在紧 $\nu$ 段定义良好，(1) 中的有厚度波换到 (2) 时的局部收敛由[磁薄窗 (4)](packet.md)给出。该配对还连续于 $r$，由 $b$ 纤维内连续及共同可积支配，配合 $\exp(i k_r A)$ 在此图内强连续。注意没有主张该预解保持全能量正阶图。

要证明某个有限 $\nu$ 段非零，需将 (5) 的积分线控制到两端。以在 $W$ 类空补内的实小窗逼近 (4) 的射线，先把 $v_0$ 向负侧移，横向及 $v_0$ 涂抹在趋零小邻域，保持 $u_0=2r\sigma$ 的测试。以下 $\sigma$ 只指射线纵坐标。对应的 $\xi$ 在 $(1+b)^{-\alpha}$ 范数趋于 $\xi_0$。楔上变换后的波 $\eta$ 在同一负阶范数中趋于
$$
            \eta_0(r)=\int\psi(\sigma)
                         e^{-\sqrt2 r\sigma a}\Phi_X\,d\sigma .      \tag{8}
$$
由楔推进的四分之一转动，外点给 $e^{-u_0 a/\sqrt2+v_0 b/\sqrt2-iky}\Phi_X$，也可由 02 [外点公式][old]平移横坐标取得。$\sigma$ 的支撑离零，$e^{-c a}\Phi_X$ 在 $b$ 固定时的普通平方范数至多 $C\sqrt b(b^{\delta_-}+b^{\delta_+})$，故有上述收敛。

由同一外点评价式，$P_{C_r} k_1\eta$ 在右半平面上就是
$$
                         k_1(z)e^{-k_r z A}e^{-k_r A}\eta .
$$
其条带两边的普通波乘 $V_W(s)$ 后，$(1+b)^{-\alpha}$ 范数一致至多
$$
                   C e^{-|s|/2}e^{\alpha |s|}
                           \|(1+b)^{-\alpha}\eta\|.
$$
这里实边上的额外酉及衰减因子与 $b$ 强对易。故图的首、次两份 Fourier 波在负阶范数内对全 $\nu$ 一致有界，$J_W$ 保持 $b$。和第 3 节的 $Z_j$ 配对后有可积的快降上盖。于是 (5) 可对这些实小窗送极限，右边为 (8) 对应的射线输入 $\xi_0(r)$ 的积分。左边可在倒数图中照常用 $v$ 测试。由 02 [Bessel 核 (3)][old]，
$$
 \sqrt2\int_{\mathbb R}p^{1/4}\mathcal T_{C_r}(\nu;\xi_0(r))\,d\nu
       =\int_0^{d_0}\overline{\varphi(x)}
                         \langle v,G_x(k_r A)\eta_0(r)\rangle dx ,
                                                                    \tag{9}
$$
其中
$$
 G_x(P)=\sqrt2 e^{-P}\left[J_0(2\sqrt{xP})-
                 \int_0^x e^{-(x-y)}J_0(2\sqrt{yP})dy\right].
$$
两份极限路径不同。用 $W$ 补侧小窗只为计算 (9)，而[磁薄窗 (1)](packet.md)的真窗口不需落在该楔的补侧。

## 5　非固定时不能所有测试都消失

固定 $I$ 内一点 $r_*$。假设 (9) 右侧对上述全部 $v,\psi,\varphi$ 都为零。即使加上 (7)，也使
$$
                     x\longmapsto\langle v,G_x(k_{r_*}A)
                                             \eta_0(r_*)\rangle
$$
在 $(0,d_0)$ 上为至多二次多项式。由指数余量及 $v$ 的快速下降，它是整函数，故全轴上是同一多项式。沿正轴，它有界且趋零。具体地，方括号对 $P\ge0$ 有界于二。$P>0$ 时由 $J_0$ 的实轴衰减及指数卷积有趋零，$P=0$ 时方括号恰为 $e^{-x}$。$A$ 保持 $b$，可在有限 $b$ 带上用谱定理，再以 $v$ 的快速尾去掉截断。因此多项式为零。

按[外射线稿第 3 节][old]，在 $x=0$ 展开，逐阶得到与 $A^j e^{-k_{r_*} A}\eta_0(r_*)$ 的配对为零。先对 $\psi$ 取近似单位，得 $e^{-l a}\Phi_X$ 的所有 $0<l<\sqrt2 r_*/4$，再用关于 $l$ 的右半平面全纯性取 $l=1$，因其在 $(1+b)^{-\alpha}$ 中局部一致。关于荷前参数的全纯性给
$$
                 \langle v,e^{-z A}e^{-a}\Phi_X\rangle=0
                                            \qquad(\Re z>0).
$$
由[零旋转估计 (3)][tilt]同样的 $b$ 分带在 $z=0$ 取右导数，得 $\langle v,A e^{-a}\Phi_X\rangle=0$。将 $v$ 再乘 $e^{-a}$（仍为所许测试），说明 02 [零旋转 (2)][tilt] 中 $F_X=\sqrt2 e^{-a}\Pi A e^{-a}\Phi_X$ 在 $n\ne0$ 的全部 Fourier 测试为零。由[谱式 (3)–(4)][shell]，$\|(U_1-1)F_X\|=0$，即[零旋转 (1)][tilt]的取等条件，排除非固定 $X$。此处无需从真子段解析延拓到全部非零频率。本步沿用了该判据的磁压缩与旋转等前提，未要求两轴荷对易。

故有一份测试使 (9) 非零。取足够大的有限 $V$ 保留非零，再用第 4 节的紧段连续性，把 (2) 传到 $r_*$ 附近的子段。所用 $Z_j$ 不依赖该子段内的 $r$。证毕。

[hardy]: ../../20261211-c4-06-exterior-response/disk/hardy.md
[strip]: ../../20261212-ising-12-scale-flow/strip.md
[old]: ../../20261211-ising-c4-02-entropy/vertex/ray.md
[tilt]: ../../20261211-ising-c4-02-entropy/vertex/tilt.md
[shell]: ../../20261211-ising-c4-02-entropy/vertex/shell.md
[fourier]: ../../20261211-ising-c4-07-radial-comparison/cone/modular.md
