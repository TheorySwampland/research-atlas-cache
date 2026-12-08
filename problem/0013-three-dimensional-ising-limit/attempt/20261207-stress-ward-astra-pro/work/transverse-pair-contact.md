# 含中心四次项中两类横邻对的半空间接触

在原来的两枚正磁窗上，取上端 $y$、下端 $z$，$z_q<y_q$，$q=e_1$；平面切口垂直 $n=e_3$ 并隔开两窗。记 $d_X=\sigma_{X-q}-\sigma_{X+q}$，$p=\sigma_X$。含中心的六组三槽为 $\{X,X+i,X+j\}$，横邻 $i,j$ 在 $q^\perp$ 的四点正方形上。分成四对相邻横邻和两对相对横邻，分别记作 $a,o$。$b_a,b_o>0$ 是[原四次展开](mesoscopic-bulk-coefficient.md)中相应的每组系数，$g_a=G(e_2+e_3)$、$g_o=G(2e_2)$。以 $\mathcal B_a^+,\mathcal B_o^+$ 记两类各自带原系数、原 $R/2$、按物理次序求和的完整上半空间 Wick 响应。则在每个足够大的合法格距上，
$$
 t^2 e^{-36\beta_c}\mathcal C_R
 \le \frac{\mathcal B_a^+}{4b_a}-\frac{\mathcal B_o^+}{2b_o}
 \le \mathcal C_R,\qquad t=\tanh\beta_c.                         \tag{1}
$$
分子各自包括六点全连通、两个磁端的所有 $(3+1)(1+1)$ 分裂。此差在整个上半空间求和后有严格符号，沿原非零接触尺度有阶一下界。若 $L_c>0$，中项等于 $c_{ao}\mathcal C_R+o(1)$，其中 $c_{ao}$ 是下面 (5) 的单个格上整层极限。

## 逐锚的 Wick 恒等式

把四枚横邻按 $c_1=\sigma_{X+e_2},c_2=\sigma_{X+e_3},c_3=\sigma_{X-e_2},c_4=\sigma_{X-e_3}$ 排列。令 $a(c)=\sum_{i=1}^4c_i c_{i+1}/4$（循环下标），$o(c)=(c_1c_3+c_2c_4)/2$，$P=a(c)-o(c)$。记 $O_a,O_o$ 为原两类局部 Wick 算符分别除以 $4b_a,2b_o$。平移镜使 $d_X$ 在局部 Wick 展开中没有收缩，$p$ 与每枚横邻的收缩相同。两类平均中每个 $c_i$ 出现的比例也相同。于是逐配置
$$
 O_a-O_o+(g_a-g_o)d_Xp=d_Xp P.                                      \tag{2}
$$
特别地，$P$ 在横邻和 $W\ne0$ 时为零。$W=0$ 时，若两枚正自旋相邻，$P=1$；若相对，$P=-2$。在 $d_X\ne0$ 且 $P\ne0$ 上中心的六邻和为零，故 $\mathbb E[p\mid\sigma_{X^c}]=0$。对任意两个不同的带标签磁端，(2) 右侧的有源矩在 $X\notin\{y,z\}$ 时严格为零，在 $X=y$ 时为 $\langle d_y P_y\sigma_z\rangle$，交换端点亦然。这给紧支检验的逐锚恒等式，左端的轴键差须按实际权保留。

在半空间内仅含 $y$。每个完整 $q$ 向切片上 $d_X p=E_{X-q}-E_X$，$E_X=\sigma_X\sigma_{X+q}$。沿[先平面后高度的耗尽](source-crossing-drift.md)，有限层盒的边缘有 $O(M)$ 项，每项在真空扣除后由两条跨磁端二点线给 $O_{y,z}(M^{-2})$。各类半空间和亦存在，由[局部星分解 (5)](fixed-root-cancellation.md)分别应用于这两个横向二面体不变族，只留下同一有限的切面通量和磁端项。因此 (1) 的中项精确等于
$$
 \frac{R}{2A_R^2}\sum_{y,z}g(y/R)f(z/R)\langle d_y P_y\sigma_z\rangle .  \tag{3}
$$

## 两个横向反射给严格正号

把 $y$ 作为原点。在横向平面上用两条对角镜，它们沿 $q$ 方向延伸。置 $M_+=(c_1-c_4)(c_2-c_3)$，$M_-=(c_1-c_2)(c_4-c_3)$，则 $4P=M_++M_-$。先看 $M_+$。横镜 $x_2+x_3=0$ 交换 $1,4$ 及 $2,3$；纵镜为 $x_q=0$。对这两道镜同时折叠。$d_y$ 取负 $q$ 侧，两个横差都取 $x_2+x_3>0$ 侧。外自旋因字符守恒只留下 $q$ 奇、横镜偶的投影，其取向在 $z_q<0$ 为正。两横差都在固定 $q$ 面，$d_y$ 在固定横面。所以对任何在两镜下成轨道变化的铁磁键，**未除配分和**的 $\langle d_y M_+\sigma_z\rangle$ 分子有非负的轨道耦合幂级数系数。

具体地，四点轨道作 $\mathbb Z_2^2$ 字符变换，把双奇坐标反号。等权自旋的单站单项式矩都非负：纯色时只余一个对称正负号，四色型的四个符号之积为正，只许全偶或全奇幂。二点轨道只含两个互斥的纯色，固定站只含一个。最近邻边不能跳过任一固定面；每个边轨道之和是两端共同字符的同色乘积之和，系数非负。两差、两磁端的四个标记都没有双奇色。逐边展开即得上述系数正性。这也处理了 $z$ 在横镜上的情形。[四字符折叠](compact-shear-bridge.md)

在固定 $q$ 面内保留两条镜像的两键路 $e_2, e_2+e_3, e_3$ 与 $-e_3,-e_2-e_3,-e_2$，删掉接触这六站的所有其余键 $J$，$|J|\le36$。删边集合保持两镜。删后这两条路成为独立分量，远磁端和 $d_y$ 仍在其外，故未归一分子里的 $M_+$ 给 $2t^2$。按刚证的正性添边可下界原分子。归一后将删图的磁腿连同配分比一起写回原态，得
$$
 \langle d_y M_+\sigma_z\rangle_G
 \ge 2t^2\left\langle d_y\sigma_z
              e^{-\beta_c\sum_{ij\in J}\sigma_i\sigma_j}\right\rangle_G
 \ge 2t^2 e^{-36\beta_c}\langle d_y\sigma_z\rangle_G .              \tag{4}
$$
最后一步可只沿 $q$ 折叠。删边指数完全取决于同号变量和标签，因为每条离开固定面的删边同其纵向镜像一起出现。给定这些变量后，$d_y\sigma_z$ 的条件均值是非负的差侧二点。因此可以在正期望中对指数逐配置取下界。同法旋转横镜得到 $M_-$ 的同一下界。另一方面 $P\le1$ 本身是固定面记录，以同一正期望给出 $\langle d_y P_y\sigma_z\rangle\le\langle d_y\sigma_z\rangle$。上述比较先在以 $y$ 为中心的对称自由盒中进行，再局部耗尽。将其代进 (3) 即得 (1)。

在正 Coulomb 分支，用[固定面偶极的逐点系数 (5)](odd-layer-amplitude.md)，
$$
 c_{ao}=b(dP)/b(d),\qquad t^2 e^{-36\beta_c}\le c_{ao}\le1.         \tag{5}
$$
远端在两窗间的最短距离发散，(3) 的权非负且原接触有界，故误差是绝对 $o(1)$。在弱分支 (1) 仍适用。此式固定了两类原四次读数的一个差；它们的共同部分、纯横邻四次和六次体项在完整 Ward 系数下的和仍待估计。

## 消去一个含原六次项的全半空间组合

取 $P_0=\mathbf1_{W=0}=(3-e_2(c)+3e_4(c))/8$，$e_j$ 是四横邻的初等对称多项式。$T=d p P_0$ 也仅有磁端接触。记 $\mathscr B[U]$ 为上文带 $R/2$ 的半空间读数，$\mathcal B^+=\mathcal B_4^++\mathcal B_6^+$ 为两阶的原总读数。标准 $q$ 向多极修正在这张半空间上求和为零。[原得分](shear-projection.md)为
$$
 Z=d(p-m)\cosh^2(\beta_c W),\qquad
 \mathscr B[Z]=\mathcal C_R,\qquad
 Z=d(Ap+BW)+B^{\mathrm{nat}}_4+B^{\mathrm{nat}}_6 ,
$$
其中在 $d\ne0$ 时 $m=\tanh(\beta_c W)$，$B=-r\sinh(2\beta_c)/2$。同样对 $T$ 逐槽改写为原态的 Wick 坐标，取 $I$ 为四横邻，$W_J$ 为位置集 $J$ 的原 Wick 积，$0$ 代表中心。所有四、六次项的和为
$$
 U=d\left[\tfrac38 W_{\{0\}\cup I}
 +\sum_{\{i,j\}\subset I}\tfrac{3G(k-l)-1}{8}W_{\{0,i,j\}}
 +\tfrac{3G(e_1)}8\sum_{J\subset I,\ |J|=3}W_J\right],\quad
 \{k,l\}=I\setminus\{i,j\}.
$$
这里的四次系数来自 $p e_2$ 的直接项及 $p e_4$ 的每一次单对收缩。双线性系数按剩一槽计算，$T=U+d(A_T p+B_T W)$，$A_T=\langle P_0\rangle$，$B_T=\langle p\,\partial_{c_i}P_0\rangle$；导数用多线性延拓。四个导数等权，直接对十六种横邻配置求和得
$$
 B_T=-\tfrac38\langle p\,\mathrm{sgn}(W)\mathbf1_{|W|=2}\rangle .
$$
令 $\nu=B_T/B$。取 $T-\nu Z$ 后，$dW$ 系数为零，余下的 $dp$ 沿完整切片望远镜。以 $H_R(P')=(R/2A_R^2)\sum gf\langle d_yP'_y\sigma_z\rangle$ 记与 (3) 同窗的磁端读数，便有全半空间精确等式
$$
        \mathscr B[U]-\nu\mathcal B^+=H_R(P_0)-\nu\mathcal C_R .       \tag{6}
$$
归一到原六次体项后，左端其系数为 $3/(4S^4)-\nu>0$，$S=\sinh(2\beta_c)$。事实上 $|B_T|\le3/8$，三键翻号配分比 $r\ge e^{-6\beta_c}$，所以 $|\nu|\le3e^{6\beta_c}/(4S)$。由[原耦合区间](source-exterior-deficit.md) $t<0.253$ 有 $e^{4\beta_c}<3$，即 $e^{2\beta_c}S<1$，得到所称的严格界。

$P_0$ 是固定面上的非负记录。在 $q$ 折叠的同号条件模型中四站的所有自旋取值均有统一正的条件概率下界：每个站的总相邻耦合至多 $12\beta_c$，逐站使用有限能量下界即可。这四个固定站不带差侧标记。因此当原窗 $\mathcal C_R>0$ 时，$H_R(P_0)/\mathcal C_R$ 一致位于 $(0,1)$ 的某个紧子区间。若 $L_c>0$，设 $c_{\rm bal}=b(dP_0)/b(d)$。由同一磁偶极极限，$H_R(P_0)=c_{\rm bal}\mathcal C_R+o(1)$。结合 (1)、(5)，得到一个含非零原六次项的全半空间绝对抵消：
$$
 \mathscr B[U]-\nu\mathcal B^+
 -\frac{c_{\rm bal}-\nu}{c_{ao}}
       \left(\frac{\mathcal B_a^+}{4b_a}-\frac{\mathcal B_o^+}{2b_o}\right)
 =o(1).                                                               \tag{7}
$$
系数只需近邻矩与两个固定面单磁偶极，独立于窗和 $R$。式 (7) 对两窗的六点、八点及其分裂按所示相对权一起成立。原 Ward 要求的相对权仍由 (6) 中的 $\mathcal B^+$ 给定，其共同切面剪切 $N_1$ 尚未校准。
