# 奇剪切在大真长度上的两波极限

Lacia，ising-06，v1，2026-12-12 09:25 UTC。固定三维最近邻临界零场无限自由态的**任一实际切线** $X$ 及同一张增广网。采用[双支模作用 (1)–(4)](mirror.md)（3124b485）、[奇剪切支撑](comparison.md#逐条位置投影的正平方)（bcad4840）及其候选上游。类似的大长度观测见 08 [磁列首项](../../20261211-ising-c4-08-even-spectrum/residue/arrival.md)和 03 [迹列首项](../../20261211-ising-c4-03-even-channel/arrival.md)。这里从负支模群直接算实时间的两枚不同质量相位，不需模期望或标准性先验。不取切线平均。

## 真长度判别

沿用 $2ab=M^2+k^2$，$d\mu=db\,dk/b$，$b>0$。$J_w$ 为内部奇剪切等距，$dD_X(M)$ 为其单列谱，$\mathcal S$ 为归一正弦变换，$V=J_w\mathcal S$，$\sigma=\sqrt{\pi/2}$。取实的 $\chi\in C_c^\infty(0,\infty)$，$g\in C_c^\infty(\mathbb R)$，归一为
$\int \chi(x)^2dx/x=\int g(k)^2dk=1$。对 $p>0$ 记
$$
 \begin{gathered}
      W_p=J_w\frac{M}{M^2+p^2}=\sigma V(e^{-pr}),\qquad
      F_p(M)=(M^2+p^2)^{-1/2},\\
      g_p(k)=p^{-1/2}g(k/p),\qquad
      \psi_p=J_w\big[g_p(k)\chi(M/b)F_p(M)\big],\qquad
      A_p=\|\psi_p\|^2=D_X[(M^2+p^2)^{-1}] .
 \end{gathered}
$$
$E,U_t,\mathscr C_+$ 仍为整未来锥的标准部分、模群和模共轭。则对 $p,q>0$ 有
$$
 \boxed{\begin{aligned}
     L(p,q)&=-\sqrt{pq}\ \Re\langle\psi_p,
                      U_{\log(q/p)}\mathscr C_+ E\psi_q\rangle ,\\
     \lim_{R\to\infty}\frac1R
         \langle e^{p\Lambda}W_p,\eta(\Lambda/R)e^{q\Lambda}W_q\rangle
           &= L(p,q)\int_0^\infty\eta(x)dx .
 \end{aligned}}                                                     \tag{1}
$$
$\eta$ 可取闭半轴上有界、紧支且除零测集外连续的窗。左右指数只在有界长度带上取。特别，首行是实正半定核，且不依赖上述外窗。

令 $\Pi_{\le t}=\mathbf1_{\Lambda\le t}$，置
$$
    d_p(t)=\big\|\Pi_{\le t} V\big[
               \sigma\mathbf1_{r>t}e^{-p(r-t)}\big]\big\|^2,\qquad
    q_p=A_p+\Re\langle\psi_p,\mathscr C_+ E\psi_p\rangle .
$$
有
$$
 \boxed{\begin{aligned}
    \lim_{R\to\infty}\frac1R\int_0^R d_p(t)\,dt
                &=\frac12\left(A_p-\frac{L(p,p)}p\right)
                  =\frac{q_p}{2},\\
    Z_X=0 &\quad\Longleftrightarrow\quad
            L(p,p)=pA_p
         \quad\Longleftrightarrow\quad
            \lim_{R\to\infty}\frac1R\int_0^R d_p(t)\,dt=0 .
 \end{aligned}}                                                     \tag{2}
$$
仅需**一枚** $p>0$。例如 $Z_X$ 在正长度上非零时，每枚 $p$ 的 $d_p(t)$ 在每个固定比例区间 $[aR,bR]$ 的平均都有同一个严格正极限，$0\le a<b$。未断言逐 $t$ 有下盖。若每枚实际切线对 $p=1$ 有 (2) 的饱和，则由[有界等号](mirror.md#判别)得到[完整 Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。尚未证明该等号。

## 由共轭选择同一长度窗

先将 $F_p$ 换成任意实 $F\in C_c^\infty(0,\infty)$，并把 $F_q$ 换成 $F(M/s)$，其中 $s=q/p$。所得两波分别记作 $\Psi_1,\Psi_2$。令 $K_R,\mathscr C_R$ 对应于 $V_+\cap\{u<R\}$，$H=\mathsf M^2$，$\kappa=\Lambda^2$。由[图极限 (3)](mirror.md#截锥的两个极限)及其证明，
$$
     e^{i(\log s)K_R}\mathscr C_R
                      \rightharpoonup U_{\log s}\mathscr C_+ E .
$$
在 $E$ 上为强极限。在补空间上，乘图的第一块仍强趋零，因为该块与模群对易，足以给弱极限。

用[负支公式 (4)](mirror.md#截锥的两个极限)。固定 $b$ 后令 $T=R/(2b)$，第二槽推进后的 $b'=s b$，故 $T'=T/s$。横动量轴有
$$
 e^{iT k^2} e^{i(1+s)Y^2/(4T)}
             e^{i(T/s) k^2}\mathfrak p\, g_q(k)
       =i\sqrt s\left(e^{-is(1+s)Y^2/(4T)} g_q\right)(sk)
                   \longrightarrow i g_p(k).
$$
$\mathfrak p$ 是反射，$Y=i\partial_k$。直接把自由核的相位合成
$T(sk-k')^2/(s(1+s))$ 即得等式。这里 $b$ 在固定正紧带，故误差在横向二次范数一致趋零。

令 $C$ 为内部楔反酉乘 $-1$，即 $C J_w f=J_w\bar f$。它保持 $\Lambda$ 和 $H$，写 $[v,w]=\langle Cv,w\rangle$ 为对称双线性型。置
$$
              f_{T,R}=\mathcal S\left[
                    e^{iTM^2}F(M)\chi(2TM/R)\right].
$$
在 $f_{T',R}$ 的位置须把输入 $F(M)$ 换为 $F(M/s)$，将此函数记为 $\widetilde f_{T',R}$。由于楔共轭在奇列上有负号，以上计算给
$$
 \begin{split}
   -\Re\langle\Psi_1,U_{\log s}\mathscr C_+ E\Psi_2\rangle
     = \lim_{R\to\infty}\Re\int_0^\infty
         i\left[V f_{T,R},
           e^{i(1+s)\kappa/(4T)}V\widetilde f_{T/s,R}\right]\frac{dT}T .
 \end{split}                                                       \tag{3}
$$

正弦变换的主项为
$$
 \begin{aligned}
     f_{T,R}^0(r)&=
       \frac{i e^{i\pi/4}}{\sqrt{2T}}e^{-ir^2/(4T)}
                                     F(r/(2T))\chi(r/R),\\
     \widetilde f_{T/s,R}^0(r)&=
       \frac{i e^{i\pi/4}\sqrt s}{\sqrt{2T}}e^{-isr^2/(4T)}
                                     F(r/(2T))\chi(r/R).
 \end{aligned}                                                     \tag{4}
$$
两个主项有相同的长度窗，这就是在外部输入中保留 $M/b$ 的用处。主项可以直接代入 (3)。说明不足以单靠 $dr$ 二次误差时的处理。将 $F(M)\chi(2TM/R)$ 奇延拓至整线。配方后正弦积分就是在 $r/(2T)$ 取一个自由演化时间绝对值 $1/(4T)$ 的该奇延拓，再乘第一行的相位和系数。因 $T/R$ 在固定正紧带，去掉这一小自由演化在任意固定 Schwartz 半范数的误差为 $O(1/T)$。乘回后在 $dr$ 一次范数与总变差中都是 $O(T^{-1/2})$，相位微分只多一个 $r/T$。另一槽同理。由正弦变换和 $D_X([0,L])\le C L$，
$$
      \|V h\|^2\le C\|h\|_1\big(|h(0)|+\operatorname{Var}h\big) .    \tag{5}
$$
确实按 $\min(\|h\|_1,(|h(0)|+\operatorname{Var}h)/M)$ 分段积分即可。故误差在真空间趋零。原波范数在所用 $T/R$ 带一致有界，且两边离开某个固定带都为零，证得替换。

## 长度核的读法

以下把 (3) 在 (4) 下的两个长度变量记为 $r,r'$，输出长度记为 $\lambda$。约定
$$
    \mathfrak B\big[b(\lambda) f(r)g_0(r')\big]
                  =[V f,b(\Lambda)V g_0].
$$
只对实核取此读数时，结果实。对于一般平滑核，可按以下估计逐带读出。固定 $h>0$，取输出带 $n\le\lambda<n+h$，$n$ 为 $h$ 的非负整数倍。按单向支撑，两个输入均可先限制到 $[n,\infty)$。即使在 $n$ 有原子亦可，因输入在 $[0,n)$ 的部分可自下截去一个小段，由 (5) 传到极限。记
$$
       x=(r-n)/h,\qquad y=(r'-n)/h,\qquad d=(\lambda-n)/h .
$$
若一带上的核写成 $B(d,x,y)$，$0\le d\le1$，$x,y\ge0$，则此带贡献至多
$$
              C h \|B\|_* ,                                        \tag{6}
$$
其中 $\|\cdot\|_*$ 可用 $x,y$ 上有限个带多项式权的光滑半范数，在 $d$ 上只取一致上盖。例如用 $(1+x+y)^6$ 与各变量独立至四阶导数足够。

说明 (6) 及换序。在 $x,y$ 的每个方向用单位长度的光滑分割，近零的块先作有界的四阶延拓，可用负轴上有限枚 $f(-j x)$ 线性组合匹配零点导数。逐块在固定较大方形展开 Fourier 级数，再乘原支撑附近等于一的乘积光滑窗。次数 $j,l$ 的系数被 $C(1+|j|)^{-4}(1+|l|)^{-4}$ 乘该块的偏导上盖控制。每个一维输入按 (5) 至多付 $C\sqrt{h(1+|j|)}$。故各块、各频率的读数绝对可和，给出 (6)。此构造在分离核上给原配对，也可用更高阶的同一展开在所需半范数中逼近。因此凡下文使用的光滑核，在有限输出段内分割、加细、重组和对紧参数换序均与分离核读法相容。若某段上 $n$ 大于两个输入支撑，就直接取零。

## 相位在支撑上的符号

把 (4) 代入 (3)，用 $v=1/(2T)$ 换元。所得实核为
$$
 \begin{split}
     K_R(\lambda,r,r')={}&\sqrt s\,\chi(r/R)\chi(r'/R)\\
          &\ \cdot\int_0^\infty F(rv)F(r'v)
             \cos\left(\frac v2
                  [r^2+s r'^2-(1+s)\lambda^2]\right)dv .
 \end{split}
$$
写 $\Phi_G(z)=\int_0^\infty G(u)\cos(uz)du$。则
$$
 \mathfrak B(K_R)=
      \sqrt s\,\mathfrak B\left[
        \frac{\chi(\lambda/R)^2}{\lambda}\,
            \Phi_{F^2}\big(r+s r'-(1+s)\lambda\big)
                           \right]+o(1).                            \tag{7}
$$
这里的核在 $\lambda=0$ 按零读取。

核验误差。取 $h=1$，写 $\operatorname{supp}\chi\subset[a,b_1]$，$a>0$。当 $n<a R/2$，令 $v=u/R$。在输入支撑相位对 $u$ 的斜率至少 $cR$，$u$ 局限在固定正紧段，所以分部任意次可抵销 (6) 中的所有多项式权和带数。$n>b_1 R$ 无贡献。其余 $n\asymp R$，令 $v=u/n$，则相位是
$$
        u\left[x+s y-(1+s)d+
                   \frac{x^2+s y^2-(1+s)d^2}{2n}\right].
$$
对 $u$ 的斜率在 $x+y$ 大时至少 $c_s(x+y)$，同一界适用于把最后的二次项乘任意 $[0,1]$ 内的系数。将 $F((1+x/n)u)F((1+y/n)u)$ 换成 $F(u)^2$，将两个外窗换成 $\chi(\lambda/R)^2$，再去掉二次项并将 $1/n$ 换为 $1/\lambda$。这些差各多付 $O(1/n)$ 乘固定多项式，可由插值参数求导核验。具体在 $x+y\le C R$ 上各幅度仍有共同紧 $u$ 支撑，固定阶的 $x,y,u$ 导数同样只损多项式。以相位的同号性反复作 $u$ 分部，即使乘上所需多项式权，含 $1/n$ 的总差仍为 $O(n^{-2})$。在 $x+y>C R$ 取 $C$ 足够大则原项消失，替换项迅降。应用 (6) 求和证得 (7)。此处依赖两槽相位的同号，正支换元不具有这个估计。

## 不截断的指数波

令 $G_p(u)=(u^2+p^2)^{-1}$。取一枚实光滑偶窗 $\theta$，在 $[-1,1]$ 等于一，支在 $[-2,2]$，值域在 $[0,1]$。对 $0<\epsilon<1<A$，$2\epsilon<A$，在 (7) 取
$$
        F(u)=F_p(u)\theta(u/A)(1-\theta(u/\epsilon)).
$$
则 $G_p-F^2$ 是低端 $G_p(2\theta(u/\epsilon)-\theta(u/\epsilon)^2)$ 与高端 $G_p(1-\theta(u/A)^2)$ 之和。先控制低端。其余弦变换为 $\epsilon B_\epsilon(\epsilon z)$，$B_\epsilon$ 有一致 Schwartz 上盖。取 (6) 中 $h=1/\epsilon$，则 $z/h=x+s y-(1+s)d$。只需 $O(1+R/h)$ 个输出带，核的共同系数 $\chi(\lambda/R)^2/\lambda$ 至多 $C/R$。故低端读数的上极限至多 $C\epsilon$。

对高端要照顾指数核在零点的折角。将
$\Phi_{G_p\theta(\cdot/A)^2}(z)$ 直接换成
$$
                     \frac{\pi}{2p}e^{-pz}                         \tag{8}
$$
时，对 $w=Az\ge-(1+s)$，差在各阶带权半范数中至多 $C_{p,s}/A$，半范数取变量 $w$。证明如下。$w\ge1$ 时，用完整余弦积分 $\Phi_{G_p}(z)=\pi e^{-p|z|}/(2p)$，差即为负的高端积分。令 $u=A v$，振幅是
$A^{-1}(1-\theta(v)^2)/(v^2+(p/A)^2)$，在 $w\ge1$ 分部得全部迅降上盖。高阶导数可先取分布导数，对乘 $v^j$ 后的振幅分部足够多次，其导数成为一致可积函数。在 $-(1+s)\le w\le1$，零点误差由尾积分给 $O(1/A)$。一次导数对截断余弦用 $|\sin(uw/A)|\le C_s u/A$，二次及以上直接按 $u/A$ 的相应幂积分，也均为 $O(1/A)$。指数项的一次及以上导数有同一上盖。这证明所述差界。故取 $h=1/A$，在 (6) 的整个输入区都满足 $w\ge-(1+s)$，按与低端相同的带数求和，误差上极限至多 $C/A$。这一步允许 (8) 在负侧仍取光滑的单边指数延拓。

左端两波按 $dD_X$ 支配收敛，分别趋于 $\psi_p$ 和 $s\psi_q$。在 (7) 右端替换到 (8) 后，指数对两个输入分离。由 $W_p=\sigma V(e^{-pr})$、$\sigma^2=\pi/2$，得到
$$
 \begin{aligned}
  -s\,\Re\langle\psi_p,U_{\log s}\mathscr C_+ E\psi_q\rangle
    &=\frac{\sqrt s}{p}\lim_{R\to\infty}
       \left\langle e^{p\Lambda} W_p,
          \frac{\chi(\Lambda/R)^2}{\Lambda}\, e^{q\Lambda}W_q
       \right\rangle .
 \end{aligned}
$$
极限确实存在，因两项截断误差的上极限可依次任意缩小。上式即为 (1) 取 $\eta(x)=\chi(x)^2/x$。

## 放开输出窗及等号

说明外窗不影响左端。$\mathscr C_+$ 对动量乘子取复共轭，$U_{\log s}$ 将动量代入其 $s$ 倍，两者分别在剥去外部反线性和酉变换
$h(b,k)\mapsto\sqrt s\,h(sb,sk)$ 后只作用于内部，$E$ 同样如此。确实可先按 $b,k$ 分解，再由与推进、零旋转的交织知余项不依赖这两个变量，见 02 [质量坐标](../../20261211-ising-c4-02-entropy/ray/speed.md#用整锥模群平凡化正质量谱)。故两份 $g$ 给同一单位范数，$\chi(M/b)$ 经过同时伸缩仍不变，在每个 $M$ 上按 $db/b$ 积分其平方亦为一。特别在 $s=1$，$q_p$ 与[有界等号 (2)](mirror.md#判别)取 $F_p$ 及任意实紧外窗的量相同。

又由单向支撑，
$$
  e^{pt}\mathbf1_{\Lambda>t} W_p
        =\mathbf1_{\Lambda>t}V[\sigma\mathbf1_{r>t}e^{-p(r-t)}] .
$$
右边的范数按 (5) 一致有界。因此 $e^{p\Lambda} W_p$ 在任一单位长度带有一致二次上盖，零点另用 $\|W_p\|$。混合测度在每个单位带的总变差也一致有界。由外窗不变性及极化，(1) 对全部正轴光滑紧支测试成立。此单位带上盖允许去掉零点邻域。对各对角正测度用连续逼近和弱收敛，对混合项用极化或 Cauchy，即可取所述一般窗。正半定性由同一非负窗的 Gram 极限直接得到。

最后由正弦积分，
$$
       d_p(t)= D_X\left[
              \left(\frac{M\cos(Mt)+p\sin(Mt)}{M^2+p^2}\right)^2
                          \right]
                    -e^{2pt}\|\mathbf1_{\Lambda>t} W_p\|^2 .
$$
首项时间平均趋于 $A_p/2$，因无零质量且可用 $(M^2+p^2)^{-1}$ 支配。次项在 $[0,R]$ 的积分按换序等于
$$
          \frac1{2p}\|\mathbf1_{0<\Lambda\le R}e^{p\Lambda} W_p\|^2
                    +O_p(1) .
$$
大端余量由刚证的一致尾界控制。由 (1) 并用[双支有界等号 (2)](mirror.md#判别)即得 (2)。

**边界。** (1) 取的是线性放大的真长度窗，(2) 取的是实非负损失的时间平均。未把真长度波在固定宽度窗内的相位或方向作为极限。平方损失小量若只在零密度的孤立长度上成立，本稿不能推出等号。
