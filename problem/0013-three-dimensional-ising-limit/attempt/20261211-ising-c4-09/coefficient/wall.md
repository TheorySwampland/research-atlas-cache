# 弱环带上的解析归一与根表分割

沿用 [单门槛试验](threshold.md)、01 端 [壳算子 (2)–(4)](../../20261211-c4-01-dilation-order/terminal/annulus.md#以条件期望作壳间传递)、[逐壁估计 (9)](../../20261211-c4-01-dilation-order/rank/count.md#同时条件化与每张壁的总影响) 及其候选前提。本页的实质差别是各层误差只需**一致足够小**，无需沿层号趋零。归一时除去一条从常数一出发的参考解的标量积。

## 壁的选择与两端归一

固定读根的有限盘。以下可先在半径 $2T$ 工作，再在 $T$ 盘内取导。$L$ 是充分大但固定的模型常数。以同心立方壁为例，半径 $s_i\in[L^i,2L^i]$，整数层号可同时平移，切线单位与格坐标按 [01 端外壳稿](../../20261211-c4-01-dilation-order/terminal/annulus.md#选壳)。当前权为 $f$，$D(f)\le C_N$。设一段环带内，权的限制满足 $D\le\theta$。对固定层号 $i$，若半径从 $L^i/4$ 至 $4L^{i+1}$ 均落在该环带内，则可选 $s_i$ 使
$$
    \int_{\{L^i/4\le |x|_\infty\le 4 L^{i+1}\}}
          g(\lvert |x|_\infty-s_i\rvert)\,df(x)
                                   \le C_L\theta.                  \tag{1}
$$
按半径平均时 $g$ 的上指数 $\beta<1$，故每点代价至多 $C g(L^i)$，再用环带球质量上盖。对两场将两份费用相加选择。对内壁到外壁之间的壳取两端相应估计，必要时将 (1) 的内半径改为 $L^{i-1}/4$，常数仍只依赖 $L$。每行先固定有限层号表，选格壁近似后去掉格壁上的源，其在均方及磁荷方向导数上的误差可以逐行任取小量。每枚目标密度单独有界，故由壁距的可积性，格站取整不产生误差下限。

若在一段长度趋无穷的弱环带中取中间的连续若干壁，首末两壁距整个弱带两端的对数距离均趋无穷，则对第一张壁向内和最后一张壁向外的正边界总磁化费用各至多
$$
                             C_L\theta+o(1).                       \tag{2}
$$
近壁项用 (1)。内壁往内更远的部分用接线臂上盖 $C g(s_i)$ 乘总质量。属于弱带内的质量至多 $C\theta/g(s_i)$，内端深处的费用由总 $D$ 上盖和相隔层数按几何级数衰减。外壁往外更远的部分在半径 $r\ge 4s_i$ 的二分壳上用 [小壁磁化上盖](../../20261211-c4-01-dilation-order/rank/count.md#输入与几个基本事实) $C g(r)^2/g(s_i)$，乘该壳质量再求和，同样给 (2)。若只有自某一固定半径向外的弱尾，取充分远的第一壁也得到向内的 (2)，此时内端深处由固定半径内的质量上盖控制。

在这两端分别考虑内区源和外区源的角指数给定相应壁自旋的条件均值。若 $P_\delta(f)\le N$，$\delta$ 按 [单门槛稿的圆盘预算](threshold.md#哪些步骤只需一个门槛) 足够小，则各条件均值可除以一个与该壁自旋无关的无零全纯函数，归一后在 $2T$ 盘的上确界范数共同有界，零处为常数一。确实分别在内、外域按 [分盘稿 (1)](disk.md#全部删图共用同一套壁) 选壁，给定本来就要条件化的壁时只多一份实场增量。各余域到这张壁的磁化费用之和由 (2) 控制，因删弱只会减小正边界磁化。故原有壁的费用不增加，额外费用用 (2) 和增量引理吸收。边界条件的归一不带目标源，在零处除掉即可。无穷外域可先取有限自由宿主再耗尽，壁表在每个固定格宽下有限。

## 一段条件算子的秩一近似

记第 $i$ 层壁的零场边缘为 $\pi_i$，记
$$
   K_i(t)B=\frac{\mathbb E[B(\sigma_{W_i})e^{\mathrm it\sigma(w_i)}
                                     \mid \sigma_{W_{i+1}}]}
                   {M_{\rm free\ shell}(t w_i)},\qquad P_i=K_i(0).
$$
$w_i$ 为两壁间开壳源。自由壳分母在所取盘无零，由 $F(w_i)\le C\theta$ 及删图。按 (1)、[壳算子 (3)](../../20261211-c4-01-dilation-order/terminal/annulus.md#以条件期望作壳间传递) 以及相同的小实场增量法，
$$
  \|K_i(t)-P_i\|_{\infty\to\infty}\le \varepsilon,\qquad
      \varepsilon=C_{L,T}\theta,\qquad \pi_{i+1}P_i=\pi_i .
                                                                    \tag{3}
$$
预留格误差后用稍大的固定 $C_{L,T}$。在 $\pi_i B=0$ 的向量上，按 01 端 (4)，$\|P_i B\|_\infty\le C L^{-\alpha}\|B\|_\infty$。先取 $L$ 大使此常数小于 $1/16$，再取 $\varepsilon$ 足够小。

在初层 $a$ 取 $R_a=\mathbf1$，逐层置
$$
      e_i=\pi_{i+1}K_i R_i,\qquad
      R_{i+1}=K_i R_i/e_i,\qquad
      \mathcal K_i=K_i/e_i .
$$
有 $e_i=1+O(\varepsilon)$ 处处非零，$\pi_iR_i=1$，$\|R_i-\mathbf1\|_\infty\le C\varepsilon$。由 (3) 及零均值压缩直接归纳，例如在 $\|R_i-\mathbf1\|\le8\varepsilon$ 时 $|e_i-1|\le2\varepsilon$，去均值的分子至多 $8\varepsilon/16+4\varepsilon$。各量在 $2T$ 盘内全纯，$t=0$ 时 $e_i=1$。

对另一份有界初向量 $B_a$，记 $B_{i+1}=\mathcal K_i B_i$，
$$
          \phi_i=\pi_i B_i,\qquad V_i=B_i-\phi_i R_i .
$$
则有精确递推
$$
   \phi_{i+1}-\phi_i=\pi_{i+1}\mathcal K_i V_i,\qquad
   V_{i+1}=(I-R_{i+1}\pi_{i+1})\mathcal K_i V_i .
$$
因 $\pi_i V_i=0$，有
$$
 \boxed{\quad
      |\phi_{i+1}-\phi_i|\le C\varepsilon\|V_i\|_\infty,\qquad
           \|V_{i+1}\|_\infty\le \rho\|V_i\|_\infty,\quad \rho<1/2 .
 \quad}                                                            \tag{4}
$$
因此所有归一后的向量和标量都有共同上盖，横向余量在盘内按层数几何趋零。在较小的盘上所有固定阶导数都有同样的控制。这个归一不需要任何正根间距或相位预设。

## 从中点切开

设起点为 $a$、终点为 $b$、中点为 $m$，两段长度都趋无穷。内、外区的两个归一条件向量记为 $B_a,W_b$，按前节把 $B_a$ 送到 $b$。记 $\mathcal T_{bm}=\mathcal K_{b-1}\cdots\mathcal K_m$。则
$$
 \begin{aligned}
       A_-&=\phi_m,\\
       A_+&=\pi_b\big(W_b\,\mathcal T_{bm}\mathbf1\big),\\
       A&=\pi_b(W_b B_b)
 \end{aligned}
$$
分别是内半份、外半份及全窗角配分除以盘内无零因子后的函数。角源按中壁截断。因为给定各壁后最近邻壳内外条件独立，沿全链取条件期望得到最后一式。内半份在中壁取无场平均，外半份从中壁的常数一开始，故前两式也成立。三份原点均为一。

由 (4)，$B_b=A_- R_b+O(\rho^{m-a})$。把常数一作为第 $m$ 层新初值，初始横向差 $\mathbf1-R_m=O(\varepsilon)$。同一递推给
$$
          \mathcal T_{bm}\mathbf1=d R_b+O(\varepsilon\rho^{b-m}),
          \qquad d=\pi_b\mathcal T_{bm}\mathbf1=1+O(\varepsilon^2).
$$
故 $d$ 是无零全纯函数且有
$$
 \boxed{\qquad
       A-\frac{A_- A_+}{d}\longrightarrow0
                     \qquad\text{在较小盘上一致}.
 \qquad}                                                           \tag{5}
$$
所有函数可抽局部一致子列极限，原点值排除恒零。因此**全窗的极限根表为两半份的带重并**。这不需要切口处交叉方差趋零，也无需令 $\varepsilon$ 本身趋零。

## 一条长尾上的移动极点

现只取一条外尾，固定起层 $a$，终层 $b\to\infty$ 可在全支撑以外。设每个充分晚的截断窗 $u_i$ 和全窗均满足 [单门槛试验 (1)](threshold.md#目标引理) 的条件，参数 $\theta$ 足够小。固定一个在 $(0,T)$ 内的全窗极限根 $y$。以下所有估计在 $i-a\to\infty$ 的部分使用。因 $\phi_b$ 在盘上有上盖、$\phi_b(0)=1$，可取局部一致非零函数极限。由 [单门槛试验](threshold.md) 的间距下盖，该极限根单纯。截断函数 $\phi_i$ 与 $\phi_b$ 之差按 (4) 一致趋零，故在 $y$ 附近有唯一对应根 $t_i$，其径向导数有统一绝对值正下盖。可在有限个给定的有界极限根处同时使用。该下盖以及进入下面估计所需的起层可依赖所选列。

写
$$
    Z_i=\frac{B_i(t_i)}{\phi_i'(t_i)}
             =\frac{V_i(t_i)}{\phi_i'(t_i)},\qquad
    z_i=c_i(Z_i),\qquad A_i=\|Z_i\|_\infty.
$$
这里 $c_i(B)=\gamma_i\ell(B)$ 和 $G_i=U_R\gamma_i$ 按 [01 端磁荷分量 (4)、(8)](../../20261211-c4-01-dilation-order/terminal/annulus.md#远端磁荷分量不能丢失)。$G_i$ 与连续物理 $g(s_i)$ 一致可比，$d_i=\gamma_{i+1}/\gamma_i$ 有 $c_L\le d_i\le C L^{-\alpha}$。于是
$$
      |z_i|=G_i p_i,\qquad p_i\ge c>0,\qquad
            A_i\le C_{\rm seq}\rho^{i-a} .                         \tag{6}
$$
第一式在实际格根处精确，因为 $B_i$ 是截断角指数给定壁后的条件均值除以同一个无零因子。最后的格磁荷读数按 $U_R$ 除。第二式由试验稿 (2) 传递。每一行只有有限个截断，故可使误差小于任一预定正量。

由 (4) 及 Cauchy，在根上
$$
 \boxed{\quad
          |t_{i+1}-t_i|\le C\varepsilon A_i,\qquad
   \|Z_{i+1}-P_i Z_i\|_\infty\le C\varepsilon A_i .
 \quad}                                                            \tag{7}
$$
这里及下面未带 $\mathrm{seq}$ 的常数在充分晚的层上与根的实际间距无关。为见此，$\phi_{i+1}(t_i)=\pi_{i+1}\mathcal K_i(t_i)Z_i\,\phi_i'(t_i)$，其绝对值至多 $C\varepsilon A_i|\phi_i'(t_i)|$。两根之间的 $\phi_{i+1}'/\phi_i'(t_i)$ 一致趋于一，因为两列在局部均趋于同一个单纯根的解析函数。故有首式。对第二式，将 $V_{i+1}(t_{i+1})$ 先换为 $V_{i+1}(t_i)$，导数上界 $C_{\rm seq}\rho^{i-a}$ 乘首式即给可忽略的误差。再用 $V$ 的精确递推，$e_i=1+O(\varepsilon)$，$\pi_iZ_i=0$，且两根处导数之比趋一。取充分晚的层，使该比误差小于 $\varepsilon$，得次式。

按 [01 端的前向不变区域](../../20261211-c4-01-dilation-order/terminal/annulus.md#远端磁荷分量不能丢失)，取充分大但固定的 $H$，再取 $L$ 足够大、$\varepsilon$ 充分小，晚层上必有
$$
                    A_i\le H |z_i| .
$$
具体地，由 (7) 和该端 (4)，
$$
       A_{i+1}\le C d_i |z_i|+(C d_i L^{-\zeta}+C\varepsilon)A_i,
              \qquad |z_{i+1}-d_i z_i|\le C\varepsilon A_i .
$$
选 $H\ge4C+4$，$CL^{-\zeta}\le1/8$，$C\varepsilon/c_L\le1/(8H)$。所述区域向前不变，在其外 $A_{i+1}/G_{i+1}\le A_i/(2G_i)$。由 (6) 及 $|c_i(B)|\le C\|B\|_\infty$，$A_i/G_i$ 有严格正下盖，而固定起始比较层上有统一有限上盖。这里的起始比较层可在所选行上统一取足够大，因 $\|\phi_i-\phi_b\|$ 有 (4) 给的逐层一致上盖，且 $\phi_b$ 在所选子列局部收敛。因此在一致有限层数后必进入该区域。由 (7) 及 $C L^{-\alpha}+C\varepsilon<1/2$，$A_i$ 此后按固定比率下降。合计给
$$
 \boxed{\quad
         |t_i-t_b|\le C\varepsilon G_i p_i,\qquad
                G_i p_i\le C_{\rm seq}\rho^{i-a}.
 \quad}                                                            \tag{8}
$$
第二式还用于控制同一固定窗的邻近其它极点。第一式所需的系数可先于所选极大化列确定，只有从哪一层起才有效依赖该列。
