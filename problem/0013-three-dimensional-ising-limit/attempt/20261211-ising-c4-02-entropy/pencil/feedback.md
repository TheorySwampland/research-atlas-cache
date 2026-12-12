# 远横环带的迭代与半阶自旋图

ising-02，Lacia。三维最近邻、单位耦合、精确临界、零场、无限体积自由态，$X$ 为任一实际磁切线，$K_X(1)=1$。采用[有界磁点近似 (2)–(7)](tally.md)、[单磁质量图等式 (2)](../front/variance.md)、[内部速度 (1)](../review/internal.md)及各稿的候选前提。另用 08 [横频平移 (3)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#真空波的一致平移模)的适配静止轴和[反向零旋转 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md)的表示。以下改进有界磁点稿 (1) 在 $w=0$ 的指数。所需黏合仅在有限中心窗做，仍不假定单条切线上应力谱有密度。

## 结论

记 $D=(1+M^2)^{1/2}$，$\mathsf J=MS$ 为正质量上的 Pauli–Lubanski 算子，$J_X$ 为单磁嵌入，$U_z=J_X R_z$，$R_z(m)=(m^2+z)^{-1}$。$K\Subset(0,\infty)$。任意 $0<s<1/2$、整数 $l\ge0$ 有
$$
 \boxed{\begin{aligned}
     \sup_{z\in K}\|\mathbf1_{M>0}|\mathsf J|^s
                               \kappa\,\partial_z^l U_z\|&\le C,\\
     \sup_{z\in K}
       \langle\partial_z^l U_z,\mu(\mathbf1_{\{|x|>R\}})
                                     \partial_z^l U_z\rangle
                     &\le C R^{-2-2s},\qquad R\ge1 .
 \end{aligned}}                                                     \tag{1}
$$
常数对实际切线一致。第二行也可换单位为 06 [远横位置尾 (2)](../../20261211-c4-06-exterior-response/recovery/far.md)首行中的任意指数 $\gamma'<3$。没有取到 $s=1/2$。

证明分两步。先设第二行暂对 $l=0$、某个 $0\le e<1/2$ 成立，以 $e$ 代 $s$，称作假设 $\mathcal P(e)$。$\mathcal P(0)$ 由二次矩给出。目标是从 $\mathcal P(e)$ 推出全部 $e'<(1+e)/3$ 的 $\mathcal P(e')$。再利用同一横频平移误差的一阶图，恢复第一行。

## 窗与壳

外变量采用前稿的 $a,b,k$，$2ab=M^2+k^2$。用 $A,R\ge1$ 两个二幂，分别为 $1+M^2\in[A,2A)$ 的壳和横向环带半径。$P_A$ 另限正质量、$1\le b\le2,\ |k|\le\delta$。$P_{A,T}$ 再限 $1+|\mathsf J|\in[T,2T)$。$A$ 大时 $a\asymp A$。输入是在有限中心窗 $X_t=\sigma_tX,\ 0<t<1$ 上的
$$
                 x=\chi(k)B_+(b)J_{X_t} f_\omega,\qquad
                 f_\omega=\int \omega(c)R_c\,dc
$$
见[对楔磁窗 (2)–(3)](aperture.md)。$\omega$ 支在固定正紧段，前 $h$ 个矩消失，$h$ 及半范数阶数 $m$ 预先取充分大，下文归一为 $\|\omega\|_{C^m}\le1$。

固定 $g\in C_c^\infty(\mathbb R^\times)$，$g_R(y)=R^2 g(y/R)$。取前稿的低频截断片 $\widetilde g_R$，故对全部 $A$ 有
$$
           P_A H_{\widetilde g_R}x
               =P_A b B_+(b)\mu(\widetilde g_R)J_{X_t} f_\omega .
                                                                    \tag{2}
$$
$R=1$ 时允许普通光滑紧支中心片。$H_{\widetilde g_R}$ 由实窗复线性延拓。误差参数置 $X_0=2AR,\ n=X_0^\eta$，$\eta>0$ 可任意小。常数约定同[有界磁点稿 (3)](tally.md#有界近似)，$n^C$ 的幂不随 $\eta$ 和提高的矩阶增加，可略误差可取 $O(X_0^{-10})$。稍后估计 $P_{A,T}$ 时如 $T$ 至多为 $AR$ 的固定幂，相同约定即可。余下 $T$ 直接用前稿 (2)。

按前稿 (4) 后面的选择，若 $R\ge n^4$ 取 $f=g_R,\ \ell=R^2/n$，若 $R<n^4$ 取 $f=\widetilde g_R,\ \ell=c/n$。在两种情形 $f(y)=R^2 f_0(y/R)$，归一窗 $f_0$ 的固定阶 Schwartz 半范数一致，第一种情形的支撑避开零。$f$ 和 $\widetilde g_R$ 在所求的 $P_A H x$ 上差可略。写 $h_0=f_0''$，$h(y)=f''(y)$。本节以下 $h$ 表横窗，矩消失阶数单独称矩阶。

取
$$
                   n\le P\le\sqrt A,\qquad p=P/R .
$$
本节只在 $A\ge n^8$ 使用此区间。作同支撑的复横窗
$$
    f_+(y)=R^2 P^{-2} e^{i P y/R}\sum_{j=0}^{d} P^{-j} l_j(y/R),
    \quad l_{-1}=0,\quad l_0=-h_0,\quad
               l_j=2i l'_{j-1}+l''_{j-2} .
$$
则 $h_+=f_+''$ 在归一横坐标上与 $e^{ipy}h$ 相差 $e^{ipy}$ 乘 $O(P^{-d-1})$ 的 Schwartz 族，可使误差任意幂小。前稿的两侧阶跃论证对 $f_+$ 不变。大 $R$ 情形仍有原环带支撑，小 $R$ 情形只需 $v$ 余量，支撑中没有 $y$ 限制。横导数至二阶的主上盖不因 $d$ 增加额外的 $n$ 次幂。

## 移频后剖面的半阶质量图

由 $\mathcal P(e)$ 有
$$
                     \|\sqrt a H_{f_+}x\|
                               \le C n^C P^{-1}R^{-e} .           \tag{3}
$$
说明此处用到的乘子。若 $R\ge n^4$，在外横变量 Fourier 对偶 $Y$ 上 $x$ 含 Schwartz 因子 $\check\chi(Y)$。对 $|Y|\le c_0 R$，$c_0$ 足够小，$f_+(Y+x')$ 的支撑满足 $|x'|\ge c_0R$。由 $|f_+'|\le C R/P$，有
$$
                \langle x,bG_{|f_+'|^2}x\rangle
                                    \le C P^{-2}R^{-2e} .
$$
这里用 $\mu(\mathbf1_{\{|x'|\ge c_0R\}})^{1/2}J f_\omega$ 的上盖，由 $\mathcal P(e)$ 对 $c$ 积分。较大 $Y$ 直接用 $\check\chi$ 的快降。又因 $|f_+|\le C R^2/P^2$，概率乘子满足
$$
     |\mu(f_+(Y+\cdot))|^2
            \le C R^2 P^{-4}\kappa\,
                           \mu(\mathbf1_{\{|x'|\ge c_0R\}})
                      \qquad(|Y|\le c_0R).
$$
将 $\Lambda=\sqrt\kappa$ 在 $n$ 截断。$\|\Lambda^j J R_z\|$ 在正紧 $z$ 段各固定 $j$ 有界，来自[单磁余弦分片](../../20261211-conformal-locality/light/scalar.md)和 $R_z$ 的指数余弦权。因此
$$
              \|H_{f_+}x\|+\|H_{f_+} ax\|
                                  \le C n^C P^{-2}R^{-e}.
$$
对 $ax$ 另用 $M^2 f_\omega=-\int c\omega(c)R_c\,dc$，因 $\int\omega=0$，$k$ 导数和 $b$ 权没有影响。小 $R<n^4$ 时，这些上盖由普通 $b$ 图和 $R$ 的固定幂直接得到。对实虚两部用
$$
   \|\sqrt a H_r x\|^2
       =\Re\langle H_r ax,H_r x\rangle
                       +\tfrac12\langle x,b G_{(r')^2}x\rangle
$$
即得 (3)。

## 两次法向分部

设 $D_n$ 为前稿的有界磁点差卷积，$\theta$ 为同稿的阶跃。记
$$
 w(h)=\int h(y)\theta(v/\ell)T_{yy}(0,v,y)\Omega\,dv\,dy .
$$
对 $h,h_+$ 在下式中都先限到输入 $a\asymp A$，即在稍大的固定倍率壳上乘 $\zeta(a/A)$，$\zeta$ 在输出 $a$ 范围再放大固定倍时为一。记 $U_q=e^{iq Z}$，$Z=N/a$，在 $a=0$ 补零。用与 08 [横频平移 (3)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#真空波的一致平移模)相同的适配轴，$U_q$ 将 $k$ 移到 $k+q$，保持 $a,M,\mathsf J$。在 $U_qP_AU_{-q}$ 上，$0\le q\le p$，
$$
            a\asymp A,\qquad |k|\le C+p,\qquad c_1\le b\le C_1
$$
因为 $p\le\sqrt A/R$，$M^2\asymp A$。置 $d_{A,R}=\min(1,\sqrt{A/R})$。对 $(r,h_r,P')$ 分别取 $(f,h,P_A)$ 和 $(f_+,h_+,U_pP_AU_{-p})$，有
$$
       \|P'(a^2 H_r x-c_* D_n w(h_r))\|
                \le C n^C A^{3/4}d_{A,R}+O(X_0^{-10}),
                         \qquad |c_*|=1 .                          \tag{4}
$$
常数 $c_*$ 由同一守恒和 Fourier 约定给出，两个窗相同。

确实，前稿 (4) 及下端交换先给 $P' H_r x$ 由相应的 $T_{vv}$ 真空波计算。固定 $A\ge n^8$，将 $D_n$ 的平移转移切到 $|a_{\rm tr}|\le2n$，余项可略，因此输入 $\zeta$ 合法。这里不需先对 $N$ 求导，故可直接用 $\theta(v/\ell)$，不在上端分段。按前稿的两次守恒分部，含阶跃导数的下端窗可略。$T_{yy}$ 给主项。余下只有一次或二次平移导数的 $D_n$ 作用于 $T_{yv},T_{vv}$ 波，横窗分别为 $r',r$。在
$$
        b\le n/\ell\le C n^{10}/R^2,\qquad |k-q|\le n/R
                   \quad(q=0\ \text{或}\ p)
$$
以外的波可略。区内系数上盖分别为 $C R^2\sqrt{ab}$ 和 $C R^3 b$，对 $dk\,dM\,db/b$ 的积分测度至多 $C n^C\sqrt A/R^2$。于是这两波的范数至多 $C n^C A^{3/4}$。$D_n$ 的导数仍有 $O(n^C)$ 算子界。在 $R\ge n^4$ 时，实际 $b\le n^2/R^2$。限制上述输出带，可给 $D_n$ 的转移 $b_{\rm tr}$ 加正紧截断，在 $[c_1/2,2C_1]$ 上为一。于是[前稿计数](tally.md#计数与横向窄带)给宽度 $2n/R$ 的任意横频区间上额外因子 $C n^C d_{A,R}$。小 $R$ 由 $n^C$ 支付。这就给 (4)。

下文同样将 $D_n$ 及其平移或 Lorentz 导数作用于 $a\asymp A$、宽度 $O(n/R)$ 的窄带，有共同代价 $C n^C d_{A,R}$。大 $R$ 时总是先限转移 $b_{\rm tr}$，小 $R$ 只用有界算子。沿着 $U_q$ 移动输入后仍可这样做。因为在固定 $a,M$ 下 $b$ 的变化由
$$
               b_{\rm new}\le2b_{\rm old}+q^2/a
$$
控制，$q^2/a\lesssim R^{-2}$，故大 $R$ 情形的输入 $b$ 仍至多 $C n^2/R^2$。下文先作波的群微分再截频，横频尾均由原 Fourier 窗在 $R(k-q)$ 的快降支付。

## 真空波的位移和一阶图

在上述轴的 $a,k,M$ 坐标，$w(h)$ 有各偏振系数
$$
 \begin{aligned}
     &\zeta(a/A)a\,\widehat h(k)\,Q(a,M,k),\\
     Q(a,M,k)&=m_\ell(b)
                    \frac{M^2 U+Mk V+k^2 W}{M^2+k^2},\qquad
     m_\ell(b)=b\int e^{ibv}\theta(v/\ell)dv,\qquad
     b=\frac{M^2+k^2}{2a} .
 \end{aligned}                                                     \tag{5}
$$
固定标签系数 $U,V,W$ 允许按各质量谱读取。$m_\ell$ 是 $\ell b$ 的快降函数，在正轴及零右侧各阶导数有界。特别 $Q,a\partial_a Q$ 均有 $C$ 上盖，$k$ 导数均由 $C/\sqrt{M^2+k^2}$ 控制。有限中心窗的谱积分可用 $da\,dk\,dM/a$ 上盖。

记 $\Delta w=w(h_+)-U_p w(h)$。则
$$
 \begin{aligned}
   \|\Delta w\|+\|a\partial_a\Delta w\|
                       &\le C A\sqrt P,\\
   \|\partial_k\Delta w\|&\le C A R\sqrt P .
 \end{aligned}                                                     \tag{6}
$$
第一行比较 $Q(k)$ 和 $Q(k-p)$，差的模由 $C\min(1,p/M)$ 控制，其平方对 $dM$ 的积分为 $O(p)$。$\|\widehat h\|_2=O(\sqrt R)$，故得到 $A\sqrt{pR}$。$h_+$ 的归一余项由 $P^{-d-1}$ 和 $m_\ell$ 快降控制，取 $d$ 足够大即可。$a$ 导数同理。

第二行在导数打到横窗上时与前式相同，多付 $R$。打到 $Q$ 上时不拆近似余项。用 $q=0,p$ 分别对应 $h,h_+$。两份均有
$$
        |\widehat h_r(k)|\le C_j R (1+R|k-q|)^{-j}
                                         \min(1,R^2 k^2).
$$
这是因为两份确为 $r''$，$\widehat r$ 的上盖分别为 $C_j R^3$ 和 $C_j R^3/P^2$ 乘同一衰减。故
$$
       \iint\frac{|\widehat h_r(k)|^2}{M^2+k^2}\,dM\,dk
               \le C\int\frac{|\widehat h_r(k)|^2}{|k|}\,dk
               \le C R^2 .
$$
最后在 $|k|\le1/R$ 用零点，在补集用 $1/|k|\le R$ 及二次范数。由此得第二行，未把单个无零点的移频余项放进导数图。上述估计在 $|k-q|>n/R$ 或 $b>C n/\ell$ 的尾可取任意 $n^{-j}$ 的小量，增大所需固定阶数即可。对第二份平移波，尾部 $b$ 可用前述 $b_{\rm new}$ 的上盖。

在此适配轴 $N=ia\partial_k$，$B$ 为 $\pm i a\partial_a$，另一零旋转由 $\mathsf J=bN+kB-aG$ 给出。真空标签静止自旋至多二，故 $|\mathsf J|\le2M$ 在这些波上。于所留输入带中 $|k|\le p+n/R,\ M\le C n^C\sqrt A/R$。用 (6)、$b\lesssim n^C/R^2$ 和 $a\asymp A$，得
$$
   \|N\Delta w\|\le C n^C (AR) A\sqrt P,\qquad
       \|B\Delta w\|+\|G\Delta w\|\le C n^C A\sqrt P .
$$
各生成元的域可先在正质量紧带取光滑波计算，再用 (6) 及 $M>0$ 穷尽。取 $P'=U_pP_AU_{-p}$，由作用于 $D_n$ 的一次 Lorentz 导数和作用于波的三份导数，得到
$$
    \|P'\mathsf J^i D_n\Delta w\|
                  \le C n^C (AR)^i A\sqrt P\,d_{A,R}
                                +O(X_0^{-10}),\qquad i=0,1 .       \tag{7}
$$
输出的 $b,k,a$ 分别至多 $C,C+p,C A$，$p\le\sqrt A/R$，故与上式相容。$\mathsf J$ 与 $U_p$ 强对易。

## 与有界代表的换位

还有
$$
        \|P_A(U_{-p}D_n U_p-D_n)w(h)\|
                        \le C n^C A^{1/4}P d_{A,R}+O(X_0^{-10}).
                                                                    \tag{8}
$$
确实 (5) 的纵窗衰减给 $\|w(h)\|\le C n^C A^{5/4}$，$\|Zw(h)\|\le C n^C R A^{5/4}$。后一估计对横窗求导付 $R$，对 $Q$ 求导用上一节的二阶零点。输出取 $a\asymp A$ 后，
$$
           [Z,D_n]=a^{-1}\big([N,D_n]-[a,D_n]Z\big).
$$
在 $0\le q\le p$ 对 $P_A U_{-q}D_n U_q w(h)$ 积分，输入 $U_q w(h)$ 和 $U_q Z w(h)$ 仍有前述窄带上盖。每份交换子可用相同探测器或普通有界算子，代价 $C n^C d_{A,R}$。左乘的 $a^{-1}$ 付 $C/A$，积分长度 $p=P/R$，即得 (8)。严谨地可在两端用 $a$ 的光滑紧带，$N$ 保持 $a$，故 Duhamel 式不需在低带使用 $a^{-1}$。

合并 (3)、(4)、(7)、(8)，并用 $U_p$ 保持 $a$ 与 $\mathsf J$，得到
$$
 \boxed{\begin{aligned}
    \|P_{A,T} H_{\widetilde g_R}x\|
       \le C n^C\bigg[
          &\frac{A^{-1/2}R^{-e}}{P}
            + A^{-1}\sqrt P\, d_{A,R}\min(1,AR/T)\\
          &+\big(A^{-5/4}+A^{-7/4}P\big)d_{A,R}
                    \bigg]+O(X_0^{-10}).
 \end{aligned}}                                                     \tag{9}
$$
这里 $P_{A,T}$ 也可换回 $P_A$ 并把 $\min(1,AR/T)$ 置一。具体从 (4) 的第一式中取 $P_A D_n w(h)$，换成 $P_A U_{-p}D_n U_p w(h)$，按 (7) 换成 $P_A U_{-p}D_n w(h_+)$，再用 (4) 的第二式和 (3)。所有误差除以 $a^2\asymp A^2$。只有两份真空波的差需要额外的自旋图。

## 由图恢复远横尾

先不读自旋。设 $e<1/2$ 固定，$\epsilon>0$ 任意，$\eta$ 相应取小。则 (9) 给
$$
 \|P_A H_{\widetilde g_R}x\|\le C_\epsilon(AR)^\epsilon
       \begin{cases}
         A^{-5/6}R^{-e/3}, & A\ge R,\\
         A^{-1/2}R^{-(1+e)/3}, & A<R .
       \end{cases}                                                  \tag{10}
$$
确实 $A\ge R$ 时取 $P=A^{1/3}R^{-2e/3}$，$A<R$ 时取 $P=R^{(1-2e)/3}$。两者均不小于 $(AR)^{(1-2e)/6}$，故可保证 $P\ge n$。当 $A<R$ 且 $P>\sqrt A$，直接用前稿 (2) 的无自旋版本 $C_\epsilon(AR)^\epsilon A^{-1/4}R^{-1/2}$。无自旋版本可用该稿 (7) 及计数段在 $P_A$ 上原证，此时 $n=(2AR)^\eta$。因 $A^{1/4}<R^{(1-2e)/6}$，所得不大于目标。$A<n^8$ 情形除有界 $AR$ 外也落在此分支，取 $\eta<(1-2e)/30$ 即可。在 $P\le\sqrt A$ 时，(9) 末行不超过第二项。此处常数中 $n^C$ 的次数固定，因为 (3) 的大长度尾、横窗余项、换位和探测器只在可略误差中用加高的半范数阶数。

按 (2) 剥去外变量，乘上 $\sqrt A$，对二幂 $A$ 求和。高带 $A\ge R$ 从 $A=R$ 起有几何衰减，低带至多损失对数。于是对每个 $e'<(1+e)/3$，
$$
           \|D\mu(g_R) J_X f_\omega\|
                         \le C R^{-e'}\|\omega\|_{C^m}.             \tag{11}
$$
这里先在 $L^2(dt)$ 取得 $\widetilde g_R$ 的结论。$\widetilde g_R-g_R$ 的普通上盖和一阶导数上盖均为任意幂小，按内部速度等式的图估计即可还原 $g_R$。正质量之外无额外项，用 07 [完整零质量排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)以及磁奇性。转到指定切线时用[单磁预解窗 (7)–(8)](magnetic.md#剥去外变量)的 $\omega_t(c)=\omega(e^{-2t}c)$，并把半径 $R$ 换成 $e^{-t}R$。先按 $t$ 对参数和单位横窗作 Fourier 展开，二者各取足够阶导数后系数绝对可和。上述各界均只用共同紧支和固定阶横窗半范数，关于横窗齐次，故允许这样的中心乘子。按 $M_t\mapsto e^t M,\ x'_t\mapsto e^{-t}x'$ 换单位，得 (11)。半径在相邻两幂之间时同样以单位横窗的有界伸缩族处理。

现在消去矩条件。对每个 $e''<e'$、整数 $l\ge0$ 有
$$
        \|D\mu(g_R)\partial_z^l U_z\|\le C R^{-e''}.                \tag{12}
$$
使用[单磁预解窗中的补偿参数](magnetic.md#消去参数平均和矩条件)。对 $\partial_z^l(R_z-f_{\Theta_z})$ 取宽度 $R^{-\nu}$ 的高阶近似恒等，(11) 至多多付 $R^{\nu(m+1+l)}$，$\nu>0$ 取小。误差在 $D$ 图中多付 $O(R^2)$，因为 $\|\mu(g_R)v\|_{\operatorname{Dom}D}\le C R^2\|Dv\|$。这条界可由内部速度 (2) 对 $e^{it\mu(g_R/R^2)}$ 的估计再作光滑函数演算。$U_z$ 在 $D$ 图中任意阶可微，故取足够高阶的零矩即可。对 $\Theta_z$ 补偿项的相邻差，在 $B=2^j$ 处改用 $\sigma_{-\log B}X$。原半径换成 $BR$，外部倍率至多 $C B^{-3-2l+\delta_+}$，其中 $\mu(g_R)$ 的长度倍率 $B^{-2}$ 与抛物线相同，$D$ 只多付 $B$。由 (11) 绝对可和。尾的底空间极限给回原波，闭性给 (12)。

最后由 $\mathcal P(e)$ 推出 $\mathcal P(e'')$。取固定实 $g$ 支于 $c<|x'|<C$，在 $1\le|x'|\le2$ 满足 $|g'|\ge1$。记 $\Gamma(g_R)=\mu(|g_R'|^2)-\mu(g_R')^2$。共同概率谱上
$$
            \Gamma(g_R)\ge
               (1-\mu(\mathbf1_{\{|x'|>cR\}}))\,\mu(|g_R'|^2).
$$
在 $\Lambda\le cR/\sqrt2$ 有 $\mu(\mathbf1_{\{|x'|>cR\}})\le1/2$，其余用 $\|\Lambda^j U_z\|$ 的高次上盖。由[单磁质量图等式 (2)](../front/variance.md#磁波的质量图恒等式)和 (12)，
$$
    R^2\langle U_z,\mu(\mathbf1_{\{R\le |x'|\le2R\}})U_z\rangle
       \le 2\langle U_z,\Gamma(g_R)U_z\rangle+O(R^{-10})
       =2\|(M^2+z)^{1/2}\mu(g_R)U_z\|^2+O(R^{-10})
       \le C R^{-2e''}.
$$
二幂求和得 $\mathcal P(e'')$。从 $e=0$ 作有限次迭代，可到达任意 $e''<1/2$。对 $\partial_z^l U_z$ 的位置尾，直接在 $\mu(\mathbf1_{\{|x'|>R\}})^{1/2}$ 后对 $z$ 施以同样的高阶近似恒等或有限差分。底空间各阶导数有界，近似宽度可用 $R^{-\nu}$ 且 $\nu$ 任意小，故任意略低指数仍成立。这给 (1) 第二行。按 06 远横位置尾稿的换元，$V_{p,k}$ 对应单位参数预解式的固定阶导数，倍率平方为 $n_p$，半径换成 $pR$，即得所述的 $\gamma'<3$。

## 全谱自旋

由刚得的 $\mathcal P(e)$，在 (9) 中可取 $e$ 任意接近 $1/2$。于是对每个 $\epsilon>0$ 有
$$
    \|P_{A,T}H_{\widetilde g_R}x\|
             \le C_\epsilon(ART)^\epsilon
                         \min\big((AR)^{-1/2},T^{-1/2}\big).
                                                                    \tag{13}
$$
当 $T\le AR$ 用 (10)，因为在 $A\ge R$ 时 $A^{-5/6}R^{-1/6}\le(AR)^{-1/2}$。当 $T\ge AR\sqrt A$，前稿 (2) 直接给出。确实
$$
         A^{-3/4}d_{A,R}
                    \le (AR)^{-1/2} A^{1/4},
$$
再乘 $AR/T$ 即够。$A<n^8$ 时 $A^{1/4}\le n^2$，也由同一界直接处理。

剩下 $AR<T<AR\sqrt A$，$A\ge n^8$。写 $L=\sqrt{T/(AR)}$，取 $P=\max(n,L)\le A^{1/4}$。在 (9) 第一项即得 $(AR)^{-1/2}L^{-1}$ 乘 $R^{1/2-e}$。第二项用
$$
            A^{-1} d_{A,R}\le(AR)^{-1/2},
                     \qquad \sqrt P\,L^{-2}\le\sqrt n/L .
$$
最后两项也满足目标，因为 $L\le A^{1/4}$。先选 $1/2-e$ 和 $\eta$ 足够小便得 (13)。这一步只对差波使用一次导数。若单独对两份移频波各自使用相同的导数界，将损失 $A$ 的正幂。

仍按 (2) 剥离外变量。对 $R$ 求和用 $R\le T/A$ 上的 $T^{-1/2}$ 和其余的 $(AR)^{-1/2}$，至多多付 $1+\log(2T)$。底空间求和给回 $\kappa$，见[对楔磁窗参数恢复](aperture.md#参数恢复)。对 $A,T$ 乘 $T^s$ 后再求和，在 $A\le T$ 和 $A>T$ 两段均由 $s<1/2$ 和充分小的 $\epsilon$ 保证收敛。由此得到 (1) 首行对 $f_\omega$ 的有限中心窗版本。按[对楔磁窗 (11)](aperture.md#参数恢复)的参数补偿、底空间高阶近似和幂次插值，再用[有界磁点稿末节](tally.md#合并壳界)的补偿相邻差估计，得指定 $X$ 的 (1) 首行。

本页给出的幂均有严格余量。没有由 $s<1/2$ 的全部图断言临界平方和有限，也没有使用正压力的符号。
