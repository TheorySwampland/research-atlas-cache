# 原四次、六次体项的四奇键计数

对[有非零接触的固定两正磁窗](flat-flux-calibration.md)，完整平面和固定紧支平移都可以直接在原格高温展开上计算。原系数归并后，内部只需统计沿平移方向有一条奇键、沿另外两轴共有三条奇键的构形。它们的取向差必须补足一个可直接由磁端读出的正数。这个表示把原四次的六点全连通项与 $(3+1)(1+1)$ 分裂，以及原六次各项共同计入。以下取 $q=e_1$ 作平移方向，半空间的法向为 $n=e_3$。

## 紧支恒等式

设 $a=1/R$，$A_R^2=R^3\chi_R$，$F_f=A_R^{-1}\sum_z f(az)\sigma_z$。下窗 $f$ 在左，上窗 $g$ 在右，且有法向缓冲。固定光滑紧支位移 $w_X=h(aX)$，在下窗邻域为零、在上窗邻域为一。$y,z$ 分别为上、下磁端，记
$$
 \mu_R(y,z)=A_R^{-2}g(ay) f(az)G(y,z),\qquad
 t=\tanh\beta_c,\quad d_0=t^{-1}-t.
$$
有源高温图的权正比于 $t^{\#\mathrm{奇键}}$，奇度顶点为 $y,z$。另取无源图，两律均在原耦合下。在站 $X$ 令 $m_X=b_{X-q,X}-b_{X,X+q}$，$\ell_X$ 为四条横向键中奇键的数目，$b_e\in\{0,1\}$ 表示边的高温占据，亦即电流重数奇偶。定义
$$
 \begin{split}
 \mathcal W_R(w)&=R\sum_{y,z}\mu_R(y,z)
      \sum_X w_X(\mathbb E^{yz}-\mathbb E^\varnothing)
                         [m_X\mathbf1_{\ell_X=3}],\\
 \bar\ell_R\mathcal C_R&=\frac{R d_0}{2}
        \sum_{y,z}\mu_R(y,z)\mathbb E^{yz}[m_y\ell_y],\qquad
 \mathcal C_R=\frac{R d_0}{2}\sum_{y,z}\mu_R(y,z)\mathbb E^{yz}m_y .
 \end{split}
$$
磁端若有 $m_y\ne0$，则 $\ell_y$ 必为偶数，故有源四奇键计数在该点严格为零。以下只在 $\mathcal C_R>0$ 时取比。乘积式在零接触时也适用。

以 $A,B$ 表示[原得分的两个双线性系数](shear-projection.md)，$r=-Bd_0\in(0,1)$，令 $a_0=A+B(4t+d_0)$。写 $\Delta_qw_X=w_{X+q}-w_X$，$D_q^c w_X=R(w_{X+q}-w_{X-q})/2$，$E_{X,q}=\sigma_X\sigma_{X+q}$，$[U]=\operatorname{Cov}(U,F_fF_g)$。原[标准修正](folded-bulk.md)仍用 $t_4,t_6$ 和 $Q_q^{(4)},Q_q^{(6)}$。定义
$$
 \mathcal L_R^{(q)}(w)=-\frac{a_0R}{2}\sum_X\Delta_qw_X[E_{X,q}]
       +\sum_{j=4,6}t_j\sum_X D_q^cw_X[Q_q^{(j)}(X)] .
$$
则原紧支余项在足够小的格距下**精确**满足
$$
 \boxed{\ \mathcal D_R[h e_q]=(1-r+r\bar\ell_R)\mathcal C_R
                       +r d_0\,\mathcal W_R(w)+\mathcal L_R^{(q)}(w).\ }       \tag{1}
$$
所有附加通量权现在都只有 $q$ 向格差。完整平面检验取跨切口的阶跃权并沿以前的平面耗尽，此时 $\mathcal L_R^{(q)}=0$。

为证，在每条星键 $i$ 写 $E_i=\sigma_X\sigma_{X+i}$，$\lambda_i=t+d_0 b_i$。任意由不同 $E_i$ 组成的乘积在带两源自旋矩中可逐项换为相同的 $\lambda_i$ 乘积，再乘 $G(y,z)$。这是沿指定星键翻转奇偶后的权比。以 $C=\cosh(2\beta_c),\ S=\sinh(2\beta_c)$，原条件方差归一化得分为
$$
 (E_--E_+)\frac{1+\prod_{i\perp q}(C-S E_i)}2 .
$$
确实，当 $E_-\ne E_+$ 时两枚轴邻对局域场相消，余下的指数是 $\exp(-2\beta_c\sum_{i\perp q}E_i)$。因 $C-S\lambda_i=(-1)^{b_i}$，原得分的高温读数为 $d_0m_X(1+(-1)^{\ell_X})/2$。非磁端有偶度，$m_X\ne0$ 强制 $\ell_X=1$ 或 $3$。磁端则是 $0,2,4$。于是完整得分逐图只留磁端，在上窗恢复 $\mathcal C_R$。

原双线性部分在同一图中为
$$
 d_0m_X[A+B(4t+d_0\ell_X)]=d_0m_X[a_0-r(\ell_X-1)] .
$$
从得分扣除此式，统一的 $-a_0 d_0m_X$ 沿 $q$ 求和为 (1) 中的键能格差。具体地，
$\sum_X w_Xm_X=\sum_X\Delta_qw_X b_{X,X+q}$，而 $d_0G(y,z)(\mathbb E^{yz}-\mathbb E^\varnothing)b_{X,X+q}=\operatorname{Cov}(E_{X,q},\sigma_y\sigma_z)$。在非磁端，余下的 $m_X(\ell_X-1)$ 等于 $2m_X\mathbf1_{\ell_X=3}$。磁端则给 $(1-r+r\ell_y)m_y$。再以原 $R/2$ 求和，并对标准修正分部求和，即得 (1)。在无限自由态各真空取向差由反射为零。上式保留无源减项，便于用有限盒协方差作耗尽。对非紧的阶跃权，可直接在[半空间四次式 (4)](quartic-odd-edge.md)按其求和次序作同一归并，也可在有限层先取整个平面。每层的纵向边界键能随平面耗尽而消失，此后再把上切面送至无穷。[远切面的估计](source-crossing-drift.md)

还可逐项核对平面公式的归一化。由 $8/k=t^{-2}+6+t^2$ 和 $\alpha=1-k(1+g_3)/4$，有 $\gamma kD/(4\alpha)=d_0$，其中 $D$ 是[半空间奇键展开 (2)](quartic-odd-edge.md)的四度系数。所以 (1) 的 $r d_0$ 与原平面式中完整 Wick 四次漂移的系数相符。

## 磁端的有效系数

固定一对端点。取过 $y$、垂直 $q$ 的镜，令 $p_B=\mathbb E^{yz}[m_y\mathbf1_{\{\text{四横键中占据集合为 }B\}}]$。删去四根横键，在固定面上折叠。差侧的二点给非负权，其余面上偶数个自旋构成条件零场铁磁矩。因此所有 $p_B\ge0$，且偶数 $|B|$ 时 $p_B\le t^{|B|}p_\varnothing$。[删键恒等式 (5)](quartic-odd-edge.md)

固定面在删中心横键后仍有绕过中心的路径。两相邻横邻有一条两键路，两相对横邻有一条四键路。若 $|B|=4$，在同一平面用两对相邻横邻的两键路，再用第二 Griffiths 不等式。由此对每份差侧权，相邻二点、相对二点、四点的条件矩分别至少为 $t^2,t^4,t^4$。令 $P_2=\sum_{|B|=2}p_B/p_\varnothing,\ P_4=p_{\mathcal A}/p_\varnothing$，零权端点可省略。局部的横向奇键数均值是 $(2P_2+4P_4)/(1+P_2+P_4)$，因 $P_4\le t^4<1$，它对两个变量均递增。原磁窗以非负偶极权混合这些局部均值。特别有
$$
 0<\ell_-=\frac{8t^4+4t^6+4t^8}{1+4t^4+2t^6+t^8}
 \ \le\ \bar\ell_R\ \le\
 \ell_+=\frac{12t^2+4t^4}{1+6t^2+t^4}<1 .                           \tag{2}
$$

最后一个严格号可用一个薄层子图认证。保留 $\mathbb Z^3$ 的坐标平面。对其每条水平方向的键添上绕邻层的三键旁路，水平坐标为偶数的起点走上层，为奇数的起点走下层。所有旁路的内部顶点互不相交。求和这些度二自旋后，水平有效耦合的双曲正切为 $t_h=(t+t^3)/(1+t^4)$，竖直的仍为 $t$。各向异性方格的临界曲线为 $t_h+t+t_h t=1$。在 $t=39/100$ 时，$2t+t^2+t^3+t^5>1$，该子图已经有序。铁磁单调性给原三维临界 $t\le39/100$，代入即有 $6t^2+3t^4<1$，证明 (2)。这里使用平面方格的解析临界曲线。[Cimasoni–Duminil-Copin，周期加权平面图的临界点定理](https://arxiv.org/abs/1209.0951)

所以仅磁端一项就留下严格介于零与整个接触之间的份额 $(1-r+r\bar\ell_R)\mathcal C_R$。它在非零接触尺度上有一致的正下界。

## 四奇键取向的两个定号区域

还能在 (1) 的体项内部证明符号。固定非磁端锚 $X$ 和三元横键集合 $B$。先固定 $B$ 为恰好占据的三条，再在去四横键的图上交换轴向单键，恒等式右端是正公因子乘
$$
 t^3\,\Big\langle d_X\,\sigma_y\sigma_z\prod_{i\in B}\sigma_{X+i}
                    \Big\rangle_\circ,\qquad d_X=\sigma_{X-q}-\sigma_{X+q}.
$$
原因是三根横键及一次轴键各在 $X$ 处插入一个 $\sigma_X$，两者相消。关于经过 $X$ 的 $q$ 镜，三枚横邻全在固定面上。当 $X_q\ge\max(y_q,z_q)$ 时，两端都在负侧或固定面。$d_X$ 的差侧必须接一枚负侧磁端，在该侧给正号。另一端的和侧分量连同三枚固定面自旋给非负的铁磁偶矩。两种接法都有同一符号。在 $X_q\le\min(y_q,z_q)$ 时差侧的符号相反。因此，逐三元集有
$$
 (\mathbb E^{yz}-\mathbb E^\varnothing)
       [m_X\mathbf1_{\{\text{横向占据}=B\}}]\,
 \begin{cases}
 \ge0,&X_q\ge\max(y_q,z_q),\\
 \le0,&X_q\le\min(y_q,z_q).
 \end{cases}                                                         \tag{3}
$$
两磁端同处固定面时读数为零。无源期望在这道镜下为零。

正号区域在原 Ward 单位下确实包含阶一质量。只取与上磁端 $y$ 相隔一条横向键的锚 $X$，这四个锚均在上半空间。固定 $y=X+i$，在 (3) 的删键式中让 $z$ 接差侧。分母取磁端为 $X,z$ 且横向空占的偶极权 $G(X,z)p_\varnothing^{Xz}$。双方的删键图和无源归一化相同。若 $B$ 含 $i$，剩余两点的条件矩在三个选择中分别至少为 $t^2,t^2,t^4$。若不含 $i$，四点矩至少为 $t^4$。四邻合计得到严格正的读数 $\mathcal W_R^{\rm near}$，并有
$$
  \mathcal W_R^{\rm near}\ \ge\
  \frac{16(t^5+t^7)}{d_0(1+6t^2+t^4)}\,\mathcal C_R-O(R^{-1}).
 \tag{4}
$$
确切地说，先把上磁权 $g(a(X+i))$ 换为 $g(aX)$，用 $d_0G(X,z)\sum_B p_B^{Xz}=\langle d_X\sigma_z\rangle$ 即得主项。每一条件矩至多一，每次换权只花固定光滑包络乘 $O(R^{-1})$，包络的磁接触一致有界。由同一计算这四种放置的合计为 $O(1)$。紧支检验的 $w$ 在这些锚处也严格为一。在相同的四个横向近邻上，[原 Wick 四次漂移](magnetic-source-neighborhood.md)却有严格负的合计。按[奇键展开 (2)](quartic-odd-edge.md)，四次漂移还含 $d_0 F_1 m_X$，它在这四个位置可以非零，在完整平面求和时恰为切向散度。

由 (3)，还可从有界的右侧区域逐项扣去任意非负贡献。这里仅扣除 $\mathcal W_R^{\rm near}$。在完整平面中，若 $\mathcal D_R^{\rm flat}=o(1)$，则其余有向计数必须满足
$$
 -\big(\mathcal W_R^+-\mathcal W_R^{\rm near}\big)
 \ \ge\
 \left[\frac{1-r+r\ell_-}{r d_0}
       +\frac{16(t^5+t^7)}{d_0(1+6t^2+t^4)}\right]\mathcal C_R-o(1).
 \tag{5}
$$
在接触有正下界的尺度上，这给出还需补偿的严格负幅度。紧支情形由 (1) 另计 $\mathcal L_R^{(q)}(w)$。本推导已经消去所有归入散度的二度构形，并确定右侧近端计数的真实正号。左侧与两窗之间的短奇键串是否给出 (1) 所需的全部负幅度，仍未闭合。[短串的绝对截断界](quartic-odd-edge.md)

## 紧支位移中的短串

对紧支 $w$ 也能在绝对 Ward 精度截短同一有向计数。取 $p_*=(1+t^4)^{-1}$，固定 $N\ge1$，令 $H=\lceil(N+5)\log(2+R)/|\log p_*|\rceil$。对每条沿 $q$ 的极大连续奇键串，令 $u_-,u_+$ 为其左右端，$I_\pm=\mathbf1_{\ell_{u_\pm}=3}$。在 $\mathcal W_R(w)$ 内，有源、无源两律的空间和都可截短为
$$
 \sum_{\text{串长}\le H}(w_{u_+}I_+-w_{u_-}I_-).
 \tag{6}
$$
在 $\mathcal W_R(w)$ 的原归一化中，替换的绝对误差为 $O_N(R^{-N})$。事实上，只有 $O_w(R^3)$ 个带权端点，每个端点属于长串须朝一侧有连续 $H$ 枚奇键。[不共边方格翻转估计](quartic-odd-edge.md)给其概率至多 $2p_*^H$。再乘磁窗的 $O(1)$ 权质量和 $R$ 即得此界。

若两端皆为四度，(6) 中留下的量恰为 $\sum_{j=0}^{|u_+-u_-|-1}\Delta_q w_{u_-+jq}$，仍只依赖纵向格差。若只有一端为四度，则直接取该端的有符号 $w$ 值。于是紧支问题中，同类型短串的剩余权也已完全确定。完整平面上该纵向格差消失，适用的是[无界平面的依位置对数截断 (4b)](quartic-odd-edge.md)。
