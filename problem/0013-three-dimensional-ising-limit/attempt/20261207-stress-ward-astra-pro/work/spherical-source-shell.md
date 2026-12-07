# 两磁端放置在完整球壳上的系数与格上绝对误差

以真实上磁端为球心，记 $s=y-X$，取 $A=A_{a,b}(L)=\{aL<|s|_2\le bL\}$，$0<a<b$ 固定。锚点 $X$ 仍取原体项；要求 $bL/R$ 小于上窗至物理切口及位移恒一域边界的缓冲。沿用[原磁窗、四次及六次分拆](moving-source-line.md)的 $RA_R^{-2}$ 约定。每个基本分裂有两个放置
\[
  H(s)L_B(z-X),\qquad L_B(s)H(z-X).
\]
$H$ 是固定面的普通奇槽磁腿，$L_B$ 是含 $d=\sigma_{-q}-\sigma_q$ 的磁腿，$|B|=0,2,4$。下文 $S_{\rm far},S_{\rm near}$ 按差腿接到的端点命名。“近”与“远”都保留两枚原光滑磁窗。

## 预置介观尺度的有限矩公式

对任意 $A\subset\{|s|_2\le bL\}$ 关于 $s_q\mapsto -s_q$ 对称，记
\[
 M_\alpha(F)=\sum_{s\in A}s^\alpha F(s),\qquad
 J_{\alpha,R}(F)=A_R^{-2}\sum_{X,z}(\partial^\alpha g)(X/R) f(z/R) F(z-X).
\]
对固定正整数 $m$ 和 $1\le L\le cR$，两种放置分别满足
\[
 \begin{split}
 S_{\rm far}&=\sum_{|\alpha|\le m}
      {M_\alpha(H)\,R J_{\alpha,R}(L_B)\over \alpha!R^{|\alpha|}}
          + O_m\big(\chi_{\lceil bL\rceil+c_1}(L/R)^{m+1}\big),\\
 S_{\rm near}&=\sum_{\substack{|\alpha|\le m\\\alpha_q\ {\rm odd}}}
      {M_\alpha(L_B)\,R J_{\alpha,R}(H)\over \alpha!R^{|\alpha|}}
          + O_m\big(\chi_{\lceil bL\rceil+c_1}(L/R)^m\big).
 \end{split}                                                     \tag{1}
\]
常数可依赖磁窗、槽组、$m,b$，不依赖内半径及集合内的格点数。沿两个二点分支，对预置 $0<\eta<1$ 及全部 $L\le R^{1-\eta}$，取 $m>2(1-\eta)/\eta$ 即给每个读数绝对 $o(1)$。有限磁矩与远磁窗都以原格读数保留。这将[绝对精度的低阶立方环公式](source-annulus-split.md)推广到任意固定次幂的介观尺度及全部六次分裂。

证明时以 $X,z,s$ 为变量，惟一混合权是 $g((X+s)/R)$。在第一式直接 Taylor 展开；$\sum_{s\in A}|H(s)|\le C\chi_{\lceil bL\rceil+c_1}$。在远窗 $R|L_B|\le CR|D|$，$D(v)=G(v+q)-G(v-q)$，按原正包络的磁权有一致有界的质量；可把中心差移到光滑包络，宏观缓冲保持符号。在第二式，先将 $g((X+s)/R)$ 与纵坐标反射后之差除二。由于 $L_B$ 纵向奇，此步为等式。该差等于 $s_q/R$ 乘沿两点之间线段的 $\partial_qg$ 平均。将该导数按 $s/R$ 展开至 $m-1$ 阶，余项由 $C_m |s_q|(L/R)^m/R$ 乘固定紧支包络控制。逐纵线单调性及分部和给 $\sum_{s\in A}|s_q L_B(s)|\le C\chi_{\lceil bL\rceil+c_1}$。远窗 $H$ 与任一包络照普通磁腿估计。还原 Taylor 多项式正给第二行的奇次纵坐标矩。最后用红外界 $\chi_n\le C(n+1)^2$。

## 正 Coulomb 分支的球壳系数

记 $A_c=\lim_{|v|\to\infty}|v|_2G(v)>0$，$\lambda_H=\lim H(v)/G(v)$，$\ell_B=b(O_B)/b(d)$ 为[原格整层偶极系数](odd-layer-amplitude.md)。在原带电磁窗尺度，若 $L\to\infty$、$L/R\to0$，有
\[
  \begin{pmatrix}S_{\rm near}\\ S_{\rm far}\\ S_{\rm near}+S_{\rm far}\end{pmatrix}
  ={4\pi\over3} A_c\lambda_H\ell_B (b^2-a^2)L^2\mathcal C_R
       \begin{pmatrix}-1\\3\\2\end{pmatrix}
   +o(L^2).                                                       \tag{2}
\]
这个系数也适用于固定 $L/R\to\rho>0$ 且 $b\rho$ 严格小于前述缓冲。因而 (2) 覆盖 $L/R$ 在缓冲内任意摆动的序列，可对比尺比值取聚点。原十组三槽四次权的总和用 $\sum_P b_P(\lambda_P+\sum_{i\in P}\ell_{P\setminus\{i\}})$ 替代 $\lambda_H\ell_B$。六次的三个分裂依次用 $b_I\lambda_I$、$b_I\sum_{|B|=2}\lambda_{I\setminus B}\ell_B$、$b_I\sum_i\ell_{I\setminus\{i\}}$。依[原系数的严格界](mesoscopic-bulk-coefficient.md)及[四槽差腿的下界](longitudinal-slab-cancellation.md)，四次净分裂为负，六次三个净分裂分别为正。每一族的近端差腿在主阶抵消远端差腿的三分之一。

介观情形只需 (1) 在远差腿保留常数、近差腿保留 $q$ 分量，两者的绝对余差都是 $O(L^3/R)=o(L^2)$。有
\[
 \begin{split}
 M_0(H)/L^2&\to 2\pi A_c\lambda_H(b^2-a^2),\qquad
 R J_{0,R}(L_B)=2\ell_B\mathcal C_R+o(1),\\
 M_{e_q}(L_B)/L^2&\to -(4\pi/3) A_c\ell_B(b^2-a^2),\qquad
 J_{e_q,R}(H)=\lambda_H\mathcal C_R+o(1).
 \end{split}
\]
第二个局部矩为 $s_q$ 与 $2 A_c\ell_B\partial_q |s|^{-1}$ 在环上的积分；球面上 $\int n_q^2\,d\omega=4\pi/3$。分布收敛可检测整环：环与零有间隔，原梯度上界给一致有界密度，内外球面的测度为零。该论证未将未知收敛速度乘进 (1) 的绝对误差。

宏观情形令 $V=(z-y)/R$，$u=s/R$，$K(v)=c_*/|v|$，其中 $\delta_R c_*\to A_c, \delta_R=\chi_R/R^2$。按 $\chi_R$ 除过的两种分裂对应 $2\lambda_H\ell_B$ 乘
\[
       \partial_q K(u)K(V+u),\qquad K(u)\partial_q K(V+u)
\]
与原磁窗及球环的积分。一个简便的弱极限证明是先用 $s,v=z-X,X$ 为变量。权 $R^{-3}\sum_X g((X+s)/R)f((X+v)/R)$ 连同其固定阶光滑插值导数在紧集一致收敛到两窗的平移卷积。两腿是独立变量上的两份格测度；缓冲区中它们的归一化总变差有界，故可用有限个乘积测试一致近似这份卷积。内外球面用同一梯度及磁上界截断。由此无需在经过 $q$ 轴的球冠上作逐点极限。

记 $D_V=\partial_q K(V)$。对 $r\le b\rho<|V|$，球内 $K(V+u)$ 调和，其球面平均为 $K(V)$。其梯度也服从球平均。另由散度定理和球内平均，
\[
 \int_{S^2} n_q K(V+rn)\,d\omega=(4\pi/3)rD_V .
\]
故两种放置在径向厚度 $dr$ 内的积分分别为 $-(4\pi/3)c_* r D_V\,dr$ 及 $4\pi c_*r D_V\,dr$。再乘 $2\lambda_H\ell_B$、积过半径与原两窗，并用 $\int g(Y)f(Z)\partial_qK(Z-Y)dYdZ=\mathcal C_R+o(1)$，即为 (2)。两个极限沿用[原仓二点输入与单位](fixed-shift-spectrum.md)。

## 全连通项的误差

记 $D_{4,A},D_{6,A}$ 为原四、六次分别加回各自全部分裂后的完整读数。每族在 $A$ 内各以单点条件代数写为双线性散度。球环无磁端，离散散度和只留两层球边界。每一坐标线与球的交为一个格段，因此边界至多 $C_{a,b}L^2$ 枚有界程面元。扣去真空后，每个面元的两源协方差由[有界程比较与近根避让率](fixed-root-cancellation.md)控制；近、远腿分别至多 $C/L,Ca_R$，$a_R=\chi_R/R^3$，距两根均至少 $c_{a,b}L$。恢复 $R/A_R^2$ 磁权得到
\[
             |D_{4,A}|+|D_{6,A}|\le C_{a,b}\min\{\chi_{\lceil bL\rceil+c_1},\ R L\,\epsilon(\lfloor c_{a,b}L\rfloor)\}.      \tag{3}
\]
第一项沿过 $y$ 的纵向镜把球边界算符奇投影。每个边界磁矩由远磁腿的镜差乘环心处的普通磁腿上盖；对远磁窗分部求和，格上镜差的原函数只留 $O(L)$ 枚普通磁腿。每层 $O(L^2)$ 个面元，另一条腿为 $O(\chi_{\lceil bL\rceil+c_1}/L^3)$，即得第一项。[环心反射和原函数 (3)–(4)](source-annulus-flux.md) 的推导只用反射对称、半径与面元数，适用于两层球界面及两套双线性散度系数。特别是每个固定缓冲内的宏观整球壳，及满足 $(R/L)\epsilon(c_{a,b}L)\to0$ 的介观整球壳，六点全连通补回 (2) 的原四次净分裂，八点全连通补回三类原六次净分裂，误差 $o(L^2)$。在任意预置 $L\le R^{1-\eta}$ 上，(1) 把每一原分裂确定到绝对 $o(1)$；(3) 对完整读数给出球磁质量界及避让率界中较小的一个。这两种精度之间仍缺带符号的球面通量估计，完整半空间还包含球外的体项。

## 弱分支也能定号的五槽分裂

裸差腿 $L_\varnothing=D$ 的基本分裂在两个分支上均有更直接的实空间表达。取球环 $A=B_L\setminus B_k$，$B_j=\{|s|_2\le j\}$，$k=\lfloor\nu L\rfloor$，固定 $0<\nu<1$。以 $\chi_j^\circ=\sum_{s\in B_j}G(s)$ 表示球内磁质量。对任意 $L\to\infty,\ L=o(R)$ 及原带电尺度 $R$，
$$
 S(H,D)=\lambda_H\mathcal C_R[P(L)-P(k)]+o(\chi_L^\circ),\qquad
 P(j)=2\chi_j^\circ+\sum_{s\in B_j}s_qD(s).                       \tag{4}
$$
在 (1) 中对裸远差腿将格差移到上窗，$RJ_{0,R}(D)=2\mathcal C_R+o(1)$。由单源局部极限 $H/G\to\lambda_H$，近普通磁矩可换为 $\lambda_H\sum_A G+o(\chi_L^\circ)$，远普通磁读数 $J_{e_q,R}(H)=\lambda_H\mathcal C_R+o(1)$。余下带纵向权的差矩绝对值至多 $C\chi_L^\circ$。上述误差界中的立方磁质量可和球内质量互换，因球内包含固定比尺的立方体且磁盒满足固定倍数上界。这里两枚远源及其原测试可一直固定。

球的每条纵列都是 $-N_p\le n\le N_p$，$p\perp q$。其中 $N_p=\lfloor\sqrt{j^2-|p|_2^2}\rfloor$。列内相消给出
$$
 P(j)=2\sum_{|p|_2\le j}\big[(N_p+1)G(p+N_pq)+N_pG(p+(N_p+1)q)\big] .
$$
特别是 $0\le P(j)\le2\chi_j^\circ$，上界来自 $s_qD(s)\le0$。此外 $P(j)\ge c j(\chi_j^\circ-\chi_{j-1}^\circ)$。确实，在一格厚球壳中，由立方对称性，$|s_q|\ge |s|_2/\sqrt3$ 所占磁质量至少是整壳的三分之一。此帽中格点至所在列的最近外端至多固定格数，因为 $N_p-|s_q|\le (j^2-|s|_2^2)/(N_p+|s_q|)\le C$。每个外端只接收有界多个点，$N_p+1\ge c j$，各有界步磁腿由 GKS 下界做双向比较。将它们放入上面的正边界和即得估计。

固定 $1<d<4/3$，取 $\chi_L^\circ/L^d$ 的严格新高点。临界下界 $\chi_L^\circ\gtrsim L^{4/3}$ 保证可取无穷多个这样的 $L$。记录条件给
$\chi_L^\circ-\chi_{L-1}^\circ\ge [1-(1-1/L)^d]\chi_L^\circ$，并有 $\chi_k^\circ\le\nu^d\chi_L^\circ$。取 $\nu$ 充分小，便在这些完整球壳上得到
$$
                 c\chi_L^\circ\le P(L)-P(k)\le 2\chi_L^\circ.        \tag{5}
$$
这些近尺度和带电的远尺度可独立选择，只须 $L=o(R)$。按原系数，六次将裸差腿与五槽普通腿配对的整类分裂严格为 $+\Theta(\chi_L^\circ)$；四次将裸差腿与三槽普通腿配对的十组之和严格为 $-\Theta(\chi_L^\circ)$。两项都包含磁端互换后的放置，符号来自 $b_I\lambda_I>0$ 与 $\sum_P b_P\lambda_P<0$。式 (4)–(5) 在零 Coulomb 留数分支也成立；该分支含二槽、四槽差腿的其余分裂尚无 (2) 的固定比例。
