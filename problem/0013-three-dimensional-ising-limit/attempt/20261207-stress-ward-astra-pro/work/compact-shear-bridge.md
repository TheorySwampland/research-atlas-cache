# 紧支剪切的桥边截断与两磁窗之间的符号

取精确临界最近邻三维 Ising 无限自由态，$a=1/R,\ A_R^2=R^3\chi_R$，$u_R=\chi_R/A_R$，保持原平移接触 $\mathcal C_R[v]$。对固定光滑紧支位移 $v$，标准通量的每个非对角分量均可用[磁性桥公式](cut-magnetic-bridge.md)测量。两源能位于切口同侧，也能与切口相邻。每张图中只保留从磁臂两端数起、切面顶点数最少的一批桥，舍弃部分在**完整紧支求和**后的绝对误差至多 $C R e^{-2\beta_c d}$。阈值 $d$ 只计切面顶点，不限制磁性分量在半空间内的直径。

## 任意源位置与切面权

固定法向 $i\ne q$，在两个相邻 $i$ 层间作切口。下层沿 $q$ 的每条正向边 $e=(u,v_e=u+e_q)$ 对应一个竖直面元。令
$$
 P_e=\sigma_u^-\sigma_{v_e}^+-\sigma_{v_e}^-\sigma_u^+ .
$$
设 $y,z$ 是物理源点，折回半图后记作 $\hat y,\hat z$。以下 $\eta_y,\eta_z$ 分别在物理点位于下侧时取 $+1$，在上侧时取 $-1$。先取关于该切口反射的有限自由盒。设 $G_\Lambda(y,z)=\langle\sigma_y\sigma_z\rangle_\Lambda$。半图两色电流的无色和记作 $m$，基础权 $w(m)$、无源归一化 $\mathcal Z$ 及 $E_h,O_h$ 如[双臂推导](cut-current-pairing.md)。每个分量 $D$ 记 $d(D)=|D\cap\Gamma|$，$\Gamma$ 为半图的边界层。只求和满足 $\partial m=\{\hat y\}\triangle\{\hat z\}$ 的图。对于 $\hat y\ne\hat z$，$M$ 表示含两根的分量。将以下权除以 $G_\Lambda(y,z)$ 即得概率律：
$$
 \frac{w(m)}{\mathcal Z}
 \left(\prod_{D\ne M}E_{d(D)}\right)
 \begin{cases}
   O_{d(M)},&\eta_y\eta_z=-1,\\
   E_{d(M)},&\eta_y\eta_z=+1 .
 \end{cases}                                                        \tag{1}
$$
两端分居不同颜色时，切面占据子集在 $M$ 中须为奇数；两端同色时须为偶数。其它分量均取偶数。两种选择正是原自旋两点函数的半图展开，使用同一原耦合。

只取删除全部重数后分开 $\hat y,\hat z$ 的边 $e$，称为磁性桥。沿磁臂从 $\hat y$ 到 $\hat z$，经过 $e$ 的方向与规定的正向一致时写 $s_e=1$，相反时 $s_e=-1$。切断后的两个分量各含 $d_y,d_z$ 个切面顶点。设 $\rho=e^{-2\beta_c}$ 并定义
$$
 b_e(m;y,z)=\frac{s_e}{2}
   \frac{\eta_y\rho^{d_y}-\eta_z\rho^{d_z}}
        {1+\eta_y\eta_z\rho^{d(M)}}                                  \tag{2}
$$
于磁性桥上，其余边取零。若 $\hat y=\hat z$，全部取零：两枚同侧重合自旋化为常数，异侧重合投影则给同一个实磁态在反对称键算符中的矩阵元。对任意实切面权 $w_e$ 都有
$$
 \frac{\sinh(2\beta_c)}4
 \sum_{e\parallel q} w_e\,\langle P_e\sigma_y\sigma_z\rangle_\Lambda
       =G_\Lambda(y,z)\,\mathbb E_{y,z}\sum_{e\parallel q}w_e b_e.    \tag{3}
$$
异侧公式见[完整切口](cut-magnetic-bridge.md)。核查同侧时，令两源均在下方，删桥后 $u$ 与 $\hat y$ 同分量，$v_e$ 与 $\hat z$ 同分量。记 $p=d_y-1,h=d_z-1$。在固定旧图上两种单步交换的带符号因子为 $(t/2)(E_pO_h-O_pE_h)$，$t=\tanh\beta_c$。在新图中对桥的奇重数求和，因子为 $\sinh(2\beta_c)E_{p+h+2}/2$。取比为 $(\rho^{d_y}-\rho^{d_z})/[2(1+\rho^{d(M)})]$。交换两臂反号，翻转上下两侧也反号，由此得 (2)。若一枚端点恰在 $u$ 或 $v_e$，源集照常取对称差，零长磁臂的切面根点仍计一次。这覆盖所有切片。

沿磁臂次序，同一 $d_y$ 至多对应一条切面磁性桥，$d_z$ 也如此。故对同侧和异侧及任意 $w$ 都有逐图界
$$
 \sum_{\min(d_y,d_z)\ge d}|w_e b_e|
                    \le \|w\|_\infty\frac{\rho^d}{1-\rho},\qquad d\ge1.   \tag{4}
$$
异侧的分母 $1-\rho^{d(M)}$ 由有限几何级数支付，同侧的分母更大。它控制丢掉的各桥项绝对值之和。

## 代回原紧支位移

使用[格点中心化双线性通量](double-reflection-split.md) $L_i^q$，其中已含原系数 $1/2$。在 $i\ne q$ 取 $w=\partial_i v_q$。对每枚面元，记 $\bar w_e$ 为四个顶点处 $w$ 的平均。沿用[对称通量展开 (1)](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/compact-symmetric-shear.md)，在本文原系数下恰有
$$
 \sum_x w(ax)L_i^q(x)=\frac B2\sum_{\Gamma,e}\bar w_e P_e.
$$
每个 $i,q$ 单独求和；$L_i^q=L_q^i$ 与原应变收缩一致。系数可由 $J_i^q/2=-B(\sigma_{x+q}-\sigma_{x-q})\sigma_{x+i}/2$ 对入边、出边及反演作平均得到。$P_e$ 真空均值为零。

定义 $\mathcal B_{R,d}[v]$ 如下：对每个 $i\ne q$、每层 $\Gamma$ 及每对实际磁端 $y,z$，将 (3) 右边的期望限于 $\min(d_y,d_z)<d$ 的项，使用 $\bar w_e$，再乘 $A_R^{-2} f(ay)g(az)$ 求和；不含系数 $-r$。$r=-2B/\sinh(2\beta_c)$ 为[已固定的配分比](flat-flux-calibration.md)。每个方向至多 $O(R)$ 层。两磁腿取绝对权后，$A_R^{-2}\sum_{y,z}|f(ay)g(az)|G(y,z)=O(1)$。因此切面面积无需进入误差。固定 $R$ 后，所用自旋期望和端点权均只涉及有限个点。可对各切口在各自反射对称的自由盒中求 (3)，先把全部局部自旋读数逼近到合计 $O(R^{-2})$，再用 (4)；有限体积两点受无限自由态上盖。这样定义的 $\mathcal B_{R,d}$ 无须先取非局部桥事件的无限体积极限。

取固定光滑紧支无散度位移或[双翼检验](shear-projection.md)。令 $E_{qq}=\partial_q v_q-\operatorname{div}v/3$，以原系数 $t_4$ 写无迹对角通量
$$
 \mathcal T_{\rm diag}[v]=
 \sum_{x,q} E_{qq}(ax)\operatorname{Cov}
        (L_q^q(x)+t_4 Q_q^{(4)}(x),\,F_f F_g).
$$
保留该协方差中的所有交叉配对，便有
$$
 \mathcal D_R[v]=\mathcal C_R[v]+\mathcal T_{\rm diag}[v]
                -r\,\mathcal B_{R,d}[v]+O(R\rho^d)+o(1).              \tag{5}
$$
式中 $o(1)$ 采用前文固定近根输入支付中心化误差和标准六次修正；对精确给定的中心化非对角通量，其独立截断误差只有 (4) 求和及有限盒逼近。取 $d=\lceil(1+\epsilon)\log R/(2\beta_c)\rceil$ 即得 $O(R^{-\epsilon})$ 的桥尾。对同侧源，两个切面顶点数相等的桥自行消失。这样在紧支检验的各切片都保留了实际磁端相对于切口的一侧信息。

## 两磁窗之间的符号

在一枚 $iq$ 面元的中心作两道垂直的过键中点反射，法向分别为 $i,q$。若 $y$ 位于左下象限、$z$ 位于右上象限（另一个坐标任意），则
$$
                         \langle P_e\sigma_y\sigma_z\rangle\ge0.       \tag{6}
$$
交换两枚自旋保持符号，把一对端点改放在另外两个相对象限则反号。这是对整个原自旋四点差的断言。

为证取双镜对称有限自由盒。将每个四站轨道按两镜的四个字符 $0,t,n,d=t+n$ 作归一化 $1/4$ 的离散 Fourier 变换，$t$ 为切向奇、$n$ 为法向奇。原变量为 $X_\alpha$，置 $Y_d=-X_d$，其它 $Y_\alpha=X_\alpha$。每站要么只激活一色，要么四色幅度都为 $1/2$ 且四符号之积为 $+1$。给定幅度，连接不同轨道的键是同色铁磁相互作用。跨镜的键连接同轨道的两个镜像站；对边轨道求和后是 $\sum_\alpha c_\alpha |Y_\alpha|^2$，只影响幅度权。故任一 $Y$ 符号单项式的未归一期望非负：逐键高温展开，对允许的站符号求和，每项给零或正数。这个证明同时处理两道过键镜。参照[两道过站镜的原四色分解](double-reflection-split.md)。

面元四角恰为一个轨道 $o$。逐配置 $P_e=-8Y_0(o)Y_d(o)=-8Y_t(o)Y_n(o)$。以右上象限为代表，左下外自旋的四色系数为 $(1,-1,-1,-1)$，右上外自旋为 $(1,1,1,-1)$（顺序 $0,t,n,d$）。$P_e$ 带字符 $d$，两个外色须配成 $(0,d),(d,0),(t,n),(n,t)$。以上四项的外系数均为 $-1$，乘 $P_e$ 的负系数后全部为正。自由耗尽得到 (6)。

特别取[上一轮的两枚正磁窗](flat-flux-calibration.md)，令面元中心的法向坐标与切向坐标分别严格介于两窗的相应投影之间。这是固定非空宏观区域。对支撑在该区内的非负平滑权，(6) 给整个剪切 $P_e$ 的正确方向；乘回 $B/2<0$，原生通量在这里对正接触作负贡献。在单切面取 $R$ 倍求和，或在固定体积取格点求和，均能估计同一区域的全连通部分。扣除 $P_e$ 的两个交叉配对后即为四点累积量差；以面元中心展开光滑单腿，两个对角线上的配对和常数与一次项相同，逐面元余项为 $O(a^2u_R^2)$。见[单腿导数估计](double-reflection-split.md)。因此以 $P_e$ 的正方向记，全连通部分的带权和至少为 $-C\chi_R/R^2$。沿 $\chi_R/R^2\to0$ 的尺度，任何该区域内的极限响应（若存在）对这些正测试非负。式 (6) 没有给出抵消阶一接触所需的正下界；条带外的方向差和 (5) 的对角读数仍须同时估计。

## 全连通差的幅度条件

在 (6) 的象限内还可精确标出扣除交叉配对时可能损失正号的项。令 $\mathscr A$ 表示所有轨道的四色幅度，$y',z'$ 是外端所在的轨道。记
$$
 U_\alpha=Y_\alpha(o)Y_\alpha(y'),\qquad
 V_\gamma=Y_\gamma(o)Y_\gamma(z'),\qquad
 K_\alpha=\mathbb E[U_\alpha\mid\mathscr A],\quad
 H_\gamma=\mathbb E[V_\gamma\mid\mathscr A].
$$
写 $\Delta\kappa_4=\kappa_4(a,d,y,z)-\kappa_4(b,c,y,z)$，其中 $a,b,c,d$ 依次是左下、右下、左上、右上四角（字母 $d$ 在此处表示顶点）。则
$$
 \Delta\kappa_4
 =4\sum_{\alpha+\gamma=t+n}
 \left(2\,\mathbb E\,\operatorname{Cov}(U_\alpha,V_\gamma\mid\mathscr A)
       +\mathbb E K_\alpha\,\mathbb E H_\gamma
       +2\operatorname{Cov}(K_\alpha,H_\gamma)\right).              \tag{7}
$$
这里 $K_\alpha,H_\gamma\ge0$，条件协方差也非负。为核查系数，在 (6) 的四个有序外色对中，逐项以 $-8Y_\alpha(o)Y_\gamma(o)$ 替换 $P_e$，于是完整读数为 $8\sum\mathbb E[U_\alpha V_\gamma]$。对交叉配对，反射对称要求每条腿的两端同色。将四个角的字符代回两种交叉配对，系数恰为 $4$，得到 $4\sum \mathbb E K_\alpha\,\mathbb E H_\gamma$。局部配对项因 $\langle P_e\rangle=0$ 消失。

给定幅度，一个混合轨道可取三个自由符号，第四色是三者的积，纯色轨道只有一个自由符号。所有跨轨道铁磁键在这些变量中均为正系数乘以符号单项式。故对两个带非负幅度因子的符号单项式适用第二 Griffiths 不等式。可取两份独立条件副本 $s,s'$ 直接验证：协方差等于两观测副本差的乘积期望的一半。用 $(s+s')/2,(s-s')/2$ 展开，两观测的副本差与各相互作用的副本和均为非负系数多项式。逐键展开 Boltzmann 因子，各单项式对每对自由符号求和均为零或正。这就得到 (7) 的条件协方差下界。潜在的负项只来自随机幅度上的 $\operatorname{Cov}(K_\alpha,H_\gamma)$；控制这个量在宏观缓冲区的带权和，将直接加强全连通差的单边界。

不能仅凭两镜对称和正耦合消去这个负项。例如在自由 $2\times2\times3$ 方砖的中层取此面元，并取 $y=a,z=d$。因 $G(a,d)=G(b,c)$，四点电流开关式给出
$$
 \Delta\kappa_4
 =-2G(a,d)G(b,c)\,
   \mathbb P^{ad,bc}\bigl(a\not\leftrightarrow b\text{ 于两份电流之并}\bigr)<0. \tag{8}
$$
两份电流的源分别是 $a,d$ 和 $b,c$。写 $F=\langle abcd\rangle$，此处以顶点代其自旋。原读数为 $1-F$，交叉配对为 $1+G(a,d)^2-G(a,b)G(c,d)-G(a,c)G(b,d)$。由通常的四点开关恒等式，四点累积量为 $-2G(a,d)G(b,c)\mathbb P^{ad,bc}(a\leftrightarrow b)$；代回给 (8)。可将第一条对角连线引至上层，第二条引至下层，指定这两条不交的四键路径各重数一，方砖其余相邻边均为零。若 $M$ 是至少一端在砖内的边数，在包含此砖的任一较大自由盒中，该事件概率至少为 $\beta_c^8 e^{-2\beta_c M}$：砖外两份电流均可任取无源流，带源配分函数各至多为无源配分函数，恢复被删的 $M$ 条键至多花 $e^{\beta_c M}$ 于每份。故在原无限格上对这种接触放置也严格为负。面元与两枚源均有固定宏观缓冲时，(5) 的定量抵消和 (7) 的幅度协方差仍待估计。

有限图核对采用四点方格作半图，四点均属于切面。将两半沿法向相接得到八自旋立方体。直接穷举 $2^8$ 个自旋态，再将半图每条边的重数分成零、正偶数和奇数，以 $1,\cosh(2\beta)-1,\sinh(2\beta)$ 和公共因子 $2^{k-4}$ 枚举 $3^4$ 种边型。取 $\beta=0.05,0.2216546,0.6,1.2$，对每条指定切向键、全部 64 对有序物理端点比较 (3)。两侧的最大绝对误差分别小于 $4\times10^{-17}$（同侧）和 $9\times10^{-17}$（异侧）。在 $\beta=0.2216546$ 的同侧组，左边最大绝对值约为 $0.00485449$。
