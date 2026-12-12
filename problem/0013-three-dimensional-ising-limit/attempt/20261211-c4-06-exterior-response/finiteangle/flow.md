# 盘模对数的高角带与逐格耗散

Lacia，ising-max-06，2026-12-12 UTC。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态，取任一实际磁切线 $X$，$K=K_X$ 为单位距归一二点。$R\to\infty$ 全程在**同一条**切线内，不取伸缩平均。采用增广网、外正则盘和本端[角矩阵 (1)][angle]。本页给出模对数对应于 12 [四分之一模幂逐格定值 (1)][cell]的结论。两种读数在有限盘上不同。新的推导还将 Poisson 积分中的正平方按实模时间和角阶同时取极限。

## 结论

零时盘中心 $(R,0)$，半径 $R$，切楔 $W=\{x>|t|\}$。盘的模生成元 $K_{D_R}=-\log\Delta_{D_R}/(2\pi)$。令 $\Psi$ 为前管磁点真空波，$H$ 为时间能量，$m\ge0$。记
$$
 \begin{gathered}
   v_m=\frac{(iR)^m}{m!}(p_x+i p_y)^m\Psi(iR,R,0),\qquad
   G_m(R)=\|v_m\|^2=[z^m]K(2R\sqrt{1-z}),\\
   d_m(R)=\langle v_m,K_{D_R}v_m\rangle,\qquad
   L_m(R)=-\frac R2\partial_R\log G_m(R),\\
   k(y)=\frac{\cosh y}{\pi\sinh^2 y},\qquad
   B_m(R)=L_m(R)-\frac12\int_{\mathbb R}
            k(y)\log\frac{G_m(R\operatorname{sech}y)}{G_m(R)}\,dy,\\
   T_m(R)=d_m(R)-B_m(R)G_m(R).
 \end{gathered}
$$
这里 $B_m$ 是模对数的边界导数修正，区别于 12 的几何均值。$T_0(1)/G_0(1)$ 即 02 [圆心轨道 (1)][orbit]右边的外正则盘版本。其余角阶也有
$$
                         T_m(R)\ge0.                               \tag{1}
$$
使用 12 [纤维稿 (1)–(3)][fiber]的
$$
 \begin{gathered}
   u_s=J[e^{-M^2/(4s)}],\quad g(s)=\|u_s\|^2,\quad
   l(s)=s(\log g)'(s),\quad
   q(s)=2s\|\Lambda u_s\|^2/g(s),\\
   j(s)=\frac1\pi\int_{\mathbb R}
         \log\frac{g(s(1+t^2))}{g(s)}\frac{dt}{t^2},
       \qquad \mathcal R_X(s)=j(s)-l(s)-q(s),\\
   D(u)=\frac{\sqrt\pi}{\sqrt u}\,g(u/2),\qquad u_m=m/R^2 .
 \end{gathered}
$$
这里 $J$ 为磁质量嵌入，$M$ 为正质量，$\Lambda^2=\kappa$ 为真长度平方。对每个 $0<c<d<\infty$，
$$
 \boxed{\begin{aligned}
 \lim_{R\to\infty}\sum_{cR^2\le m\le dR^2}
    \left|d_m(R)-\frac{D(u_m)}{2R^2}
                          (l(u_m/2)-q(u_m/2))\right|&=0,\\
 \lim_{R\to\infty}\sum_{cR^2\le m\le dR^2}
    \left|T_m(R)-\frac{D(u_m)}{2R^2}\mathcal R_X(u_m/2)\right|&=0 .
 \end{aligned}}                                                      \tag{2}
$$
保留相应滑动幂、光面剖面、双截锥交、条带投影收敛及纤维判据等候选上游。**第二行**在非固定切线上给严格正的密度，第一行没有作这一断言。特别，若 $X$ 没有整场尺度律，则对任一上述角带有一个 $\epsilon_{X,c,d}>0$，带内除了 $o(R^2)$ 个角阶外，
$$
                       T_m(R)\ge \epsilon_{X,c,d}\,G_m(R).          \tag{3}
$$
没有排除稀疏例外，也不允许让 $X$ 随 $R$ 变化。反向，若每条实际切线各有一个这样的角带、沿某列 $R$ 有正比例角阶的 $T_m/G_m$ 一致趋零，就由 (3) 得到所有实际切线各有尺度律，再按 [07 排慢漂移][drift]及其上游得完整 C。这里的实际小量尚缺，亦不从某**一条**切线的等号作全律选择。

## 全部角阶上的正平方

记 $z(y)=\tanh(y/2+i\pi/4)$，$\alpha(y)=(1+i\sinh y)^{-1}$，则 $1-z(y)^2=2\alpha(y)$。写
$$
 \begin{aligned}
     V_R^\pm(y,r)&=\Psi\big(Rz(y),R(1-r\alpha(y)),
                                   \mp i Rr\alpha(y)\big)
                  =\sum_{m\ge0}r^m V_m^\pm(y),\\
     W_m^+(y)&=e^{-iyK_{D_R}}V_m^+(y),\qquad
     W_m^-(y)=\mathcal J_D e^{-iyK_{D_R}}V_m^-(y).
 \end{aligned}
$$
$y$ 实，$|r|<1$，$\mathcal J_D$ 为盘的模共轭。$V_m^+(0)=v_m$。按 12 [谐导数 (2)][spin]的双圆盘延拓，$W_m^+,W_m^-$ 恰为同一全纯函数在 $y,y-i\pi$ 的两边值，两者范数平方均为 $G_m(R\operatorname{sech}y)$。这里相反角的 $V_m^-$ 先取系数再用反酉，两边最终都是正角 $m$。该论证用小面窗从盘内取得实性，故对外正则盘同样适用。盘心整体平移不影响公式。

令 $\omega_{m,R}$ 是条带 $-\pi<\Im y<0$ 两边对数模均为
$$
           \frac12\log\frac{G_m(R\operatorname{sech}y)}{G_m(R)}
$$
的外函数，取 Poisson 延拓并使中点为正，故 $\omega_{m,R}(0)=1$。按 02 [轨道 (3)–(5)][orbit]的 Poisson 边界导数，
$$
   -i\omega_{m,R}'(0)=L_m(R)-B_m(R).
$$
两边值各除以同侧的 $\omega_{m,R}$ 后记为 $Z_m^\pm(y)$，两侧范数均为 $\sqrt{G_m(R)}$，上边零点为 $v_m$。这个条带函数范数也以该常数为上界，见谐导数稿中除去外函数后的最大模步骤。$\omega_{m,R}$ 在下边的值为上边的共轭。

写 $k_\pm(y)=1/(2\pi(\cosh y\mp1))$，所以 $k_++k_-=k$。有
$$
     T_m(R)=\frac12\int_{\mathbb R}
              \sum_{\pm} k_\pm(y)\,\|Z_m^\pm(y)-v_m\|^2dy .         \tag{4}
$$
为核准导数，$V_m^+(y)$ 相对 $v_m$ 的因子为
$\alpha(y)^m e^{iR(z(y)-i)H}$。所以 $-i\partial_y$ 在零点给 $RH-m$。按[角矩阵 (1)][angle]，
$\langle v_m,(RH-m)v_m\rangle=L_m(R)G_m(R)$。再计入模酉和外函数，得
$-i\langle v_m,\partial_y Z_m^+(0)\rangle=-T_m(R)$。真实盘模域由同一角矩阵稿保证。对 $\Re\langle v_m,Z_m\rangle$ 用 Poisson 核向上边取法向导数，正是 (4)。具体在 $-i\epsilon$ 处用核
$\sin\epsilon/(2\pi(\cosh y\mp\cos\epsilon))$，差商的上边零点由 $O_m(y^2)$ 支付，参见 02 轨道稿。边界切向导数亦可先配 $v_m$，在下半小邻域由真实模谱尾和 $V_m$ 的普通解析性直接求得。此处不要求尾界对 $m$ 一致。

## 仅含二点的一列

按 12 [角谱测度 (2)][packet]，
$$
    G_m(R)=\frac{\sqrt\pi}{R}
       \frac{\Gamma(m+1/2)}{\Gamma(m+1)}
          \mathbb E\,g\big(N_m/(2R^2)\big),\qquad
      N_m\sim\mathrm{Gamma}(m+1/2,1).                              \tag{5}
$$
Gamma 第二参数为率。令 $s=u/2$，当 $u_m\to u>0$，有
$$
 \begin{aligned}
    R^2G_m(R)&\to D(u),\qquad L_m(R)\to1/2+l(s),\\
    B_m(R)&\to l(s)-j(s)/2,\\
    \omega_{m,R}(y)&\to
       \alpha(y)^{-1/2}\,\frac{o_s(\sinh y)}{\sqrt{g(s)}} .         \tag{6}
 \end{aligned}
$$
末行是上边值，平方根在零点取正。这里 $o_s(t)$ 是 12 纤维稿的下半面外函数，边界模平方 $g(s(1+t^2))$。

说明一致性。由[纤维稿 (3)][fiber]的滑动幂及 $g$ 的固定阶对数导数上盖，(5) 可在 $R\partial_R$ 下求任意固定次导数并得到相同的 Gamma 集中极限。故 $L_m$ 及固定阶对数导数有全局共同上盖，$B_m$ 的积分中对数比在零点为 $O(y^2)$，远端为 $O(|y|)$。极限对数比为
$\log\cosh y+\log(g(s\cosh^2 y)/g(s))$。用
$\int k(y)\log\cosh y\,dy=1$ 和 $t=\sinh y$ 得次行。末行右端的对数模恰为极限边值的一半，因 $\sinh$ 将带内映入下半面且另一边为 $-\sinh y$。该式在中点取正值，对数模至多线性增长，故由 Poisson 唯一性确定。外函数在实紧段的收敛还可把边值先按固定小宽度解析延拓再反射。具体地，$g$ 的 Laplace 公式在每个正实 $s$ 的共同相对小圆盘给 $|g(z)-g(s)|\le C|z/s-1|g(s)$，因为可付 $g(2s)$。对 (5) 同样成立。因此对数边值在任一实紧段有共同复邻域，内点调和延拓由 Poisson 支配收敛，减去局部解析边值的实部后作奇反射，连同一阶导数在紧段收敛。调和共轭按中点归一用积分恢复。上述各结论在 $u_m$ 正紧段一致。

另由 (5) 和滑动幂，$R\ge1$ 时
$$
    G_m(R)\le C R^{-2}\left(v^{-1/2+\delta_-}
                           +v^{-1/2+\delta_+}\right),
       \qquad v=(1+m)/R^2,\quad0<\delta_-\le\delta_+<1/4.          \tag{7}
$$
特别用任何固定正率的指数权时，(6) 前两行能在全带求和。

## 大推进后的模差，指定输入的等号

沿 $y$ 做推进 $L_R$，使 $U=t-y$ 除以 $R$，$V=t+y$ 乘以 $R$。下文 $\Psi(U,V,x)$ 的光坐标写作 $\Psi_{\rm lc}$。令
$$
   U_R(z)=L_R e^{-izK_W}e^{iz K_{D_R}}L_R^*,
       \qquad
   \mathfrak q_R(h)=\mathfrak q_{W,D_R}(L_R^*h)
$$
按 12 [模差 (1)][difference]取扩展正型。由[闭带归一化 (2)][boundary]，
$$
       U_R(z)\longrightarrow
           \Theta(z)=e^{i(e^{-z}-e^z)Q_y/4}
$$
在闭带局部强收敛，伴随也收敛。这里 $Q_y$ 为正 $y$ 向二次光荷。由 12 [模差 (2)][difference]已知 $\mathfrak q_R$ 的弱列下盖和恢复列。对任意收敛到管内点的点列 $Z_R^*\to Z^*$（星号是指定点标签），可直接取指定输入，
$$
       \boxed{\qquad
          \mathfrak q_R(\Psi(Z_R^*))\longrightarrow
                     \tfrac12\|Q_y^{1/2}\Psi(Z^*)\|^2 .
           \qquad}                                                 \tag{8}
$$
有限组此类点的任意固定线性组合也成立。

确实，沿用 12 [插值 (2)–(4)][lift]的 $2\times2$ 复时空对称矩阵坐标和两个正矩阵 $D_\pm$。取
$$
 \begin{aligned}
    W_R(z)&=-(Z_R^*)^{-1}+(e^{-z}-1)D_+-(e^z-1)D_-,\\
    F_R(z)&=e^{-z^2}\Psi(-W_R(z)^{-1}),\qquad F_R(0)=\Psi(Z_R^*).
 \end{aligned}
$$
在 $z=s-i\theta$，$0\le\theta\le\pi$，虚部为
$\Im(-(Z_R^*)^{-1})+\sin\theta(e^{-s}D_++e^s D_-)$。第一项在所有充分大 $R$ 一致严格正。因而可按插值稿分别提出两份单侧内乘子，$F_R$ 在两份 Hardy 像的交中，恰属于 $U_R\mathscr H$。在两边有共同上盖 $C e^{-s^2+C|s|}$，在零点邻域有共同的一阶导数上盖。两边强趋于把 $D_\pm$ 换为 $E_{11}/4$、$Z_R^*$ 换为 $Z^*$ 的 $F$，后者在 $\Theta\mathscr H$。

令 $P_R,P$ 投到 $U_R\mathscr H,\Theta\mathscr H$，有 $P_R\to P$ 强。由 12 [模差 (3)–(5)][difference]，边界评价核为 $k_0$ 时
$$
  \mathfrak q_R(h_R)=2\pi\|(1-P_R)[k_0(h_R-F_R)]\|^2,\qquad
                        h_R=F_R(0).
$$
括号在 Hardy 范数中强收敛，核在零点的单极点由一阶上盖消去，远端有指数衰减。极限代入同一公式正给 (8)。有限组合直接相加。这个构造需有管内余量，不声称任意 $Q_y^{1/2}$ 型域向量都无需恢复列。

## 所有实模时间的总质量

固定 $t>0$，取 $r=1-t/R^2\in(0,1)$，$R$ 充分大。令 $v_R=V_R^+(0,r)=\sum_{m\ge0}r^m v_m$。由[角矩阵 (1)][angle]，$\langle v_m,RH v_m\rangle=(m+1)G_{m+1}$，最后这个简化来自对 $K(2R\sqrt{1-z})$ 微分。故
$$
 \begin{aligned}
   \sum_{m\ge0}r^{2m}d_m(R)
      &=(1-r)\sum_{m\ge0}r^{2m}(m+1)G_{m+1}(R)
                          -\mathfrak q_R(L_R v_R),\\
   (1-r)\sum_{m\ge0}r^{2m}(m+1)G_{m+1}(R)
      &=-\frac{R\sqrt{1-r^2}}{1+r}K'(2R\sqrt{1-r^2}) .
 \end{aligned}                                                       \tag{9}
$$
级数可先截有限阶。由 (1)、$B_m$ 一致有界和角矩阵对角非负，
$-C G_m\le d_m\le(m+1)G_{m+1}$。于是
$\sum_m r^m\sqrt{\mathfrak q_{W,D_R}(v_m)}<\infty$，按闭型收敛即可。这里没有以不同角的逐项模域上界代替统一上界。

有
$$
       L_R v_R=\Psi_{\rm lc}\big(i(1+r),it,t/R\big)
           \longrightarrow \eta=\Psi_{\rm lc}(2i,it,0).
$$
按 (8)，(9) 右侧极限为
$$
           -\frac{\sqrt{2t}}2K'(2\sqrt{2t})
                         -\frac12\|Q_y^{1/2}\eta\|^2 .
$$
在光坐标相位 $aU+bV-k_x x$，$4ab=M^2+k_x^2$，$\eta$ 的谱波为 $e^{-2a-bt}$。第一项正是 $2\langle\eta,a\eta\rangle$，对 $\|\Psi_{\rm lc}(iD,it,0)\|^2=K(2\sqrt{Dt})$ 在 $D=2$ 求导即得。按 t16w [单条线段的参考型][single]，
$$
    4\langle\eta,a\eta\rangle
       =\int db\,dk_x\,d\rho_X(M)
                   (|\partial_{k_x} e^{-2a-bt}|^2
                                +|\partial_M e^{-2a-bt}|^2).
$$
真实 $Q_y$ 保持相同的横导数项，在第二项用 $\Lambda$ 的平方型。$b$ 处的质量波为 $u_{b/2}$，且 $\int |\partial_M e^{-M^2/(4s)}|^2 d\rho_X=l(s)g(s)/(2s)$。故
$$
 \begin{aligned}
   \lim_R\sum_{m\ge0}r^{2m}d_m(R)
       &=\frac12\int_0^\infty e^{-2tu}
                       D(u)\big(l(u/2)-q(u/2)\big)\,du,\\
   \lim_R\sum_{m\ge0}r^{2m}T_m(R)
       &=\frac12\int_0^\infty e^{-2tu}D(u)\mathcal R_X(u/2)\,du .
 \end{aligned}                                                       \tag{10}
$$
第二式用 (6)–(7)。其中 $\|\Lambda u_s\|^2=q(s)g(s)/(2s)$，$l,j$ 有界，$0\le q\le j-l$ 由纤维稿，故积分有限。

## 固定实模时间与角的联合读数

仍取相同的 $t,r$。固定实 $y$，先对未除外函数的两条边求和，记
$$
          H_R^\pm(y)=L_R\sum_{m\ge0}r^m W_m^\pm(y).
$$
$V_R^\pm$ 的展开在每个这样的 $r$ 强收敛，因 $|r|<1$ 的管内解析性。左乘 $U_R(y)$ 或 $U_R(y-i\pi)$，得到
$$
 \begin{aligned}
  U_R(y)H_R^+(y)
     &=L_R e^{-iyK_W}V_R^+(y,r),\\
  U_R(y-i\pi)H_R^-(y)
     &=L_R\mathcal J_W e^{-iyK_W}V_R^-(y,r).
 \end{aligned}                                                       \tag{11}
$$
第二行用下边相对模乘子为
$L_R e^{-iyK_W}\mathcal J_W\mathcal J_D e^{iyK_{D_R}}L_R^*$。楔的模共轭在单磁点上按
$(t,x,y_{\rm sp})\mapsto(-\bar t,-\bar x,\bar y_{\rm sp})$ 作用。

直接用 $x$ 向推进 $-y$，第一行点的三个光坐标为
$$
       \left(i(1-r+2r\alpha(y)),\
                      it,\ R(1-r)\cosh y\,\alpha(y)\right).
$$
确实推进后的普通时间为 $R(i+r\sinh y\,\alpha(y))$，横坐标 $y_{\rm sp}=-iRr\alpha(y)$，故 $V=iR(1-r)$，最后乘 $R$。第二行对应 $\alpha(-y)$ 及相反的最后一个坐标。两行依次强趋于 $\Psi_{\rm lc}(2i\alpha(\pm y),it,0)$。用闭带酉与其伴随强收敛后，
$$
       H_R^\pm(y)\longrightarrow
         e^{\pm i(\sinh y) Q_y/2}
                            \Psi_{\rm lc}(2i\alpha(\pm y),it,0).
$$

令 $\mathsf P_{m,R}$ 为绕盘心顺时针的空间角投影经 $L_R$ 共轭，取 12 [逐格 (2)][cell]的号，$I_{m,R}=[m/R^2,(m+1)/R^2)$。$H_R^\pm$ 的第 $m$ 行为 $r^m L_R W_m^\pm(y)$。由同稿 (2)，强收敛的奇波读这些格子的平方量，与极限波在 $b\in I_{m,R}$ 上的平方量之差可对所有格子取绝对值后求和，且趋零。也可同时乘以随 $R,m$ 变化的有界乘子，只要它们在 $u_m$ 正紧段上一致趋于连续的 $b$ 乘子。确实先由 (2) 去零端和无穷端，再在固定带上一致逼近为 $e^{i\lambda m/R^2}$ 的有限和。这些酉正是共轭后的小转动，按逐格稿的群元公式强趋 $e^{i\lambda b}$。所以乘子作用后的向量也强收敛。波的磁翻号奇性始终保留，无真空分量。

应用到两边的 $1/\omega_{m,R}$。对固定 $y$，由 (6) 和 (5) 有所需有界性。写
$$
       F_s(h)=\frac{e^{ish\kappa}u_{s(1+ih)}}{o_s(h)},\qquad
             s>0,\ h\in\mathbb R ,
$$
即纤维稿 (2) 的单位向量。上一步给出
$$
 \boxed{\quad
     L_R\sum_{m\ge0}r^m Z_m^\pm(y)
           \longrightarrow
     \sqrt b\,e^{-tb-bY^2/2}\sqrt{g(b/2)}
                   F_{b/2}(\pm\sinh y)
              \quad\text{强收敛}.
     \quad}                                                         \tag{12}
$$
在右侧用 $db\,dY/b$，$Y$ 为横位置。核准相位时，
$\Psi_{\rm lc}(2i\alpha,it,0)$ 是
$\sqrt{b/\alpha}\exp(-tb-bY^2/(2\alpha))u_{b/(2\alpha)}$。
由 $\alpha^{-1}=1+i\sinh y$，模乘子中 $Q_y=b(Y^2+\kappa)$ 的横位置相位恰好消去 Gaussian 的虚部。外函数的 $1/\sqrt\alpha$ 也消掉，故 (12) 留下的是向量 $F$，含相位。

## 积分两端没有余量

在 (12) 两边分别减去 $y=0$ 上边式，应用逐格 (2)，对每个固定 $y$ 有
$$
 \sum_{m\ge0}\left|
      r^{2m}\|Z_m^\pm(y)-v_m\|^2
       -\int_{I_{m,R}}e^{-2tu}D(u)
            \|F_{u/2}(\pm\sinh y)-F_{u/2}(0)\|^2du
                      \right|\longrightarrow0 .                    \tag{13}
$$
左端受 $8\sum r^{2m}G_m+8\int e^{-2tu}D(u)du$ 上盖，(7) 给共同有限性。先对 $|y|\ge\epsilon>0$ 乘 $k_\pm(y)/2$ 积分，取和后仍趋零。

在连续密度一边，由两核均偶，且 $k(y)dy=dh/(\pi h^2)$，$h=\sinh y$，按[纤维稿 (2)][fiber]有
$$
       \sum_\pm\int_{\mathbb R}\frac{k_\pm(y)}2
           \|F_s(\pm\sinh y)-F_s(0)\|^2dy=\frac12\mathcal R_X(s).
$$
故 $y$ 全轴的连续端总量恰为 (10) 第二行右侧。离散端按 (4) 的总量极限也相同。两边非负，先取 $R\to\infty$ 再取 $\epsilon\downarrow0$，零点附近的剩余质量共同趋零。由此 (13) 左侧乘 $k_\pm/2$ 后在**整根**实轴积分仍趋零。特别
$$
    \sum_{m\ge0}\left|r^{2m}T_m
        -\tfrac12\int_{I_{m,R}} e^{-2tu}D(u)\mathcal R_X(u/2)du
           \right|\longrightarrow0 .                              \tag{14}
$$
这一步只需 (10) 第二行的上极限不超过右侧。故若不另用 (8)，仅取 12 模差的 Mosco 弱列下盖代入 (9)，亦可夹出同一结论。

在正紧带，$r^{2m}\sim e^{-2tu_m}$ 一致且下界正，$D,l,q,j$ 连续，故得 (2) 第二行。再由 (6) 得第一行。由 12 纤维稿的逐点严格性，非固定切线上 $\mathcal R_X$ 在任一正紧段有严格正下界。用 (5) 在本角带的共同下盖 $G_m\ge c_{X,c,d}R^{-2}$ 即得 (3)。

## 使用边界与版本

(10) 与 (14) 的观测量都是带相位的盘模对数。稀疏角阶、在变动切线上不一致的收敛、轨道端点平衡均未由 (14) 自动消去。原格选择仍采用 (3) 后所列候选路线，未在此对全链或 Lean 作验收。

所读 Git blob 为本端角矩阵 `a0b0026a3dba`，02 轨道 `ac3f78e9f1f9`，12 谐导数 `f710d71f072d`、角测度 `78ff7de6eddf`、闭带 `635f041c20c8`、模差 `26e41e4594cd`、插值 `6687230d2006`、逐格 `408cda0a1a04`、纤维 `08d310202616`，t16w 单条线段 `a5fdb40859df`。

[angle]: ../disk/angle.md
[orbit]: ../../20261211-ising-c4-02-entropy/front/orbit.md
[spin]: ../../20261212-ising-12-scale-flow/spin.md
[packet]: ../../20261212-ising-12-scale-flow/packet.md
[cell]: ../../20261212-ising-12-scale-flow/cell.md
[difference]: ../../20261212-ising-12-scale-flow/exchange/difference.md
[boundary]: ../../20261212-ising-12-scale-flow/exchange/boundary.md
[lift]: ../../20261212-ising-12-scale-flow/lift.md
[fiber]: ../../20261212-ising-12-scale-flow/cone/fiber.md
[single]: ../../20261211-conformal-locality/light/single.md
[drift]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
