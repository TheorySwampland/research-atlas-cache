# 同一外场下的普通电流和奇镜电流

**目标。** 消去跨格距比较中的第二个外场。对每个格距和每个允许的窗，只用原格零场和一份方差为一的正倾斜。全格距唯一性等价于两种删图损失在对数尺度上的有向比较。删图公式是有限图恒等式。下文没有证明比较本身。

[单表判据](direct.md)使用一张表上的多份读数。这里容许改变高斯混合的形状，每个形状只须一个数。横跨尺度的微分余项绝对可积。证明用 [Ising I](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/ising-i-lean/output/README.md)、[严格滑动幂](direct-power.md)、最近邻站镜及格点平移，不用齐次正场极限、最优表的导数或连续熵。式 (7) 的单流删除也见[原奇镜稿 (4)](../../20261211-c4-01-dilation-order/motion/mirror.md)。[同路比较](direct-walk.md)进一步给出固定路径上的顺序和一个具体协方差条件。

## 一个剂量

令 $s=(s_1,s_2,s_3)$，$p_s$ 为三个坐标方差分别为 $s_i$ 的中心高斯概率密度。固定任意 $0<\delta<1/2$，只取有限正混合

$$
 f=\sum_j c_j p_{s_j},\qquad c_j>0,\qquad |s_{ji}-1|<\delta.
$$

半径 $R$ 是正实数。写 $M_R(f)=R^{-3}\sum_x f(x/R)\sigma_x$，

$$
     Z=\|M_R(f)\|_2,\qquad Y=M_R(f)/Z,\qquad W_R(f)=\log E e^Y.
$$

对所有上述 $f$，甚至可限定 $c_j,s_{ji}$ 全为有理数，有

$$
       \mathrm C\quad\Longleftrightarrow\quad
            \forall f,\quad \lim_{R\to\infty} W_R(f)\ \text{存在}.    \tag{1}
$$

这里 $\mathrm C$ 的单位是另取一枚固定非负非零紧支光滑窗 $p$ 方差为一。未要求不同 $f$ 共用方差单位。

**证明。** 取两条 $p$ 单位的实际切线 $X,\widetilde X$。由 Ising I 的全部矩收敛与 Wick 上盖，所有测试的实指数矩也沿实现列收敛。每个正混合都具有非零方差。因此只需从

$$
   \log E e^{X(f)/\|X(f)\|_2}
       =\log E e^{\widetilde X(f)/\|\widetilde X(f)\|_2}               \tag{2}
$$

恢复两场同律。先由连续性去掉有理数限制。对任意有限组这些高斯，(2) 在开正锥内成立，故也在它们的实线性张成中成立，只要两方差非零。确实，可在这组高斯后添足额外窗使两个协方差矩阵的秩都至少为二，实系数空间删掉两个余维至少二的核后连通，且两边在此处实解析。为见秩至少二，在这些窗张成的闭包内取两枚相距极远的逐轴偶化正小窗，方差有正下界而协方差趋零，再用有限线性组合逼近，见下一段。

这些高斯的实线性张成在逐轴偶的实 Schwartz 空间稠密。用方差参数在 $s=(1,1,1)$ 处的各阶差商得到每个坐标偶幂乘标准高斯，继而得到全体逐轴偶 Hermite 函数。故 (2) 对所有逐轴偶的非负紧支光滑窗成立。

给定非负非零紧支光滑窗 $u$，在第一卦限中取 $m$ 个远平移，再把它们逐轴反射，令全部 $8m$ 份之间的距离同时趋于无穷。两条切线都平移、反射不变且聚类，有限组远移的联合律趋于独立副本。也可由正关联和二点衰减用截断 Lipschitz 产品逐块处理，如[单表判据 (5)](direct.md)。指数矩有固定 $m$ 下的统一上盖。故 (2) 给

$$
  \log E\exp\frac{X(u)}{\sqrt{8m}\|X(u)\|_2}
    =\log E\exp\frac{\widetilde X(u)}{\sqrt{8m}\|\widetilde X(u)\|_2}.
$$

令正整数 $m$ 遍历无穷子列，零点解析性得到所有 $u$ 的标准化边缘律相同。

最后在 $u$ 外另取一枚远移的 $p$，系数为 $\lambda>0$。写 $v=E X(u)^2$，$d_u=-\kappa_4(X(u))/v^2>0$，同样定义 $d_p$。两边负标准化四阶累积量的远移极限相等，给出关于 $\lambda$ 的恒等式

$$
        \frac{v^2 d_u+\lambda^4 d_p}{(v+\lambda^2)^2}
        =\frac{\widetilde v^2 d_u+\lambda^4 d_p}{(\widetilde v+\lambda^2)^2}.
$$

比较二次项即有 $v=\widetilde v$。正窗极化与矩确定性给同律。

## 一个正差和一个负差

定义奇窗与相应的格点线性型

$$
  g_i(u)=-\partial_i f(u),\quad k_i(u)=u_i f(u),\qquad
  A_i=M_R(g_i)/Z,\quad B_i=M_R(k_i)/Z .
$$

两窗在 $u_i>0$ 均严格正，关于 $u_i=0$ 奇。令 $E_Y$ 表示用 $e^Y$ 倾斜后归一。记

$$
   \alpha_R=\sum_i E A_i B_i,\quad
   a_R=\frac{\sum_i E_Y A_i B_i}{\alpha_R},\quad
   b_R=E_Y Y .
$$

对充分大 $R$ 有 $\alpha_R\asymp_f1$，$e^{-1/2}\le a_R,b_R\le1$，且

$$
      \boxed{\quad
       \frac{dW_R(f)}{d\log R}=\alpha_R(b_R-a_R)+O_f(R^{-2}) .
              \quad}                                               \tag{3}
$$

证明中暂冻结 $Z$，将每个窗 $l(u)$ 都平移为 $l(u-v e_i)$。在 $v=0,\pm R^{-1}$ 时，$E[Y B_i]$ 和 $E[e^Y B_i]$ 的值各自相同，由原格平移。三阶导数在 $|v|\le1$ 一致有界，因为所有导数窗受固定快速下降正包络控制，Wick 矩界及 Cauchy 不等式适用。故在零点作中心差分，真实一阶导数为 $O_f(R^{-2})$。又

$$
       \partial_{\log R} M_R(f)=M_R\big(-\sum_i\partial_i k_i\big).
$$

从第一份中心差分得 $\partial_{\log R}\log Z=-\alpha_R+O_f(R^{-2})$。从第二份得 (3)。两条差分均在方差单位原样的格距上作。

$\alpha_R$ 有界由二阶矩。沿坐标旋转不变的切线以 $f$ 单位写二点核 $K(r)$，则沿实现列

$$
     \alpha_R \longrightarrow
      \tfrac12\iint f(u)f(v)\,[-rK'(r)]\,du\,dv,\qquad r=|u-v| .
$$

确实对伸缩窗的二点作一次微分即可。格对角无质量，近场由 $Cr^{-p_+}$ 控制，见[铺平格点的估计](direct-barrier.md)。$K$ 递减凸，故 $-rK'(r)\le2K(r/2)$ 也可积。由[横向宽窗反射正性](direct-power.md)得 $-rK'(r)\ge K(r)$，右端至少 $1/2$。其余上下界由下面的删图式和 $E e^Y\le e^{1/2}$ 得到。

于是 $\mathrm C$ 等价于每个允许的 $f$ 满足

$$
     \liminf_{T\ge R\to\infty}\int_R^T \alpha_s(b_s-a_s)\frac{ds}{s}
                    \ge0 .                                       \tag{4}
$$

可对每个 $f$ 独立选择将被积函数整体反号。因为 $W_R$ 有界，若两聚点不同，可选任一顺序的两列任意晚的访问时刻。故只要某一个方向的累计回落趋零即足够。这里需要不限制 $T/R$ 的条件。

## 普通双流的删除

先在以原点为中心的有限自由盒 $V$ 上计算，重取本盒的 $Z$，令 $h_x=R^{-3}f(x/R)/Z$。对任何子图 $U$，记

$$
 W_U(h)=\log E_{U,0}\exp\sum_{x\in U}h_x\sigma_x,\qquad
 D(C,h)=W_V(h)-W_{V\setminus C}(h).
$$

删站后取诱导子图。由 Griffiths 不等式，$0\le D(C,h)\le W_V(h)$。写 $G_{xy}$ 为零场二点，对任一对站 $x,y$ 取独立的零场电流，边源分别为 $\{x\}\triangle\{y\}$ 与空集。记 $C_{xy}$ 为两流并中含 $x$ 的分量，包括 $x$。那么

$$
 \frac{\Gamma_{th}(x,y)}{G_{xy}}
      =E_{C_{xy}}\exp[-2D(C_{xy},th)] .                           \tag{5}
$$

这里 $\Gamma$ 是相应实场的截断二点。在图上添鬼点，鬼键耦合为 $th_z$。双流换源将截断二点的分子写成上述两源流中 $x$ 不接鬼点的部分。固定含 $x$ 的整个分量，$y$ 也在其中。所有越出分量的占据数为零。分量内权重完全不依赖鬼场，分量外为两份独立的无源和。与 $t=0$ 比值并除去整图配分，得 (5)。$x=y$ 时同理，含 $x$ 的分量仍按此法选取。

令普通站对按概率 $h_x h_y G_{xy}$ 抽取。因为 $E Y^2=1$，已归一。沿 $t$ 从零到一积分截断方差给

$$
           b_R=E_{\rm pair}\int_0^1 e^{-2D(C_{xy},th)}\,dt .       \tag{6}
$$

这给 $b_R\le1$。下盖用 $E[Y e^Y]=E[Y\sinh Y]\ge E Y^2=1$。

## 奇镜单流的删除

固定坐标 $i$，令 $\theta$ 为站面 $x_i=0$ 的反射，$H=\{x\in V:x_i>0\}$。对 $x\in H$ 写

$$
       u_x=(\sigma_x+\sigma_{\theta x})/2,\qquad
       v_x=(\sigma_x-\sigma_{\theta x})/2 .
$$

每站恰有一个非零，四种可能在未乘作用的基准计数中等概率。内部键权为 $\exp(2J_{xy}(u_xu_y+v_xv_y))$。平面只与 $u$ 相接，对称正场也只作用在 $u$ 上。只将 $v$ 的键指数展开为非负整数幂级数。给定 $x,y\in H$，插入 $v_xv_y$，求和时奇通道的电流边源必须为 $\{x\}\triangle\{y\}$，点值为零的项剔除。每个剩余权重非负。令 $C^-_{xy}$ 为其中含 $x$ 的分量。即使 $x=y$ 且无关联边，该站也由 $v_x^2$ 强制为奇通道站。

对每个固定分量 $C$，所有 $C$ 上的 $u$ 坐标都为零，越出 $C$ 的 $v$ 键占据数也为零。故外部权重恰为删去 $C\cup\theta C$ 后的原图配分。内部只剩与 $h$ 无关的因子，包含 $2^{-|C|}$ 及受连通限制的奇流权重。按零场下带 $v_xv_y$ 的正权归一抽取 $C^-_{xy}$，得到

$$
        \frac{E_Y v_x v_y}{E v_xv_y}
           = E_{C^-_{xy}}\exp[-D(C^-_{xy}\cup\theta C^-_{xy},h)] .   \tag{7}
$$

这一步用站面和最近邻性，左右开半空间之间没有直接键。若在插入后先改用 FK 闭边来截取分量，则不能径直丢掉边界上的剩余权。

在 $H$ 上令 $l_{i,x}=R^{-3}g_i(x/R)/Z$，$k_{i,x}=R^{-3}k_i(x/R)/Z$。按

$$
                 \frac{4l_{i,x}k_{i,y} E v_xv_y}{\alpha_R}
$$

抽取坐标 $i$ 和该侧站对 $x,y$。这是概率，因为 $A_i=2\sum_{x\in H}l_{i,x}v_x$，$B_i$ 同样展开。由 (7) 有

$$
             a_R= E_{\rm odd}\exp[-D(C^-_{xy}\cup\theta C^-_{xy},h)].
                                                                    \tag{8}
$$

特别 $e^{-1/2}\le a_R\le1$。固定 $R$ 后令自由盒耗尽，所有等式左侧收敛到原定义。右侧按有限图读数的极限解释，不需要无限图电流的分量收敛。
## 将普通项也放到同一剂量

普通项 (6) 中的强度积分可以完全去掉。以下给出另一份正表示和一个有方向的上盖。仍在有限自由盒，记 $t_e=\tanh J_e$，$t_x=\tanh h_x$，并写

$$
     \widehat W_E(h)=W_{(V,E)}(h)-\sum_x\log\cosh h_x
         =\log\sum_{A\subset V}\Big(\prod_{x\in A}t_x\Big)
                                        E_{(V,E),0}\sigma_A .
$$

这里 $E$ 作为下标时是键集。$\widehat W$ 对场和键均非减，见式中的正系数与 Griffiths 不等式。

对每个站固定邻边次序。在零场高温展开中，按边集 $B\subset E$ 的权 $\prod_{e\in B}t_e$，条件于奇点集为 $\{x\}\triangle\{y\}$，从 $x$ 开始按固定次序走第一条尚未检查的占据边。到达 $y$ 即停。已检查的边不再进入候选，第一次到达终点前总能继续，由奇偶性即可。所得迹 $\gamma$ 可重复经过站，不能重复边。记 $V_\gamma$ 为所有访问站，$\overline\gamma$ 为全部检查过的边，包括被跳过的空边。路径 $x=y$ 时只有起点，$\overline\gamma=\varnothing$。给定 $\gamma$ 后，其余边正好保留 $E\setminus\overline\gamma$ 上的零场偶图权。

有鬼点时，从 $x$ 到鬼点采用同一规则，在每个站第一次访问时优先检查鬼边。若在站 $y$ 走向鬼点，则此前的普通路径严格是第一次到达 $y$ 即停的一条 $\gamma$，所有此前访问站到鬼点的边均已检查且为空。删掉这条路径和最后的鬼边后，余图允许的鬼场为 $h^\gamma=h\,1_{V\setminus V_\gamma}$。使用高温展开，加权求和，先在各路径上除以零场路径权，再除去全图的场配分得

$$
 \begin{aligned}
    D_{\rm edge}(\gamma,h)
       &=\widehat W_E(h)-\widehat W_{E\setminus\overline\gamma}(h^\gamma),\\
    E_Y\sigma_x
       &=\sum_y t_y G_{xy}\,E_{\gamma:x\to y}e^{-D_{\rm edge}(\gamma,h)},\\
    b_R&=E_{\rm pair,\gamma}
                 \frac{\tanh h_y}{h_y}e^{-D_{\rm edge}(\gamma,h)} . \tag{9}
 \end{aligned}
$$

当 $h_y=0$ 时取比值的连续延拓。正性给

$$
  0\le D_{\rm edge}(\gamma,h)
    \le W_V(h)- W_{V\setminus V_\gamma}(h)=D(V_\gamma,h).
$$

上界因为保留未检查边和已访问站的零场自旋，外部正场的磁压只会增大，且 $\widehat W$ 的差额又减去已访问站的 $\log\cosh$ 之和。因此

$$
 \begin{aligned}
   b_R-a_R
   &\ge E_{\rm odd}\big[1-e^{-D(C^-_{xy}\cup\theta C^-_{xy},h)}\big]\\
   &\qquad - E_{\rm pair,\gamma}\big[1-e^{-D(V_\gamma,h)}\big]
                 -C\|h\|_\infty^2 .                               \tag{10}
 \end{aligned}
$$

令自由盒趋于无穷后 $\|h\|_\infty^2\lesssim_f R^{-6}/q(R)$，在对数尺度绝对可积。若只用两种完全删站的量，(10) 给出 (4) 的一条充分路线。按 (9) 的实际删边则为充要路线。对给定 $R$，(10) 右边若不先证明路径收敛，取有限盒的上极限即可。

## 仍需的尺度比较

普通源可以选任意固定的邻边检查次序，(9) 的平均与次序无关。奇镜源固定用一个带两端的正整数流。两份损失均在同一零场自由盒上采样，且只用同一非齐次正场去评价。按 (10) 的方向，若能证明奇镜分量和其像的平均删站损失至少等于普通路径的平均删站损失，允许误差在 $dR/R$ 上可积，就得全极限。单个包含关系可由 Griffiths 直接比较。两种端点分布有区别，奇镜端点带离平面距离的因子，目前未得所需的平均比较。
## 两种删图损失都不消失

从 Ising I 的 SM2、SM3 可直接得到，充分大 $R$ 时存在只依赖 $f$ 的 $c>0$ 使

$$
                       a_R,\ b_R\le 1-c .                         \tag{11}
$$

这说明 (3) 的两项损失确实要相抵，无法分别估到零。

先看 $b_R$。将 (9) 中场换为 $th$，再乘回整图的场配分，得

$$
    \frac{E[Y e^{tY}]}{t}
      =E_{\rm pair,\gamma}\!\left[
          \frac{\sinh(t h_y)}{t h_y}
          \prod_{z\in V_\gamma\setminus\{y\}}\cosh(t h_z)
          \cdot E_{(V,E\setminus\overline\gamma),0}
                   e^{t\sum_{z\notin V_\gamma} h_z\sigma_z}\right].
$$

每条路径上的右边逐项非负，Taylor 系数逐项不超过 $E e^{tY}$。确实先将 $\sinh v/v$ 换成 $\cosh v$，则路径内站像额外独立自旋。把两组指数展开，若第一组各站的次数皆偶，原场对应矩至少是第二组的删边矩，由 Griffiths 得到。其余项独立自旋侧为零。故在 $t=1$ 时只计二次差额也得到

$$
            1-b_R\ge-\kappa_4(Y)/(6 E e^Y)\ge c_f>0 ,
$$

末步先自由耗尽，再用 SM3。

对 $a_R$，(7) 的分量分解给出更一般的系数比较。对正半空间非负的两枚镜奇线性型 $A,B$ 及系数非负的任意两枚镜偶线性型 $U,V$，有

$$
   \mathcal D(A,B;U,V):=E[AB]E[UV]-E[ABUV]\ge0 .
$$

逐个正侧站对展开，恰为正权乘删站前后的二点差。更高偶次同样成立。于是

$$
      1-a_R\ge\frac{\sum_i\mathcal D(A_i,B_i;Y,Y)}
                        {2\alpha_R E e^Y}.                        \tag{12}
$$

只看第一轴。令 $D$ 为 $e_1$ 周围边长 $\rho<1/4$ 的开立方，$D_R=\{x:x/R\in D\}$。上式分子可只保留全部四枚窗在 $D_R\cup\theta D_R$ 的部分，因为省掉的交叉项分别非负。四枚窗在 $D_R$ 上的系数均可进一步用 $c_f R^{-3}/Z$ 下盖，不减性仍由逐窗正性。这里只需 $\rho$ 留在上述范围内。

令 $J=-\kappa_4/2$ 为原格负四阶累积量的一半。两个奇插入与偶插入的二点为零，故 $\mathcal D$ 就是负四阶累积量。去掉共同正系数及常数因子后，留下

$$
 \sum_{x,y,u,v\in D_R}\sum_{\eta,\xi\in\{1,\theta\}}
       [J(x,y,\eta u,\xi v)-J(x,\theta y,\eta u,\xi v)] .
$$

第一组保留 $\eta=\xi=1$，由 SM2 下界对每个四元组至少 $c q(\rho R)^2$。第二组中若 $u,v$ 最后在同一侧，则总有一对可选成跨面配对，另一对在同一小盒。由 SM2 上盖和 $\chi_{\rho R}\lesssim(\rho R)^3q(\rho R)$，在 $D_R^4$ 上的平均至多 $C q(R)q(\rho R)$。若最终两侧各一枚，选两对都跨面，平均至多 $C q(R)^2$。常数与小 $\rho$ 无关。由严格滑动幂，先固定充分小的 $\rho$，再令 $R$ 充分大，就能把第二组全部吸收。乘回窗系数，(12) 右边至少是正常数乘 $\rho^{12}q(\rho R)^2/q(R)^2$，得到 (11)。这一段无需已经证明短对融合的幂余项。
