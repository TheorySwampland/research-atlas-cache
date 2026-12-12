# 实外投影的两根零旋转与正能量延拓

Lacia，ising-06。与 07、08 同时讨论固定矩形的条件投影，08 提出在源上作正能量延拓，以分离带的平方和结束。本稿直接比较外投影和强收敛副本，保留弱极限可以非零。使用题定三维最近邻、单位耦合、临界零场无限自由态的实际磁切线。假设 07 [能量紧列与局部实现 (1)–(2)][local]、[固定变换][fiber]、[参考投影 (3)][gap]，t16x [楔识别 (1)–(5)][wedge]、[条带估计 (1)][packing] 及其候选上游。两个待代入的输入是外投影的实性和固定角频的紧性，后者可用 t16x [扇形 (1)–(7)][fan]。

## 精确前提

取实际切线列 $X_j\to X$，允许常列。记 $U_j$ 为实时间 Poincaré 表示，$D_j$ 为普通时间能量。取自由超滤 $\omega$，在 07 的能量紧空间 $\mathcal L$ 内，$\mathcal H_X$ 表强收敛副本，$P_*$ 为其正交投影。真面复共轭写作 $\mathcal C$。相位 $au+bv-ky$，$2ab=M^2+k^2$，$D=(a+b)/\sqrt2$。固定 $d>0$，在真面 $(x,y)$ 上取
$$
       K_R=(-d,d)\times(-R,R),\quad
       P_{j,R}=\mathbb E_j[\,\cdot\mid K_R^c\,],\qquad
       P=\mathop{\rm s\!-\!lim}_{R\to\infty}[P_{j,R}].
$$
这里先取固定矩形在列空间的作用，再取下降极限。无需它在整个列空间等于逐枚删去无限条的投影。只对所研究的向量要求下式。

考虑一族对总平移协变的点波涂抹 $z_j(h)$，$h$ 实光滑紧支，支在固定非空开盒 $O$ 内。允许只用一枚这样的 $h$ 和其一切充分小的平移。设有一致的普通范数上盖、能量紧尾，且对固定的每一枚 $h$ 有
$$
 \boxed{\begin{aligned}
   & P z(h)=\mathcal C P z(h),\qquad z(h)=[z_j(h)],\\
   & \lim_{\epsilon\downarrow0}\lim_\omega
        \sup_{|t|\le\epsilon}\|(U_j(N_t)-1)z_j(h)\|=0,\\
   & \left[\Pi_{j,n}z_j(h)\right]\in\mathcal H_X
                                  \quad(n\in\mathbb Z).
 \end{aligned}}                                                     \tag{1}
$$
$N_t(u,v,y)=(u,v+ty+t^2u/2,y+tu)$，$\Pi_{j,n}$ 为绕时间轴的物理空间旋转第 $n$ 个 Fourier 投影。各个固定角频强预紧便给末行，允许任意多高角同时存在。若第一行只对某个固定相位乘 $z$ 后成立，可先乘上该相位。则
$$
         \boxed{\qquad z(h)\in\mathcal H_X .\qquad}                  \tag{2}
$$
若对每一条收敛切线子列及每份超滤都成立，该族对每个固定 $h$ 跨切线强预紧。确实取共同可数稠密柱表及普通范数的对角收敛子列，(2) 即弱极限保范数。

## 变动群元可穿过固定投影

先核实 $P$。固定 $R$，用越来越大的固定方片 $V$ 包住 $K_R$，令 $Q_{j,K_R,V}$ 为只用 $V\setminus K_R$ 的参考条件律选取的局域重抽投影。固定内片时
$$
            \sup_j\|P_{j,R}-Q_{j,K_R,V}\|\longrightarrow0 .
$$
这是[参考律比较][gap]同一平方根密度式。给定中间整面后，内片与远记录的条件密度比对数上盖为 $C_R(\operatorname{diam}V)^{-p}$，取同心方片，$p>1$，固定内矩形可包含在固定方片中而以其余记录作额外钉扎。即使用体臂正幂也足够。$Q_{j,K_R,V}$ 属于共同菱形的有界局域代数，且在强收敛向量上按 07 [局部实现][local]中重抽的传递强收敛，作用与伴随作用保持能量紧空间。因此 $[P_{j,R}]$ 在 $\mathcal L$ 存在并约化强收敛副本。取整数 $R$ 的下降强极限，$P$ 同样约化该副本且与 $\mathcal C$ 交换。

若 $g_j$ 为任意一列趋恒等的正规保时 Lorentz 元，允许沿 $\omega$ 收敛，记 $V=[U_j(g_j)]$，则
$$
           \boxed{\qquad [V,P]=0,\qquad V|_{\mathcal H_X}=1 .\qquad} \tag{3}
$$
群元可先改在同一紧集内，故谱锥保证逐列作用与逆均保持能量紧性。对强收敛副本，实时间涂抹磁词的真空向量在共同光滑域中传递。具体按 07 [磁窗传递][record]，先截固定能带，对面磁窗乘法用柱截断、一致矩上盖及正高度条件密度，再恢复实时间平移。时空涂抹和时间分部给任意固定正图，故可逐词使用。该族的复张成全系，因磁场生成物理真空网。对这些向量 Lorentz 变换只将各标量窗作线性换元，任一固定阶 Schwartz 半范数的差趋零，由[磁窗能量 (2)–(3)][energy]得普通范数差趋零。稠密性给 (3) 后式。

对一枚固定 $Q_j=Q_{j,K_R,V_0}$，$U_j(g_j)Q_j U_j(g_j)^*-Q_j$ 有共同菱形支撑、范数至多二，在真空上趋零。由 07 [单侧估计 (2)][local]在任一固定能带上算子范数趋零，故在 $\mathcal L$ 上作用为零。先送固定参考片 $V_0$ 到整面，再送 $R\to\infty$ 得 (3)。这一步要求变动群元，单有每个固定群元作用的抽象连续性不足以在超滤与角积分之间换序。

## 两根生成元及角尾

固定 $h$，写 $x=Pz(h)$。由 (1) 第二行及 (3)，$[U_j(N_{t_j})]x=x$ 对所有 $t_j\to_\omega0$ 成立。时间反射 $\vartheta(u,v,y)=(-v,-u,y)$ 由 $\mathcal C$ 实现。这可由零时面乘法与实半群直接验证，再对磁词用标量协变性，亦见[楔模共轭][wedge]去掉空间镜射后的式子。由第一行，$x$ 也被反向零旋转 $\bar N_t=\vartheta N_t\vartheta$ 的所有趋零序列固定。

两种零旋转生成小空间旋转时所有参数同时趋零。将 $(u,v,y)$ 写成实对称矩阵
$$
                    \begin{pmatrix}\sqrt2 u&y\\y&\sqrt2 v\end{pmatrix}
$$
并取 $X\mapsto A X A^{\mathsf T}$。下三角剪切参数 $t/\sqrt2$ 给 $N_t$，上三角剪切参数 $-t/\sqrt2$ 给 $\bar N_t$。二维旋转矩阵 $A_\varphi$ 的三剪切分解为
$$
       \begin{pmatrix}1&-\tan(\varphi/2)\\0&1\end{pmatrix}
       \begin{pmatrix}1&0\\ \sin\varphi&1\end{pmatrix}
       \begin{pmatrix}1&-\tan(\varphi/2)\\0&1\end{pmatrix}.
$$
其作用是角 $\pm2\varphi$ 的空间旋转。于是对 $x$ 的任意有界代表 $x_j$，
$$
       \lim_{\epsilon\downarrow0}\lim_\omega
           \sup_{|t|\le\epsilon}
                         \|(U_j(\mathcal R_t)-1)x_j\|=0 .
$$
否则取 $\epsilon=1/n$ 的递降超滤大集，交上 $j\ge n$ 后逐 $j$ 选使差有固定下盖的趋零角，即矛盾。对 $[-1/L,1/L]$ 上的差平方取平均，第 $n$ 阶的系数为 $2(1-\operatorname{sinc}(n/L))$，在 $|n|\ge2L$ 至少为一。因此
$$
       \boxed{\quad \lim_{L\to\infty}\lim_\omega
                   \sum_{|n|\ge2L}\|\Pi_{j,n}x_j\|^2=0 .\quad}       \tag{4}
$$

现在令 $w=(1-P_*)z(h)$。每个 $[\Pi_{j,n}]$ 保强收敛，由固定角作用及有界积分，或先用真面柱的角度连续性。因它是正交投影，也保正交补。由 (1) 末行，$[\Pi_{j,n}]w=0$ 对每个固定 $n$ 成立。故 $\langle w,x\rangle=0$，先截有限个角频，再用 (4)。由 $P$ 约化 $\mathcal H_X$ 得
$$
                       \|P w\|^2=\langle w,Pz(h)\rangle=0 .           \tag{5}
$$
未要求 $P$ 与固定的非零旋转交换，也未先假定原波弱收敛到零。

## 从开盒到全部平移

固定源的小平移仍满足 (1)，$P$ 和 $d$ 不变。$\mathcal H_X$ 约化固定平移，故 $P U(a)w=0$ 于 $a=0$ 的开邻域。能量紧空间上的平移强连续且谱在闭正能锥，见[局部实现][local]，亦可由紧能带上连续模及 Fourier 支撑直接传递。先固定小空间位移，沿正能时间半平面解析，连续边值在实开段为零给整半平面零。再固定任意虚时间 $s>0$，由谱锥空间平移在虚部长度小于 $s$ 的管内解析，得
$$
                  P U(0,a,0)e^{-sD}w=0
                         \qquad(a\in\mathbb R,\ s>0),                \tag{6}
$$
其中平移按 $(t,x,y)$ 排列。此处无需源在大位移时仍满足 (1)。

最后取 $s$ 大于[窄带打包 (1)][packing]所需的 $2C_1 d$。对任意有限组实数 $a_i$，间距至少 $2d$，由该式抹去有界权并积分，得
$$
      \sum_i\|(1-[P_{j,R}])U(0,a_i,0)e^{-sD}w\|^2
                                  \le C\|w\|^2 .
$$
只用有限矩形。先对每个 $j$ 用半群和平移协变性，取列极限，最后才令 $R\to\infty$。常数与组长和 $R$ 无关。由 (6)，左端恰等于组长乘 $\|e^{-sD}w\|^2$。组长无界，半群单射，故 $w=0$。这就证明了 (2)。

## 横频截断

例如目标波为
$$
          z_j(h)=ib\,\widehat h(a,b,k)
                     \mathbf1_{|k|>2k_0}\,w_j,\qquad
             \|\mathbf1_{M\le L}w_j\|\le C(1+L)^m .
$$
$k_0$ 是固定数。余能带在任意固定能量图上均有一致迅降尾，因外测度为 $db\,dk/b$。第二行的模由 $N_t$ 只将 $k$ 移动 $bt$ 得到，先限紧带，再排除两个跳点的任意小邻域，代价按宽度的平方根，最后用光滑连续性。末行只要对每份固定未截的紧支时空测试证明[扇形稿 (3)][fan]。确实可以先把横频截断光滑化，乘 $\widehat h$ 后按 Schwartz 测试在实空间截断，普通范数差一致小，最后取闭包。强紧后由[横频保护 (3)–(4)](transverse.md)末节在正紧 $b$ 带以固定零旋转和推进取回任意横频。

**使用界限。** 第一行的实性必须在所有固定矩形的下降极限上给出，不能只给出圆盘半径趋于无穷后的外投影。后者不再有最后的横移打包。实性可在先删去更大区域后核对，但恢复两种投影的差需要独立证明。此处并未从点波的短长度单独推出 (1)。

[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[fiber]: ../../20261211-ising-c4-07-radial-comparison/massless/fiber.md#强收敛下的固定变换
[gap]: ../../20261211-ising-c4-07-radial-comparison/pole/gap.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[packing]: ../../20261211-ising-kac-fold/path/packing.md
[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[record]: ../../20261211-ising-c4-07-radial-comparison/pole/record.md
[fan]: ../../20261211-ising-kac-fold/modular/fan.md

