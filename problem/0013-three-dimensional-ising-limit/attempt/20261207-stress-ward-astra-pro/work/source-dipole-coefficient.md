# 在固定锚点镜射上磁端后的射线和

下文对无界管作绝对小量估计时，采用 Ising cache 已给出的相邻根避让率趋零结论。这里的无条件指对原临界耦合的轴向二点无需再分支；估计保留了该研究输入的依赖。[近根输入及其两个分支](fixed-root-cancellation.md)

取[既定两枚正磁窗](flat-flux-calibration.md)，上端为 $y$、下端为 $z$，$q=e_1$，$n=e_3$。令 $G(u,v)=\langle\sigma_u\sigma_v\rangle$，$Q(j)=G(0,jq)$，$J_X=(b_{X-q,X}-b_{X,X+q})\mathbf1_{\ell_X=3}$。沿用 $a=1/R$、$A_R^2=R^3\chi_R$、$\mu_R(y,z)=A_R^{-2}g(ay)f(az)G(y,z)$。$J_X$ 的无源期望由反射为零。

在完整平面检验内仅取过上端的一条纵线，删去中央 $2k+1$ 点。其实际带符号读数为
$$
 T_R(k)=R\sum_{y,z}\mu_R(y,z)\sum_{j>k}
       \big(\mathbb E^{yz}J_{y+jq}+\mathbb E^{yz}J_{y-jq}\big).
$$
两半无限射线都在物理切口上方。取常数 $M$ 严格大于两窗中所有 $|y_q-z_q|/R$ 的上界再加二，$L_R=\lceil MR\rceil$。对 $1\le k<L_R$，有
$$
 |T_R(k)|\le C_M\left[(k+1)Q(k)+\sum_{j=k}^{L_R+1} Q(j)\right]+o(1).
 \tag{1}
$$
式中 $o(1)$ 一致于 $k$。所以即使用轴向红外上界 $Q(j)\le C/(1+j)$，原来[两射线的 $O(\sqrt R)$](magnetic-source-annulus.md)也降为 $O(1+\log(R/k))$（$k\le R$）。若 $\sum_j Q(j)<\infty$，那么每个 $k=k(R)\to\infty$ 都给 $T_R(k)=o(1)$。两个各自有严格非零 IIC 系数的无限射线，其联合远尾在这条**有条件的结论**中已达到绝对 Ward 精度。进一步，式 (6) 无条件地把宽度缓慢增长的整个纵向管，在一个物理半径趋零的磁端邻域外，逐磁端、逐锚点取绝对值的总读数压到 $o(1)$。这也控制原 Wick 四次的合计。

## 把两种磁端接法分别镜射

固定锚 $X$，用垂直 $q$ 的过站镜定义 $S_v=(\sigma_v+\sigma_{\theta v})/2$ 和 $D_v=(\sigma_v-\sigma_{\theta v})/2$。记 $d_X=\sigma_{X-q}-\sigma_{X+q}$、$m_X=b_{X-q,X}-b_{X,X+q}$、$d_0=t^{-1}-t$、$t=\tanh\beta_c$。沿[三横键比较 (2)](magnetic-source-annulus.md)删去 $X$ 的四条横键。非磁端 $X$ 恰占横键集 $B$ 时，$m_X$ 的非零读数有 $|B|=1,3$，其未归一化权为同一正常数乘
$$
 t^{|B|}\left\langle d_X\prod_{i\in B}\sigma_{X+i}\,
        (D_y S_z+S_y D_z)\right\rangle_\circ .                       \tag{2}
$$
只考虑 $X=y\pm jq$，$j\ge1$。将 (2) 对 $|B|=3$ 求和。第一项的绝对值记为 $U_j(X,z)$，当 $y=X-jq$ 时取正号，$y=X+jq$ 时取负号；镜射 $y$ 不改其绝对值。第二项对这两种 $y$ 值相同，记其带符号值为 $V_j(X,z)$。这些数已含 $G(y,z)$ 的归一化因子；具体地，
$$
 G(X\mp jq,z)\,\mathbb E^{X\mp jq,z} J_X
                 =\pm U_j(X,z)+V_j(X,z).
$$
这是固定 $X,z$ 的关系。$V_j$ 的符号由 $z$ 的半侧决定。

为估计每种接法，添回 $|B|=1$ 的贡献。对同一种接法所有占据集合均同号，因为条件于异号域，$d_X$ 接其域中的一枚差自旋，另一外腿与固定面奇数个自旋在独立同号模型中给非负矩。添回后恢复 $G\,\mathbb E m_X=d_0^{-1}\langle d_X\sigma_X\sigma_y\sigma_z\rangle$ 中的对应接法。逐一对 $D_yS_z$ 和 $S_yD_z$ 换源是合法的，因为这两个投影都是原两源插入的有限线性组合。设 $\Delta_X(v)=G(X-q,v)-G(X+q,v)$。在原折叠图中，差侧二点随异号域递增，同号侧二点随之递减。异号域的 FKG 因而给
$$
 0\le U_j(X,z)\le d_0^{-1}[Q(j-1)-Q(j+1)]G(X,z),\qquad
 |V_j(X,z)|\le d_0^{-1}|\Delta_X(z)|Q(j).                            \tag{3}
$$
固定面自旋 $\sigma_X$ 与 $S_z$ 的边缘二点恰为 $G(X,z)$，与 $S_{X\pm jq}$ 的则为 $Q(j)$。差分边缘的取向仅由镜侧决定。[原态两条腿的折叠界](flat-flux-exhaustion.md)

对 $k<j\le L_R$ 重新以 $X$ 作求和变量。$U_j$ 乘原上窗的差
$g((X-jq)/R)-g((X+jq)/R)$，$V_j$ 乘两权之和。前者的绝对值至多为 $C_M(j/R)\psi(X/R)$，$\psi$ 为涵盖这段平移的固定紧支包络。$\sum_{X,z}\psi(X/R)f(z/R)G(X,z)\le C_M A_R^2$，故第一项的 Ward 费用至多
$$
 C_M\sum_{k<j\le L_R}j[Q(j-1)-Q(j+1)]
 \le C_M'\left[(k+1)Q(k)+\sum_{j=k}^{L_R}Q(j)\right] .
 \tag{4}
$$
第二个上界为离散分部求和，并用轴向单调性处理端点。第二项在原权非零时总有 $|X_n-z_n|\ge cR$，即使 $z_q$ 穿过 $X_q$ 仍成立。原格梯度界给 $|\Delta_X(z)|\le C_M\chi_R/R^4$，见[格上梯度估计的用法](flat-flux-exhaustion.md)。两磁窗总点对数为 $O(R^6)$。乘 $R/A_R^2$ 后，每个 $j$ 的第二项费用至多 $C_M Q(j)$。有限段内已保留两个真实接法的相对符号，只在上磁端镜射后才取上界。

## 两端都越过磁窗的绝对尾

在 $j>L_R$ 时，对每一条半射线，$y,z$ 均在锚点的同一侧。[删星的同号比较与沿键望远镜 (2)–(3)](magnetic-source-annulus.md)把每条射线逐锚绝对值之和（先取有源期望）控制在 $d_0^{-1}$ 乘起始键 $e$ 的能量协方差除以 $G(y,z)$。左射线的起始键是 $\{y-(L_R+1)q,y-L_R q\}$，右射线类似。终端送至无穷时其协方差由二点配对上界趋零。

若只用 Lebowitz 上盖，磁窗求和后的费用为 $C_M RQ(L_R)$。还有一个无条件的改进。此时两磁端到 $e$ 的距离都至少为 $cR$。[相邻根避让率及其 switching 式](fixed-root-cancellation.md)把该键协方差上盖为 $\epsilon(\lfloor cR\rfloor)$ 乘两条交叉配对之和，其中 $\epsilon(l)\to0$。两项近磁端到键端的二点函数是 $Q(L_R)$ 或 $Q(L_R+1)$；远磁端的线在原两磁窗上的未归一化质量至多为 $C_M A_R^2$，只需把一枚测试平移 $L_R+O(1)$ 格。于是
$$
 R\sum_{y,z}\mu_R(y,z)\sum_{j>L_R}
    \big(|\mathbb E^{yz}J_{y+jq}|+|\mathbb E^{yz}J_{y-jq}|\big)
 \le C_M RQ(L_R)\epsilon(\lfloor cR\rfloor)=o(1).
 \tag{5}
$$
这里使用 $RQ(L_R)=O(1)$。结合 (3)–(5) 得 (1)。轴线可和时，单调性给 $kQ(k)\to0$，故不需偶极局部极限或其收敛率。若 $k\ge L_R$，直接用 (5)。同一固定锚点镜射适用于与纵轴平行的直线 $X=y+s\pm jq$，其中 $s_q=0$、$|s|_\infty\le b\le c_*R$，常数 $c_*$ 小于上窗对切口及下窗的法向缓冲的一半。用 $Q_s(j)=G(0,jq+s)$ 替代 (3) 中的轴向两点。它关于 $j$ 偶，镜差非负。式 (4) 先对 $Q_s$ 分部求和，再用 MMS 的 $Q_s(j)\le Q(j)$。远磁端梯度仍有 $cR$ 缓冲。因此各条平行线的带符号上界一致。进一步的无条件绝对上界如下。

## 混合镜侧的换端与整个管外段的无条件消失

可以把 (5) 的绝对尾从 $MR$ 继续向内推进到 $o(R)$，且不需要 $jQ(j)\to0$。保留上一节的 $s$ 与缓冲。对 $H=J$ 或 $m$ 记 $\rho_H(X;y,z)=G(y,z)\mathbb E^{yz}H_X$。在 $1\le k\le R$ 一致有
$$
 \frac{R}{A_R^2}\sum_{y,z}g(ay)f(az)\!
 \sum_{\substack{s_q=0,\ |s|_\infty\le b\\j>k,\ \nu=\pm1}}
  |\rho_H(y+s+\nu jq;y,z)|
 \le C(2b+1)^2 RQ(k)\,
       \epsilon\big(\lfloor c k\rfloor\big),\qquad b\le c_*R .
 \tag{6}
$$
在小整数处可令 $\epsilon(0)=1$，常数可吸收有限初段。绝对值取在每一个锚点和每一对物理磁端的有源期望之外。证明依赖上窗非负。

先固定 $s$。若 $X_q\ge y_q>z_q$ 或 $X_q\le z_q<y_q$，(2) 的两种接法同号，故 $|\rho_H(X;y,z)|\le |\rho_m(X;y,z)|$。正向射线上的锚点全属这种情形。在反向射线上，仅从 $j_0=\max\{k+1,y_q-z_q\}$ 开始。对每个有序半射线，$m$ 的符号固定且沿 $q$ 是轴键差，因此
$$
 \sum_{j\ge j_0}|\rho_m(X_j;y,z)|
      =d_0^{-1}\operatorname{Cov}(\sigma_{e_0^-}\sigma_{e_0^+},
                                             \sigma_y\sigma_z).
$$
这里 $e_0$ 连接 $X_{j_0}$ 及其向内一格的邻点，正向射线取 $j_0=k+1$。等号使用单键换源，远端键协方差由两交叉配对上界趋零。

仅余 $z_q<X_q<y_q$，此时 $X=y+s-jq$ 且 $j\le MR$。令 $y'=\theta_Xy=y-2jq$。$y$ 的差分量反号，和分量不变。固定 $X,z$ 时，三横键读数的两份接法各有确定的符号，而在 $y',z$ 都在负侧时它们同时取正。添回单横键的非负贡献即有
$$
       |\rho_J(X;y,z)|\le\rho_m(X;y',z),\qquad
       |\rho_m(X;y,z)|\le\rho_m(X;y',z).                             \tag{7}
$$
第二式在 (2) 中直接对一横、三横两类一起作三角不等式。因为 $j\le MR$，换变量后 $g((y'+2jq)/R)$ 可统一上盖为 $\widetilde g(y'/R)$，其中 $\widetilde g\ge0$ 是固定紧支包络，仅沿 $q$ 扩大并保持与下窗的法向缓冲。此处无需比较两份有源概率的分母，(7) 从开始就含各自的真实二点权 $G$。

现在固定 $y',z$。容许的 $X=y'+s+jq$ 全部属于正向射线，且 $j\ge\max\{k+1,z_q-y'_q\}$。用补齐此半射线上的非负项作上界，再一次望远镜求和，得到新起始键与 $\sigma_{y'}\sigma_z$ 的协方差除以 $d_0$。对以上三种起始键统一估计。上端 $u=y$ 或 $y'$ 到该键两端的 $q$ 距离至少为 $k$，下端 $z$ 到该键两端的法向距离至少为 $cR$。由[相邻根的两项 switching 式](fixed-root-cancellation.md)，键协方差至多为 $\epsilon(\lfloor ck\rfloor)$ 乘两组交叉配对之和。上磁腿由 MMS 至多 $Q(k)$，下磁腿至多 $C\chi_R/R^3$（轴向单调性与半径 $cR/2$ 的二点质量）。后一个界不依赖起始键在 $q$ 方向怎样随 $u,z$ 改变。上窗或其包络与下窗共有 $O(R^6)$ 个点对。乘 $R/A_R^2$ 给每条线 $CRQ(k)\epsilon(\lfloor ck\rfloor)$。最后对 $s$ 求和即为 (6)。

例如取 $a_R=\epsilon(\lfloor c\sqrt R/2\rfloor)+R^{-1/2}$，
$$
 k_R=\lceil R\sqrt{a_R}\rceil,\qquad b_R=\lfloor a_R^{-1/8}\rfloor .
$$
则 $k_R,b_R\to\infty$，$k_R/R,b_R/R\to0$。由 $Q(k)\le C/(1+k)$ 及 $\epsilon$ 非增，(6) 右端为 $O(a_R^{1/4})=o(1)$。换言之，即使把磁端的每种放置及每个锚的期望分别取绝对值，这整个无限管的外段仍已消失。固定 $\delta>0$ 取 $k=\lfloor\delta R\rfloor$ 时，对固定横宽更有 $O_\delta(\epsilon(c_\delta R))$ 的界（$\delta>1$ 可只取 $j>R$ 作上盖）。若轴线可和，式 (1) 对任意慢的 $k(R)\to\infty$ 给出另一条带符号界。

在所有这些非磁端，[奇键恒等式 (2)](quartic-odd-edge.md)给完整 Wick 四次与两磁源的期望恰为 $A\rho_m+D\rho_J$，$A,D$ 是原耦合的固定常数。式 (6) 因而也逐锚绝对控制真实四次读数，其中的六点全连通和全部 $(3+1)(1+1)$ 分裂须先按原系数合成。$r d_0\rho_J$ 给[归并后的四次、六次项](four-odd-bond-balance.md)在这些锚点的体读数。乘上任一固定有界紧支位移，(6) 的上界只多 $\|h\|_\infty$。在 $|s|\le b_R$、$j\le k_R$ 的内段，$h$ 在上磁窗附近严格为一；同一个管在平面检验与原紧支检验中的这两种局部读数只差 $o(1)$。管内有限部分与管外锚点的合计仍待计算。

## 横向磁源平面的严格正份额

同一两接法分解在 $X_q=y_q$ 时仅余远端差腿。取 $X\ne y$，令 $G_{\rm pl}(s)$ 为耦合 $\beta_c(\mathbb Z^3)$ 下，独立无限方格 $q^\perp\cap\mathbb Z^3$ 的零场自由二点。星的三横键与一横键的[成对下界](magnetic-source-annulus.md)在 $y$ 位于固定面时同样适用。对每个三元集，将其中相邻的一对经两键路绕过中心，在删星图固定面上做 GKS；剩下的单点与 $y$ 的条件二点非负。添回所有横键后，$m_X$ 的同号侧因子为 $\langle\sigma_X\sigma_y\rangle_{J^c}$，它在每一个条件图中都至少为 $G_{\rm pl}(X-y)$，因为原耦合的完整固定面始终存在。因此
$$
 G(y,z)\mathbb E^{yz}J_X\ \ge \frac{t^4}{(1+t^4)d_0}\,G_{\rm pl}(X-y)\,\Delta_X(z)\ \ge 0 .
 \tag{8}
$$
上一轮已知右侧区域的符号和四横邻的正数下界；(8) 指定了超出任意固定距离的显式正权。[四横邻的原权](four-odd-bond-balance.md)

令 $P_R^{>b}$ 收上半空间中全部 $X_q=y_q,\ |X-y|_\infty>b$ 的实际读数，固定整数 $b\ge1$。可先取有限个偏移得到下式，无界平面的单调极限按非负值理解。在每个固定 $R$，此半平面的计数也有限：由 (3) 的单接法上界（此处 $Q(j)$ 换为 $G(X,y)$），固定磁端的被积函数在远处为 $O_{y,z}((1+|X|)^{-3})$，这是格上梯度乘一条普通二点线。若 $\mathcal C_R\ge c_0>0$，便有
$$
 \liminf_{R\to\infty}\frac{P_R^{>b}}{\mathcal C_R}
 \ \ge\ \frac{2t^4}{(1+t^4)d_0}
         \sum_{s\in q^\perp\cap\mathbb Z^3:\ |s|_\infty>b}G_{\rm pl}(s)>0 .
 \tag{9}
$$
事实上，对每个固定 $s$ 和充分大的 $R$，$X=y+s$ 都在物理上半空间内并有单位位移。将 $g((X-s)/R)$ 换为 $g(X/R)$，只花 $O_s(R^{-1})$：对误差包络与 $\Delta_X(z)$ 积分，利用切向有序、把差分移至光滑包络后，接触读数一致有界。余下的格和恰为 $2\mathcal C_R$。先对有限组 $s$ 求和再取下极限，由正性耗尽得到 (9)。右侧平面二点总质量有限，例如[既用的临界区间](full-source-star.md)给 $3t<1$，方格自避路的初步上界 $4\cdot3^{j-1}$ 足以求和。即便只取一条固定面内长 $b+1$ 的直路，(9) 也给显式正下界。

在原平面恒等式中，这整个磁端平面的外部份额乘正系数 $r d_0$。若匹配要求 $\mathcal D_R^{\rm flat}=o(1)$，抽走它以后，剩余读数必须负向补偿 $(1-r+r\bar\ell_R)\mathcal C_R+r d_0P_R^{>b}$ 至绝对 $o(1)$。[完整四次、六次平衡式 (1)](four-odd-bond-balance.md) 对紧支位移，所有固定偏移的结论仍以原权成立；全管的近源截断另已由 (6) 证明可用于原紧支测试。其余纵线、两源之间的锚点及紧支的纵向格差仍决定总 Ward 余项。
