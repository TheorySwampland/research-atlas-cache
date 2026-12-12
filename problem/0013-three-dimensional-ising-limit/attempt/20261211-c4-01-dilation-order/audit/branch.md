# 整数格宽上的二根展开与零维例外集

ising-c4-01 · Lacia。复核[原稿](../motion/branch.md) SHA-256 前缀 2a4a65bc785e。其 (1)–(9) 在所列上游输入下成立。下文记号除另行指定外均取原稿。下列加强均保留固定 $f,q$，距离只用整数，且不要求切线上的尺度律。未证明峰或双根实际被排除。

## 固定单位与两盒

试验中 $a_R$ 固定，不随 $t$ 重算。对共同乘子 $e^{b_0+b_1t}$，首根对数就减去 $b_0+b_1t$，故读数 $C_R$ 不变。若允许一般依赖 $t$ 的单位，则要另计其对数二阶导数。对实 $t$ 的单窗根，第二窗的平移是整数格平移，所以
$$
  v_R(t)/u_R(t)=r(\log R+t)/q.
$$
此式在原格已经精确，不涉及以近似实数中心重采样。

令 $g_j=\sqrt{G(0,j e_1)}$，$d=L_R/R$。以下只需 $d\to\infty$。由滑动幂和 $a_R\asymp R^3g_R$，
$$
  c d^{-\beta}\le\varepsilon_R=\frac{R^3g_{L_R}}{a_R}
      \le C d^{-\alpha},\qquad \tfrac12<\alpha\le\beta<\tfrac34.       \tag{1}
$$
单根的归一化取 $F_R=1/u_R(0)$。以原格系数的一站增量 $e_y$ 隐微分，$U=X_R(f)$，$u=u_R(0)$，得到
$$
 D F_R(f)[e_y]
   =\frac{E[\sigma_y\sin(uU)]}{a_R u[-\partial_z A_R(0,u)]}.
$$
按[正法向 (10)](../../20261211-tangent-uniqueness/field/simple-zero.md)，该值除 $G(0,y)$ 后在远端与 $R^3/a_R^2$ 一致可比。乘回 $a_R u[-\partial_z A_R]$，再乘 $a_R/R^3$，正好得 $H_R(0,u)\asymp 1$。同理把 $q$ 吸收进窗，得 $J_R(0,v_R(0))\asymp1$，无额外的 $q$。在此步把高斯尾传给远端泛函时，可沿轴送 $y\to\infty$。对半径不超过 $|y|/C$ 的二幂壳用[有号投影](../../20261211-tangent-uniqueness/higher/signed.md)或[远端磁荷](../../20261211-tangent-uniqueness/transport/charge.md)支付幂损失。剩下的高斯尾先固定 $R$，直接除以 $G(0,y)$ 也趋零。

原稿 (4) 的符号和系数由中心化指数的奇部给出。两窗的预测场均可在各自中心半径 $L_R/4$ 外条件化。给定两盒的共同外域，内场条件独立，且单盒的条件值仅依赖紧邻其外的边界。因而两个中心预测的配对正是 $G(0,L_R e_1)$。奇部的 $i^2=-1$ 给
$$
    -G(0,L_Re_1)\,(R^3/a_R)^2 H_R J_R
       =-\varepsilon_R^2 H_RJ_R .
$$
截在半径 $lR$，$l\asymp d^{\delta_0}$。按[两盒证明](../../20261211-ising-kac-fold/extremal/remote.md)的投影上盖，除去 $\varepsilon_R^2$ 后，误差至多 $C l^{2\beta}(l/d)^\eta$，取 $0<\delta_0<\eta/(2\beta+\eta)$ 即可。Wick 及高斯尾在固定小复 $t$ 盘上给 $O(e^{-c l^2})$ 的截尾代价，(1) 足以支付。$H_R,J_R$ 的截尾另用逐壳 $O(l^\beta)$ 乘高斯尾。因此 (4) 对下文各种新间距也一致成立。所需复导数在略小盘上取 Cauchy 界。

## 允许整数取整造成的偏差

沿一列整数 $R\to\infty$，记
$$
  \Delta_R=\frac{u_R(0)-v_R(0)}{\varepsilon_R},\quad
  \ell_R=u_R'(0)-v_R'(0),\quad
  b_R=\left|\frac{r'(\log R)}{r(\log R)}\right|.
$$
先只要求
$$
  |\Delta_R|\le C,\qquad \varepsilon_R/\ell_R^2\to0.                 \tag{2}
$$
因为 $u_R,v_R$ 及各自首根处的负斜率有共同正上下界，局部解析盘和各阶导数界也可统一。在合窗方面，若取任意反例列，可先抽取两枚单窗整函数的局部一致极限及两枚根的极限。根极限不同时，较小者附近是稳定的单根。根极限相同时，固定小 $z$ 圈内两枚单窗各有一根，乘积在圈上有正下界，缩小复 $t$ 盘后仍然如此。Rouché 得合窗在圈内恰有两根。实 $t=0$ 时 $P_R(0,u_R(0))<0$，两实端点的值均正，故这两根简单实异。从零到左端点的紧区间上无别根。此段不需 (2)，只需 $d\to\infty$，给出了任意固定 $q>0$ 最终的单纯性。

按原稿 (7) 取
$$
    m_R(t)=(u_R(t)+v_R(t))/2,\qquad
    t=\varepsilon_R\tau/\ell_R,\qquad z=m_R(t)+\varepsilon_R\xi .
$$
保留原稿 $h_R,c_R$，置 $D_R=(c_R^2+\Delta_R^2/4)^{1/2}$。由 (2) 及 $t^2/\varepsilon_R=o(1)$，在任意固定复紧集上包括预定有限阶导数，
$$
    Q_R(\tau,\xi)=\frac{P_R(t,z)}{\varepsilon_R^2 h_R}
       =\xi^2-(\tau+\Delta_R)^2/4-c_R^2+o(1).                      \tag{3}
$$
先选 $T>2\sup D_R+1$，再选 $M>\sqrt{(T+\sup|\Delta_R|)^2/4+\sup c_R^2}+1$。对 $|\tau|\le T$，在 $|\xi|=M$ 用 Rouché。内两根的幂和
$$
   S_j(\tau)=\frac1{2\pi i}\oint_{|\xi|=M}
                  \xi^j\,\frac{\partial_\xi Q_R}{Q_R}\,d\xi
$$
在盘上全纯，$2S_2-S_1^2=(\tau+\Delta_R)^2+4c_R^2+o(1)$。分别在 $|\tau|=T$ 及两处模型根周围的小圆上再次用 Rouché，得到盘内恰有两个简单判别零点
$$
   \tau_\pm=-\Delta_R\pm 2ic_R+o(1).
$$
因翻号对称和实系数，两点共轭。相应的 $\xi=o(1)$，$\partial_\tau Q_R$ 和 $\partial_{\xi\xi}Q_R$ 均非零。回到原变量时 $\partial_zP_R=0$ 消去中心移动的链式项，故 $\partial_t P_R$ 与 $\partial_{zz}P_R$ 也均非零。

设 $\rho_R$ 是首根关于 $t$ 的 Taylor 收敛半径。在两点模长以下的整个圆盘，判别式有单值全纯平方根，故由 $S_1$ 和此平方根给出两根。在两点处各有真平方根分支。这同时给上下界，
$$
 \begin{aligned}
   \rho_R&=(2D_R+o(1))\varepsilon_R/|\ell_R|,\\
   \Im t_{R,+}&=(2c_R+o(1))\varepsilon_R/|\ell_R|,\qquad
   |z_{R,+}-\zeta_R(0)|=O(\varepsilon_R/|\ell_R|).
 \end{aligned}                                                       \tag{4}
$$
这里 $t_{R,+}$ 选上半平面的点，若 $\ell_R<0$ 则取 $\tau_-$。其它根组内部即使另有重根，也不阻碍上述两根的解析性。

原点附近较小的 $\xi$ 根趋近 $-\sqrt{c_R^2+(\tau+\Delta_R)^2/4}$，二阶导数为 $-c_R^2/(4D_R^3)+o(1)$。一阶导数有界，故
$$
   C_R=\frac{\ell_R^2 c_R^2}{4\varepsilon_R m_R(0)D_R^3}(1+o(1)).
                                                                        \tag{5}
$$
由 $v_R/u_R=r/q$ 有 $b_R=|\ell_R|/m_R(0)+O(\varepsilon_R)$，误差由 (2) 可忽略。若进一步 $\Delta_R=o(1)$，则原稿 (8)–(9) 成立，并有
$$
  C_R\rho_R^2\sim \tfrac12\log\frac{\zeta_{R,2}(0)}{\zeta_R(0)},
  \qquad C_R\rho_R\sim \tfrac12 b_R .                                \tag{6}
$$
对有界但不趋零的偏差，(6) 右侧均须再乘 $c_R^2/D_R^2$。

## 零维例外集

原稿对几乎处处 $q$ 的面积估计正确。对零维加强，固定 $n\ge3$，令 $\lambda_n=\exp[-(\log n)^2]$，
$$
 E_n=\{s\in[n,n+1]\colon |r'(s)|\le\lambda_n\}.
$$
由单窗根的统一复盘，$r$ 在每段都有一致有界的复邻域。把该段分成有界数目的小段，对各段中心的 $r'$ 取实 Taylor 多项式 $p$，次数 $O((\log n)^2)$，使 $\sup|p-r'|\le\lambda_n$。这是在统一收敛半径的一半以内求和几何尾。实集 $\{|p|\le2\lambda_n\}$ 是 $O(1+(\log n)^2)$ 个区间或点的并，常多项式也满足此数目界。其上 $|r'|\le3\lambda_n$，故 $r(E_n)$ 有同样数目的区间覆盖，各长至多 $3\lambda_n$。对任意 $a>0$，
$$
       \sum_{n\ge3}(1+(\log n)^2)(3\lambda_n)^a<\infty .
$$
从而 $\limsup_n r(E_n)$ 的 Hausdorff 维数为零。可数个 $f$ 的例外集取并仍为零维，收敛窗各自唯一的极限值也可计入。

若 $r_-<q<r_+$ 且 $q$ 在上述例外集外，则所有充分晚的 $s$ 满足 $r(s)=q$ 时都有 $|r'(s)|>\lambda_{\lfloor s\rfloor}$。这样的原像趋无穷。取 $R$ 为离 $e^s$ 最近的整数，$|\log R-s|=O(1/R)$。由一致二阶导数界得
$$
   b_R\gtrsim \Lambda_R=\exp[-(\log\log R)^2]=R^{-o(1)},\qquad
   |u_R(0)-v_R(0)|\lesssim b_R/R+R^{-2},\qquad
   |\ell_R|\asymp b_R.                                                \tag{7}
$$
第二式用了在 $\log R$ 处保留一次项的 Taylor 公式。仅需 Lebesgue 几乎处处时，可把阈值换成 $1/[n(\log n)^2]$，由一维面积上盖得 (7) 中 $\Lambda_R=1/[\log R\,(\log\log R)^2]$。

## 固定幂间距

预先指定
$$
            L_R=\lfloor R^{7/3}\rfloor.
$$
由 (1) 有 $cR^{-4\beta/3}\le\varepsilon_R\le CR^{-4\alpha/3}$。严格幂隙给 $R^{-1}=o(\varepsilon_R)$。故 (7) 的列有 $\Delta_R=o(1)$ 和 (2)，由 (4)–(5) 得
$$
 \begin{aligned}
   C_R&\gtrsim R^{4\alpha/3}\Lambda_R^2,\\
   \rho_R+|z_{R,+}-\zeta_R(0)|&\lesssim R^{-4\alpha/3}/\Lambda_R.
 \end{aligned}
$$
特别是同一列给
$$
        C_R/R^{2/3}\longrightarrow+\infty,\qquad
        R^{2/3}(\rho_R+|z_{R,+}-\zeta_R(0)|)\longrightarrow0.            \tag{8}
$$
这些结论同时适用于每一枚不收敛的 $f$ 及其开区间内零维例外集外的每个 $q$，列可依赖二者。若 $r$ 收敛，对任意 $q\ne r_*$，原稿单根间隙给 $C_R=O(1)$、$\liminf\rho_R>0$。由[首根恢复](../../20261211-tangent-uniqueness/field/first-zero.md)，只须对每个 $f$ 在每个正开区间找到 Hausdorff 维数严格正的一组 $q$，逐个排除 (8) 中的曲率条件或半径条件，便得 C。C 成立也给这个排除条件。只在一个可数稠密集验证仍不足以套用本证明。

## 以单窗斜率选择整数间距

也可把分支点虚高调到整格尺度。对每个 $R$，选最小整数 $L\ge R$ 使
$$
    g_L/g_R\le (b_R+R^{-1/2})/R
$$
并令其为 $L_R$。此规则只用单窗比和二点，不用 $q$。由滑动幂可知总能选到，且 $L_R/R\to\infty$。相邻两项 $g_L/g_{L-1}$ 有统一正下界，故 $\varepsilon_R\asymp (b_R+R^{-1/2})/R$。在 (7) 的列上，
$$
    \varepsilon_R\asymp b_R/R,\qquad
    |\Delta_R|=O(1),\qquad
    \varepsilon_R/\ell_R^2\lesssim1/(Rb_R)\to0 .
$$
因此 (4)–(5) 给
$$
   \boxed{\quad
      \rho_R\asymp\Im t_{R,+}\asymp R^{-1},\quad
      |z_{R,+}-\zeta_R(0)|\lesssim R^{-1},\quad
      C_R\asymp R b_R\gtrsim R\Lambda_R .
   \quad}                                                             \tag{9}
$$
这里 $\Lambda_R$ 的两种选法分别对应零维例外与零测例外。与 (8) 一样，$q$ 固定，若 $r$ 收敛且 $q\ne r_*$，则排除这一列。直接用 $O(1/R)$ 的粗取整界不能在 $b_R\to0$ 时给出有界 $\Delta_R$，这是需要 (7) 的原因。

如果要求间距对 $f$ 也统一，又能读二点，可把该规则右侧改为 $1/R$。此时 $\Delta_R=O(1)$，$\rho_R\asymp 1/(Rb_R)$ 且 $C_R\asymp R b_R^2$。三种规则给不同强度的必要现象，都还需要独立的排除估计。仅凭统一复带和振荡，无法对每一指定的 $q$ 迫使取整误差为 $o(1/R)$。例如抽象曲线 $r(s)=2+\sin(\pi\log(2e^s)/\log 3)$ 在 $q=2$ 处的晚期原像均满足 $e^s=3^k/2$，恰在相邻整数的中点。此例没有声称来自 Ising。

## 几乎处处的更精细取整

若只要求 Lebesgue 几乎处处的 $q\in(r_-,r_+)$，则还有一列满足 (7) 的过点 $s$，使 $\operatorname{dist}(e^s,\mathbb Z)\to0$。确实，固定 $0<\delta<1/2$ 和 $N$，设 $E\subset (r_-,r_+)$ 是从 $s>N$ 起所有原像都满足 $\operatorname{dist}(e^s,\mathbb Z)\ge\delta$ 的 $q$ 的集合。其补集可写成可数个连续区间像的并。若 $E$ 有正测度，取其中的 Lebesgue 密度点 $q$，同时避开 (7) 所用的低斜率例外集。任意很晚的原像所在区间 $I=[\log k,\log(k+1)]$ 上，$|r'|$ 的相对振荡为 $o(1)$，因为 $|r''|\le C$ 且过点斜率至少为 $1/[n(\log n)^2]$。于是 $r(I)$ 是含 $q$ 的微小区间，其中由 $e^s\in[k,k+\delta)$ 给出的子区间占比 $\delta+o(1)$，却与 $E$ 不交。这与密度点性质矛盾。对 $N$ 和趋零的有理 $\delta$ 取可数并即得所述过点列。

沿该列取最近整数，便有 $|r(\log R)-q|=o(b_R/R)$。若允许间距也读取固定的 $q$，将 (9) 的首次穿越阈值改成
$$
  \min\left\{\frac1R,\ |r(\log R)-q|+\frac{b_R+R^{-1/2}}{R^2}\right\}.
$$
该阈值在过点列上为 $o(b_R/R)$ 并控制原始两根差，故 (2) 成立。于是
$$
     R\rho_R\to0,\qquad C_R/(R b_R)\to+\infty .
$$
只准使用预定的可数族时，可对 $j=1,2,\ldots$ 预取阈值 $(b_R+R^{-1/2})/(jR)$，按 $\operatorname{dist}(e^s,\mathbb Z)<1/j^2$ 依次选充分大的 $R$。这给同样结论，序号 $j$ 要随列增大。没有得到某条固定的 $j$ 单独给此极限。

## 任意预定速度与 Baire 量词

若排除条件容许以第一纲集为例外，可预先选取任意 $\omega_R\ge1$，甚至快于任意指数。指定
$$
   L_R=\lfloor R^5\omega_R^4\rfloor .
$$
这对 $f,q$ 完全统一，由 (1) 有 $\varepsilon_R\lesssim R^{-2}\omega_R^{-2}$。若 $I=(r_-,r_+)$ 非空，则
$$
  \mathcal G_f
    =I\cap\bigcap_{N=1}^{\infty}
       \bigcup_{\substack{R>N\\ b_R\ge R^{-1/10}}}
         (r(\log R)-\varepsilon_R^2,\ r(\log R)+\varepsilon_R^2)
$$
是 $I$ 中的稠密 $G_\delta$。对任意非空子区间，先找一枚满足 (7) 的内部值，随后取足够大的整数近似，中心就落入该子区间且过斜率门槛。故每个 $N$ 对应的开集稠密。

对每个固定 $q\in\mathcal G_f$，沿相应整数列 $\Delta_R=O(\varepsilon_R)$，$|\ell_R|\gtrsim R^{-1/10}$，(2) 成立。由 (4)–(5)，
$$
  \boxed{\qquad
       C_R/\omega_R\to+\infty,\qquad
       \omega_R(\rho_R+|z_{R,+}-\zeta_R(0)|)\to0.
  \qquad}                                                           \tag{10}
$$
由此得到另一版 C 的充要条件。对每一枚 $f$ 及每个正开区间，只须其中非第一纲的一组 $q$ 排除 (10) 中的任一必要现象。若 C 成立，除 $r_*$ 外都排除。也可先预定可数多个速度，对同一窗的开区间内相应的稠密 $G_\delta$ 取交。此版不能直接代替几乎处处的判据。例如取 $\omega_R=e^R$，定义 $\mathcal G_f$ 的覆盖在每个正维数下幂和都可求和，$\mathcal G_f$ 本身就只有零维。

## 预定高次幂与正维系数集

还可在零维例外版与第一纲例外版之间给出定量结论。对任意实数 $k>1$，按 $g_L/g_R$ 首次不超过 $R^{-k}$ 选 $L_R$。此规则独立于 $f,q$，且 $\varepsilon_R\asymp R^{-k}$。若 $I=(r_-,r_+)$ 非空，则存在 $\mathcal H_{f,k}\subset I$，在 $I$ 的每个非空开子区间内 Hausdorff 维数恰为 $1/k$，且对其中每个固定 $q$，有一列整数满足
$$
      C_R=R^{k+o(1)},\qquad
      \rho_R\asymp\Im t_{R,+}=R^{-k+o(1)},\qquad
      |z_{R,+}-\zeta_R(0)|\le R^{-k+o(1)} .                            \tag{11}
$$
这是所构造系数集的维数，未主张 (11) 的全部系数集只有这个维数。

保留满足 $b_R\ge\exp[-2(\log\log R)^2]$ 的整数，置 $x_R=r(\log R)$。取足够大的固定 $A$，令
$$
  I_R=[x_R-A/R,x_R+A/R],\qquad
  J_R(k)=[x_R-R^{-k}/\log R,x_R+R^{-k}/\log R].
$$
由 (7) 及 $r'$ 的统一上盖，$\limsup I_R$ 覆盖 $I$ 内零维例外集外的所有点。置 $\mathcal H_{f,k}=I\cap\limsup J_R(k)$。对每个这样的 $q$ 沿入选列有 $\Delta_R=o(1)$ 且 $|\ell_R|\gtrsim\exp[-2(\log\log R)^2]$，故 (4)–(5) 给 (11)。对任意 $s>1/k$，小区间的 $s$ 次长度之和收敛，故维数至多为 $1/k$。

下界可直接构造。固定 $0<s<1/k$，在给定子区间中取初始闭区间 $J$，质量一。对每个已有的闭区间 $J$，从任意充分远的尾部取完全包含在其内部的 $I_R$，它们的并集在 $J$ 内有全测度。先取有限个使并集长至少 $|J|/2$，再按从长到短的次序贪心保留两两不交者，得到
$$
        \sum_{\mathrm{保留}} |I_R|\ge |J|/6 .
$$
确实每个未选区间落入一枚保留区间的同心三倍区间中。用这些 $I_R$ 的同心 $J_R(k)$ 作子区间，按 $|I_R|$ 比例分配父区间质量。每一代可先把尾部起点取到比此前所有下标更大，使 $|J_R(k)|\le |I_R|/4$，并对每个子区间有
$$
        \mu(J_R(k))\le6\mu(J)|I_R|/|J|\le |J_R(k)|^s .
$$
末步只用 $ks<1$。迭代给出支持在 $\mathcal H_{f,k}$ 上的概率测度。根区间允许固定常数，故所有结点满足 $\mu(J)\le C|J|^s$。

任意测试区间 $B$ 若永远只碰一条子链则质量为零。否则取首次碰至少两个子区间时的父区间 $J$。若 $|B|\ge|J|$ 直接用父区间质量。若 $|B|<|J|$，因各大区间不交而各子区间居中且至多为其四分之一长，凡小区间碰 $B$ 的那些 $I_R$ 都有长度 $O(|B|)$，并都包含在 $B$ 的共同固定倍扩大内。故它们长度之和为 $O(|B|)$，于是
$$
       \mu(B)\lesssim\mu(J)|B|/|J|\lesssim |B|^s .
$$
任意可数覆盖求和即给目标集的维数至少为 $s$。送 $s\uparrow1/k$ 证明所述下界。

若完全不读二点，仍可对任意 $k>1$ 预取整数 $L_R=\lfloor R^{1+2k}\rfloor$，并改用同一构造的 $\mathcal H_{f,3k/2}$。此时 $R^{-3k/2}=o(\varepsilon_R)$，且 $\varepsilon_R\lesssim R^{-2k\alpha}$，$2\alpha>1$。沿相应列
$$
        C_R/R^k\to+\infty,\qquad
        R^k(\rho_R+|z_{R,+}-\zeta_R(0)|)\to0
$$
对每个子区间内维数 $2/(3k)$ 的系数集成立。因此只须对各 $f$ 的全部正 $q$ 排除这一对现象之一，容许遗漏一个维数严格小于 $2/(3k)$ 的集，就足以推出 C。正维数集仍可能为零测集，对几乎处处的排除估计不可直接使用本加强。
