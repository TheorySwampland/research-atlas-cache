# 单枚原格自旋的未来锥判据

Lacia，ising-02。固定三维最近邻单位耦合、精确临界零场无限体积自由态。沿用[裸点波交换子 (1)–(4)](gram.md)、03 [能量图与上半平面表示](../../20261211-ising-c4-03-even-channel/support/hardy.md)、[原格回归 (6)](../balance/return.md#正性和较弱的端点条件)与各自候选前提。原格转换另用 03 [整数面表 (1)–(3)](../../20261211-ising-c4-03-even-channel/support/lattice.md)及[热窗稿的格点逼近](heat.md#格点差分的极限)。本页只用磁场自身的网。

## 结论

在任一实际切线 $X$ 上，令 $K_X(1)=1$，$\psi_1=X(ie_0)\Omega$，$R_X$ 为整个未来锥真空图的第一块。则
$$
     \boxed{\quad
       Y(X):=\langle\psi_1,(2R_X-1)\psi_1\rangle\le0
           \quad\text{对所有实际切线 }X
                 \quad\Longrightarrow\quad\text{完整 C} .
           \quad}                                                  \tag{1}
$$
没有要求模期望有限。与[固定热窗](heat.md)相比，只取单个热时的裸磁点，时间及空间方向都无需差分。另见 03 [正欧氏时间轴磁源](../../20261211-ising-c4-03-even-channel/support/source.md)用中线核处理 $(1+E)^{-1}$，两份证明在最后一步都用比较幂作参数并对导数取符号。本页的线性项也可写成[二点值的正尺度平均](mixture.md)。

原格上沿用 03 整数面表的 $T,g_R,\mathcal A,A_N,[\,\cdot\,]_R$，置 $V_R=T\sigma_0/g_R$，其中 $\sigma_0$ 位于字母表所指定格面的中心。则
$$
 \begin{aligned}
   \sup_X Y(X)
     =\sup_{\mathcal A}\lim_{N\to\infty}\limsup_{R\to\infty}
        \Big(4\Re[V_R^*A_N]_R
             -2[A_N^*A_N]_R-2[A_N A_N^*]_R
             -G(2Re_0)/G(Re_0)\Big).
 \end{aligned}                                                     \tag{2}
$$
只简化了探针。测试表仍取遍全部未来锥，且各上确界和极限的次序如式。尚未从原格证明此式非正。

## 去幂后的精确投影差

写 $S(E)=2\pi\rho_X((0,E])$，$S_{\rm s}$ 为实际标准部分的对应量，
$$
       K_X(r)=\int_0^\infty e^{-rE} S(E)dE,\qquad
       \delta_-=2\alpha-1,\quad\delta_+=2\beta-1 ,
$$
其中 $0<\delta_-\le\delta_+<1/2$ 来自共同滑动幂。以下 $d$ 可在 $(0,1)$ 的任意内紧段选取。取
$$
         f(E)=\mathbf1_{E>0} E^{d/2}e^{-E},\qquad
         A(x)=e^{-dx} S(e^x),\qquad
         B(z)=(-iz)^{-d/2} V(z).
$$
$V$ 是[裸点波稿 (3)](gram.md#交换子在质量坐标的表示)的速度空间向量，上半平面延拓用 03 能量图的同一公式去掉 $z^2(1-c^{-2})$。若标准磁质量为零取 $V=0$。实边值满足 $\|V(\pm E)\|^2=S_{\rm s}(E)$ 对几乎处处 $E>0$ 成立，且
$$
 \begin{aligned}
    \|B(z)\|^2 &\le C\big(|z|^{\delta_--d}+|z|^{\delta_+-d}\big),\\
    b(E)&:=A(\log|E|)-\|B(E)\|^2\ge0 .
 \end{aligned}
$$
确实按[能量图 (2)](../../20261211-ising-c4-03-even-channel/support/hardy.md#上半平面解析延拓)第一行，在去掉角因子后以算术平均盖住几何平均，给 $\|V(e^{x+i\theta})\|^2\le(P_\theta*S_{\rm s}(e^\cdot))(x)$。条带概率核 $P_\theta$ 在两尾受 $C e^{-|t|}$ 上盖，而 $S(E)\le C(E^{\delta_-}+E^{\delta_+})$。这也使原稿的弱全纯及强边值证明适用，因 $S_{\rm s}$ 连续。

令 $\Pi$ 为整能量轴正时间 Fourier 投影，$f_+=\Pi f,\ f_-=(1-\Pi)f$。有
$$
 \begin{aligned}
       Y(X)&=I_d(X)+2D_d(X),\\
       I_d(X)&=\int_{\mathbb R}\big(f(E)^2-2|f_-(E)|^2\big)
                                             A(\log|E|)dE,\\
       D_d(X)&=\int_{\mathbb R} b(E)|f_-(E)|^2dE
                                      +\|\Pi B f_-\|^2 ,\\
       D_d(X)&\ge c\,G_X(1) .
 \end{aligned}                                                     \tag{3}
$$
$G_X$ 为裸点波稿中的交换子差。特别 $D_d(X)>0$ 在所有非固定切线上成立。证明如下。

在标准部分，实际点波是 $Bf$ 乘一个常相位，$R_X$ 为 $\Pi$ 压到正能量。标准外部分 $R_X=1$。故 $Y=\|\psi_1\|^2-2\|(1-\Pi)Bf\|^2$。$f_\pm$ 在相应闭半平面的模均有 $C/(1+|z|)$ 上盖，且
$$
                 |f_-(z)|\ge c/(1+|z|)\qquad(\Im z\le0).
$$
为见此，看 $f$ 的 Cauchy 积分。$f$ 是共同正阶 Hölder 函数且大端指数下降，故闭半平面连续且有界。在无穷端，乘 $z$ 后的首项为非零常数，余项是 $E f(E)$ 的 Cauchy 积分，趋于零。可在 $\Re z$ 的单位邻域内扣中心值，外部用可积性。下半平面内和正实边的非零性看虚部，负实边及零点用 $f(E)/E$ 可积和实积分定号。全段一致性用 $d$ 在内紧段变化时的连续性。于是 $B f_+$ 在上半平面 Hardy 二次空间内，因为零端模平方的幂大于 $-1$，无穷端小于 $-1$。所以 $(1-\Pi)Bf=(1-\Pi)Bf_-$。展开平方即得前三式。

在下半平面取 $J=[(1-\Pi)Bf_-]/f_-$。上述下盖保证 $J(z)/(z-i)$ 在下半平面 Hardy 二次空间。另一方面 $(B(z)-B(i))/(z-i)$ 在上半平面 Hardy 二次空间，用可去奇点和同一幂上盖。由 $(B-J)f_-=\Pi B f_-$，将 $(B-J)/(E-i)$ 作正时间投影，得
$$
    \int_{\mathbb R}
          \frac{b(E)+\|B(E)-B(i)\|^2}{1+E^2}dE
                          \le C D_d(X).
$$
对 $E,F>0$，裸点波稿的差核满足
$$
 \begin{aligned}
 2\big(\sqrt{S(E)S(F)}-\Re\langle V(E),V(F)\rangle\big)
      \le (EF)^{d/2}\big(b(E)+b(F)+\|B(E)-B(F)\|^2\big)
 \end{aligned}
$$
由算术几何平均。以 $e^{-E-F}dE\,dF$ 积分并各与 $B(i)$ 比较，得 (3) 末式。

## 二点函数的正核

令
$$
 \begin{aligned}
     J_0(v)&=\pi^{-1}\log\coth(|v|/2),\\
     q_d(\tau)&=
      \frac{1}{2\pi}\frac{\tau}
         {2\sinh(\tau/2)\,[2\cosh(\tau/2)]^{d+1}},\\
     z(\tau,t)&=\log(2\cosh(\tau/2))+(1/2-t)\tau,\qquad 0\le t\le1,\\
     \Psi_d(x)&=e^{(1+d)x}K_X(e^x),\\
     H_d(x)&=\int_{\mathbb R}q_d(\tau)
              \int_0^1 (J_0*\Psi_d)(x+z(\tau,t))\,dt\,d\tau .
 \end{aligned}
$$
全为正核，且有精确恒等式
$$
                       \boxed{\quad I_d(X)=-H_d''(0).\quad}        \tag{4}
$$
这里及下文 $H_d$ 随 $X$ 变化。$\Psi_d$ 的各固定阶导数同受 $C(e^{(d-\delta_-)x}+e^{(d-\delta_+)x})$ 上盖，直接对 Laplace 核求导并以一半的指数吸收幂。因 $|d-\delta_\pm|<1$，$J_0$ 两尾指数率为一，$0\le z\le \log 2+|\tau|$，$q_d$ 的尾受 $C(1+|\tau|)e^{-(1+d/2)|\tau|}$ 上盖，$H_d$ 各阶导数也有同一上盖。它们关于 $X$ 连续，关于 $d$ 实解析，后者可直接在内紧段的复邻域内支配积分。关于 $X$ 的导数读数连续性也由 Laplace 测度的局部弱收敛及统一指数尾得到。

为证 (4)，先将 $A$ 换成 $\mathbb R$ 上光滑紧支函数，$\Psi_d$ 同时按
$$
            \Psi_d(x)=\int_{\mathbb R}
                   e^{(d+1)(u+x)-e^{u+x}}A(u)du
$$
替换。记 $a(E)=A(\log|E|)$，$\mathcal H$ 为 Hilbert 变换，核为 $\pi^{-1}\operatorname{pv}(E-F)^{-1}$，故 $\Pi=(1+i\mathcal H)/2$。由
$$
         2 f_+^2=f^2-2|f_-|^2+i f\mathcal H f
$$
及 $\int (a+i\mathcal H a) f_+^2=0$，得到
$$
 \begin{aligned}
   I_d
       &=\int f\,\mathcal H f\,\mathcal H a\\
       &=\frac{1}{2\pi}\iint_{E,F>0} f(E)f(F)
                  \frac{\mathcal H a(E)-\mathcal H a(F)}
                        {E-F}dE\,dF .
 \end{aligned}
$$
零积分用两因子都在正时间 Hardy 二次空间，$f_+$ 还一致有界。末式由主值对称化，$\mathcal H a$ 的导数有界。按偶延拓换元
$$
      \mathcal H a(e^u)
        =\frac1\pi\operatorname{pv}\int
                     \frac{A(u-v)}{\sinh v}dv
        =-(J_0'*A)(u).
$$
写 $L A=-(J_0*A)''$。把上式差商拆成 $(\log E-\log F)/(E-F)$ 和沿对数区间的 $L A$ 平均。对固定的 $t$ 换元
$$
      \tau=\log E-\log F,\qquad u=t\log E+(1-t)\log F .
$$
此时 $E+F=e^{u+z}$，$dE\,dF=EF\,du\,d\tau$，并且
$$
       (EF)^{(d+1)/2}=
           e^{(d+1)(u+z)}[2\cosh(\tau/2)]^{-(d+1)} .
$$
故
$$
   I_d=\int q_d(\tau)\int_0^1\int_{\mathbb R}
            e^{(d+1)(u+z)-e^{u+z}}(L A)(u)\,du\,dt\,d\tau.
$$
对内层将 $L$ 移到光滑核，利用 $J_0$ 偶，得到 $-(J_0*\Psi_d)''(z)$，即 (4)。最后将真实 $A$ 先截断再以光滑近似单位卷积。可保持共同上盖 $C(e^{(\delta_--d)u}+e^{(\delta_+-d)u})$ 和几乎处处收敛。左侧用 $|f_\pm|\le C/(1+|E|)$ 支配，右侧用本节开头的导数上盖支配。不对实际累计谱取普通导数，允许原子。

## 参数两端与回归

取 $0<d_0<\delta_-\le\delta_+<d_1<1$。由 $\sigma_s X=X(e^s\,\cdot)/\sqrt{K_X(e^s)}$，
$$
          H_{d,\sigma_s X}(x)=H_{d,X}(x+s)/\Psi_{d,X}(s).
$$
若 (1) 前件成立，(3)–(4) 使 $H_{d,X}''(s)\ge0$ 对每个 $s$ 和 $d\in[d_0,d_1]$ 成立，且在一切非固定轨道上处处严格。由共同幂，正函数 $H_{d_0,X}$ 在正无穷趋零，$H_{d_1,X}$ 在负无穷趋零。故对每个 $X$，
$$
                  H'_{d_0,X}(0)<0<H'_{d_1,X}(0).
$$
置
$$
            U(X)=\int_{d_0}^{d_1}
                         \mathbf1_{\{H'_{d,X}(0)>0\}}\,dd .
$$
$U$ 有界连续，因每枚 $X$ 的解析函数 $d\mapsto H'_{d,X}(0)$ 只有有限个零点。若 $X$ 非固定，$U(\sigma_1 X)>U(X)$。确实每个 $d$ 的导数都严格增加，且在 $s=0$ 取从负到正的一处过零点。到 $s=1$ 此点已严格为正，因而左邻一整个小段的指标从零变为一。

若 C 失败，按[原格回归 (6)](../balance/return.md#正性和较弱的端点条件)存在支在非固定集的非零测度 $\eta$。取该式的函数为 $-U$，其差处处正，负部为零，故差可积且积分为零，矛盾。这里没有把 $\eta$ 当作有限测度。得 (1)。

最后核对 (2)。在[热窗稿 (7)](heat.md#格点差分的极限)改取 $D_R=\sigma_0/g_R$ 和 $j=1$，同样有范数上盖及横向移动 $z$ 后的范数误差 $C|z|_1/R$。这次只用零阶和二阶格点差分。仍先以宽度 $\epsilon R$ 的光滑面窗作平移平均，误差至多 $C\epsilon$。固定 $\epsilon$ 后用 03 的固定表极限，连续切线上令 $\epsilon\downarrow0$ 得 $e^{-E}$ 的单磁波，因面窗 Fourier 模不超过一，能量有固定指数阻尼。统一误差也给这枚波的变动切线强连续性。于是可原样应用 03 的 Bernstein 极限和两槽配方。最后 $[V_R^* V_R]_R=G(2Re_0)/G(Re_0)$，得 (2)。
