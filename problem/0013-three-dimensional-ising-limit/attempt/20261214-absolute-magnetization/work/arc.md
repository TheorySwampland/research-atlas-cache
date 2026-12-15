# 只由最小覆盖圆跳变的熵项

本篇接[弦角计算 (1)](disk.md)与[饱和列的单侧充分条件](../../20261214-fixed-point-subtraction/work/turn.md)。前三节在原格上只用平面平移不变性、强次可加性和给定的纯性。一般临界态的长程项仍未控制。

## 以弧代弦

以 $S(T)$ 表零面有限格站集 $T$ 的完整矩阵态熵，$s(R)$ 表随机平移及转角后的圆盘熵期望。对非空有限集置
$$
 m(T)=\sum_{V\subseteq T}(-1)^{|T|-|V|}S(V),\qquad
 \rho(T)=\inf_{x\in\mathbb R^2}\max_{i\in T}|x-i|,\qquad
 E(R)=\sum_{T\bmod\mathbb Z^2,\ \rho(T)<R}m(T) .
$$
每个平移类只取一次，例如规定字典序最小站为零。和式对每个有限半径只有有限项，暂不对 $m$ 作绝对收敛假设。

用[弦角稿](disk.md)的 $d_j=|j|$、$\theta_j=\arcsin(d_j/(2R))$，$A_j(R)$ 为固定 $0,j$ 后，两枚过这两站的开圆盘分别给定时的条件互信息平均。下列弦和都取 $0<d_j<2R$。有
$$
\boxed{\begin{aligned}
 s'(R)&=2\pi R E(R)+\sum_j 2R\theta_j A_j(R),\\
 s''(R)&=2\pi E(R)-\sum_j 2(\tan\theta_j-\theta_j)A_j(R).
\end{aligned}}                                                       \tag{A}
$$
避开格点对半距与格点三元组外接半径即可，第二式也按局部可积密度成立。后一和逐项非负，其权在短弦处为 $O((d_j/R)^3)$。剩下的 $E(R)$ 只在**最小覆盖圆**处跳变。尤其仅有钝角三角形经过圆周的三点事件不再出现。

证明。写 $D_R(i)$ 为中心 $i$ 的半径 $R$ 开盘。原格平移平均与有限集反演给
$$
             s(R)=\sum_{T\bmod\mathbb Z^2}
                     m(T)\left|\bigcap_{i\in T}D_R(i)\right|.
$$
对每个半径紧段，只需取直径至多两倍最大半径的有限表。交为空时面积及其变化都是零。交非空，全部边界圆弧沿法向单位速度扩大，面积导数就是周长。凸交的边界总转角为 $2\pi$，弧上曲率为 $1/R$，每个由 $i,j$ 相交形成的角承担 $2\theta_{j-i}$。所以周长为 $2\pi R$ 减去所有这些角的 $2R\theta_{j-i}$ 之和。以过 $i,j$ 的一个圆心归并此项，写 $B$ 为它的开盘内格站。有
$$
        -\sum_{V\subseteq B}m(V\cup\{i,j\})=I(i:j\mid B)
$$
由熵的二次差。将无向站对的两个圆心之和改成有向弦 $j,-j$ 各取平均，得 (A) 第一式。第二式由 $R\theta_j'=-\tan\theta_j$ 和 $A_j$ 在无事件段为常数得到。交面积在多点事件仍有连续导数，亦可直接用弦角稿的 $s'$ 局部绝对连续性。

覆盖圆半径只可能来自直径对或锐角三点。最小圆心在接触站的凸包内，否则沿严格分离方向略移可缩小半径。因此可选相对的两个端点，或选三个非共线点使圆心在三角形内。多点同圆也直接由定义按同一 $\rho(T)$ 归并，不缺任何退化事件。普通钝角三点事件的显式抵消是长边的 $\theta$ 等于两个短边的 $\theta$ 之和，长边对应的进出号与两个短边相反。

## 有限站点上的饱和弧

取有界有限站集 $W\subset\mathbb R^2$ 及其上的实次模函数 $F$，满足 $F(\varnothing)=F(W)=0$ 与 $F(V)=F(W\setminus V)$。例如
$$
              F(V)=\tfrac12 I(V:W\setminus V)
$$
可用任意态，$W$ 内的约化态不要求纯。定义
$$
        f(R)=\int_{\mathbb R^2} F(W\cap D_R(x))\,d^2x,\qquad
        L=\operatorname{diam}W .
$$
有限表上按无向站对和两个圆心求和，(A) 同样成立，其中 $A$ 的单项改为 $F(Bi)+F(Bj)-F(Bij)-F(B)\ge0$，条件只取 $B=W\cap D_R(x)$。记这时的后一非负和为 $K_F(R)$。有有限 $a_F\ge0$ 使
$$
 \boxed{\begin{aligned}
       & f''(R)=-K_F(R)\le0 &&(R>L),\\
       &0\le a_FR-f(R)=\int_R^\infty (t-R)K_F(t)\,dt
                       \le C a_F L^2/R &&(R>L).
 \end{aligned}}                                                     \tag{B}
$$
首式按几乎处处，常数与 $W$ 的站数及尺度无关。

事实上，$R>L$ 时 $E_F(R)=\sum_{T\subseteq W}m_F(T)=F(W)=0$，故有凹性。为识别常数项，记 $I_T=\bigcap_{i\in T}D_R(i)$、$U_T=\bigcup_{i\in T}D_R(i)$。对 $W$ 内记录和补记录分别展开有
$$
     f(R)=\sum_{\varnothing\ne T\subseteq W} m_F(T)|I_T|
         =-\sum_{\varnothing\ne T\subseteq W}m_F(T)|U_T| .
$$
后一式利用总系数为零，消去无穷平面上的常数。对每份固定 $T$，$|I_T|-|U_T|$ 的常数项恰为零。给出直接证明。以固定原点作极坐标，$R$ 充分大后所有圆都含原点。在方向 $n$ 上，单圆的外端为
$$
       R+n\cdot i+\frac{(n\cdot i)^2-|i|^2}{2R}+O_T(R^{-3}).
$$
取最小、最大即交和并的外端。几乎每个方向的最小、最大投影站唯一，故对每个这样的方向，在充分大 $R$ 后由该站决定。平方后去掉 $R^2$ 及两倍 $R$ 乘极值投影，余项仍一致有界，由有限表和上述一致展开即可。$n$ 的最小投影站正是 $-n$ 的最大投影站，余项极限只含偶次投影，积分后常数项相消。因此 $f(R)=a_F R+o(1)$，其中
$$
              a_F=-\sum_{\varnothing\ne T\subseteq W}m_F(T)
                            \int_{\mathbb S^1}\max_{i\in T}(n\cdot i)\,dn .
$$
这一步不把任何与站数相关的渐近误差放到扩大中的 $W$ 上。

由 (A)，$f'\ge0$ 于 $R>L$ 且 $f'\downarrow a_F$。在此段 $\theta\le\pi/6$，故
$$
      0\le -f''(R)\le C\frac{L^2}{R^3} f'(R).
$$
积分给 $a_F\le f'(R)\le a_F\exp(CL^2/R^2)$，也包含 $a_F=0$ 的情形。对导数差积分并用已经识别的零常数项即得 (B)。

## 在原格去掉一张变大的局部表

在原格取边长 $l$ 的方格盒 $W$，用 $F(V)=I(V:W\setminus V)/2$。把 $f,a_F$ 除以站数 $|W|$ 得 $s_l,a_l$。这也就是在每一站作方格盒平移后取各盒熵贡献的和，再除以覆盖重数。可对格胞平移和转角一起平均。用[原格正距与周长上盖](../../20261214-fixed-point-subtraction/work/sweep.md#2先不确定面积系数)，有 $a_l\le C$，一致于 $l\ge2$。确实，$a_F$ 也等于对方向 $n$ 和实数 $h$ 积分 $F(W\cap\{n\cdot x<h\})$，展开后各项在总系数零下给上式。$h$ 的有效长度至多 $Cl$。交片为凸多边形，周长至多 $Cl$。其熵上盖可沿用直扫稿的方框分裂证明，按到边界的二幂距离划层，每层用 $O(1+l/d)$ 个直径 $c d$ 的格块，最贴边的一层直接按 $O(l)$ 个站计。由 $F(V)\le S(V)$ 得到所求上盖。

因此 $l=o(\sqrt R)$ 时，$s_l(R)-a_lR=o(1)$。对真正圆盘熵 $b(R)=s(R)-aR$ 得
$$
               b(R)=(s(R)-s_l(R))-(a-a_l)R+o(1).                   \tag{C}
$$
对两列同一固定场的饱和半径可以各自选不同的 $l$。尚须控制 (C) 右侧两项相减后留下的长程贡献。尤其 $F$ 本身次模并不意味着 $S-F$ 仍次模，不能将 (B) 的符号直接交给后者。


## 平直交线上的变宽切槽

本节起回到原格纯态。目标是控制一枚根站在给定整张下半圆片后的熵增。在尺度 $u$ 上，允许两组的闭包在有限个锥尖相遇。先说明一种供下文使用的普通互信息界。设 $P$ 装在直径 $C u$ 的方框中，$Q$ 可无界，$Z$ 是数目固定的尖点，且
$$
        \operatorname{dist}(x,Q)\ge c\min(u,\operatorname{dist}(x,Z))
                              \quad (x\in P).
$$
几何中的 $C,c>0$ 固定。则格上有
$$
                          I(P:Q)\le C'(1+\log u),\qquad u\ge2.     \tag{D}
$$
允许任意预先读出的共同自旋记录，读后按剩余系统的纯态计算。这里用[给定记录后的两壳论证](../../20261214-fixed-point-subtraction/work/pin.md#1钉扎后的上盖)及[两壳分解 (3)–(10)](../../20261211-ising-kac-fold/modular/split.md)的候选前提。

具体地，从 $P$ 去掉距 $Z$ 不超过大常数 $K$ 的格站，用链式和单站维数付 $O_K(1)$ 代价。以下 $P$ 取剩余集合。将 $P$ 放在三维格的零面，置 $a(x)=\max(K,\min(u,\operatorname{dist}(x,Z)))$、$t(x)=\operatorname{dist}(x,P)/a(x)$。只处理 $u\ge K$。在 $P$ 邻域用两层 $t\in[\delta,2\delta]$、$t\in[6\delta,7\delta]$ 作分隔壳，取 $\delta$ 充分小，$K$ 随后充分大。因 $a$ 为 1-Lipschitz，$Q$ 的 $t$ 至少为 $c/(1+c)$，而 $t\le 1$ 处一步的相邻变化至多 $3/K$。故每个格壳都真正分隔。零面的五组按 $t=0$、$0<t\le3\delta$、$3\delta<t<5\delta$、$5\delta\le t<8\delta$、$t\ge8\delta$ 排列。每两组需作赔率比较的区域，在 $a$ 同阶为 $d$ 的地方，间隙至少为 $c_\delta d$，由距离函数和 $a$ 的 Lipschitz 界得到。对 $d<u/2$，该档全在有限个尖点的 $O(d)$ 邻域内。最后一档在有界侧只需原方框的固定倍扩张。因此两壳及各有界侧在每档只需常数个直径 $c'_\delta d$ 的小块。按两壳原稿 (4) 用公共记录下的赔率链式给三份对数比 $O(1+\log u)$ 的共同上盖，再照用该稿 (5)–(10) 得 (D)。上下半壳仍镜面对称。这里相加的是密度比的对数，未将量子互信息按小块当作次可加量。

现在取[局部切断](../../20261214-fixed-point-subtraction/work/bridge.md)第 1 节的平面几何，$W$ 为空。所有长度以格步计，标度 $u$，各交点附近的 $B,D$ 界线改成平直的 $B=\{z<0\}$、$D=\{z>0\}$。有界端为 $A$，另一端为 $C$。令 $\mathbf E$ 包括格胞平移与转角。对任一足够小的固定 $\delta>0$，同一组几何下所有 $v\in[\delta u,2\delta u]$，有
$$
             \mathbf E I(A:C\mid B)
                    \le C_0\big(1+\log u+ v L(v)\big).             \tag{E}
$$
$L$ 是[原格直扫 (1)](../../20261214-fixed-point-subtraction/work/sweep.md)的短臂斜率。

给出与曲交线不同之处。沿分隔线在 $B$ 深处开槽，在每个横切点取坐标 $x$ 从内指向外。用半径 $v$、圆心 $(0,-v)$ 的盘 $J_i$，在 $|x|\le2v$ 保留 $-2v+x^2/(20v)<z<0$，以下开槽，按局部切断第 2 节接到分隔线的其余部分。另在每一翼加开三角槽
$$
                |x\mp 3v/2|<-z/20 .
$$
只在保留带内开，底部接通已有槽，尖端到 $z=0$。盘不受切割。全部挖掉的 $H\subset B$ 到 $A,C$ 有固定比例间隙，到原 $D$ 只剩有限个锥尖接触，满足 (D)。写 $B_0=B\setminus H$，则
$$
 I(A:C\mid B)\le I(A:C\mid B_0)+I(H:CD)
                 \le I(A:C\mid B_0)+O(1+\log u)
$$
由纯性及局部切断 (3)。将 $B_0$ 除 $J=\bigcup J_i$ 以外的部分按内外分给 $A,C$，得到 $P,Q$。由链式，第一项至多 $I(P:Q\mid J)$。每一翼的近、远部分现在也只隔尖相遇。删除 $P$ 的远部所需代价至多 $I(P_{\rm 近}QJ:P_{\rm 远})$，删除 $Q$ 的远部同样。两次均由 (D) 支付，必要时交换两边取有界侧。不同交点间隔固定比例，将条件互信息的四项熵各自改成各桥上的和只花常数，由分离互信息界即可。最后每桥的两翼都落在对应一枚整盘的两条直臂中，因为它们未超过 $-2v<z<0$，臂长 $3v$ 已足够。用直扫 (1) 取平均得 (E)。此处并未将两条量子翼只隔一格的互信息估成常数。

## 一枚根与下半圆片

在转角均匀的有根格点系中，$q(U)=S(U\cup\{0\})-S(U)$，$U$ 不含根站，$\bar q(R)$ 是 $q$ 在给定半径 $R$、以根为心的开下半圆片内格站后的平均。则
$$
                  \boxed{\qquad
               0\le\bar q(R)\le C\,(1+\log R)^2/R^2 .
                         \qquad}                                    \tag{F}
$$
下界由强次可加性和纯性。确实，半片及其对根反演的像不交，而平均熵增相同。下面全程使用同一份平移、转角随机的方格，单站熵增在计算时把该站当成根。

在坐标 $(x,y)$ 中，取
$$
  B_t=\{0<x<R,\ -3R<y<t x\},\qquad -1/4\le t\le0,\qquad
  C=\{x<0\}\cup\{y>2R\}.
$$
$C$ 可无界，完整条件量也可经有限补区域和纯性定义。令 $A=B_0\setminus B_{-1/4}$，$B=B_{-1/4}$。按 $t$ 扫入 $A$。每次进入站 $i=(x,t x)$ 时，链式贡献为
$$
       I(i:C\mid B_t)=q_i(B_t)-q_i(B_t\cup C).
$$
并列在平移平均下为零。只在 $R/4<x<R/2$ 使用下盖，其余贡献非负。$B_t$ 包含在以 $i$ 为根、由扫线向下取的半径 $5R$ 半圆片中，故第一项转角平均至少 $\bar q(5R)$。第二项至多零。为此记 $D$ 是 $B_t\cup C$ 与 $i$ 以外的全部格站。$D$ 对根反演后与自身不交。确实，横坐标大于 $R$ 反到左半面，纵坐标小于 $-3R$ 反到上区。剩下的站若不在 $B_t\cup C$ 就在扫线上方，反演后在扫线下方。若反后横坐标仍在 $[0,R]$，其纵坐标至少 $-2R-R/4$，故进入 $B_t$。固定边界的等号例外在平均下可忽略。由中心反演对称和纯性，$q_i(B_t\cup C)=-q_i(D)\le0$。因此
$$
                  cR^2\bar q(5R)\le\mathbf E I(A:C\mid B),          \tag{G}
$$
常数 $c>0$ 来自 $\int_{-1/4}^0\int_{R/4}^{R/2}x\,dx\,dt$。这里用格胞平移把以各站为根的和换成面积积分，转角仍均匀。

再按横坐标由小到大给 $A$ 分档，取 $u=R/2^k$、$u<x<2u$。截到固定大格数以下的末尖整体先放，站数有界。每一档 $A_u$ 的条件区为 $B$ 加 $0<x<u$ 的已入翼。用矩形 $(u/2,5u/2)\times(-2u,u)$ 围住 $A_u$，和 $C$ 有固定比例间隙。左边横切 $y=0$，当 $R\ge4u$ 右边横切 $y=-x/4$，当 $R=2u$ 则下边横切 $x=R$。每处均在平直段内部，允许把矩形远离交点的角磨平。因而 (E) 所需的几何余量可以统一，外部再远的条件区在切断时已归给远翼，不需用其直径作常数。对 $v\in[\delta u,2\delta u]$ 按 $dv/v$ 平均 (E)。所有档相加，每档的对数费用至多合计 $C(1+\log R)^2$，$L$ 项由[直扫 (2)](../../20261214-fixed-point-subtraction/work/sweep.md)的 $\int_{r_0}^{R}L(v)\,dv=O(1+\log R)$ 控制。代回 (G) 即得 (F)。


## 一个角端只付一次

可以把 (F) 改进为
$$
             \boxed{\quad 0\le\bar q(R)\le C(1+\log R)/R^2 .
                              \quad}                               \tag{H}
$$
沿用 (G) 的同一三组，直接给整只 $A$ 作一次分隔。用顶点依次为
$$
      (0,0),\quad (R/2,-R),\quad (3R/2,-R),\quad
                   (3R/2,R),\quad (R/2,R)
$$
的五边形。它包住整只 $A$，除原点外与 $C$ 的闭包不交。左下斜边在 $B$ 中，左上斜边在未用区中，各自与 $A,C$ 都有正角隙。除原点外只在 $(R,-R)$ 横切一条平直交线 $x=R$。在此处用 (E) 的整盘、桥底及两个三角槽。

左下边的深部槽取为在原点附近由两条斜率 $-3$ 和 $-3/2$ 的射线围成的三角槽，远端接到五边形下边的深部槽，不碰 $A,C$。别的边段按 (E) 开槽或留空。所有新增接触都只有锥尖。$I(H:CD)$ 仍由 (D) 上盖。去掉余下的远翼时，先去 $P_{\rm 远}$，它与 $Q$ 除原点的角隙外有正距，与 $P_{\rm 近}$ 只隔右桥三角槽的尖点。再去 $Q_{\rm 远}$ 时只需考虑右桥。因此 (D) 仍逐次适用，得到
$$
          \mathbf E I(A:C\mid B)
             \le C_1(1+\log R)+C_2 v L(v),
                       \qquad \delta R\le v\le2\delta R.
$$
对 $v$ 取对数平均再用直扫 (2) 及 (G) 即证。全构形在格上先按同一个随机平移和旋转计算。固定的线段和锥尖压格站的事件为零测。

更局部地，对任意平面有限站集 $E$、根 $i$ 与只在根外半径 $R$ 以外的区域 $U$，若 $E$ 在根的有向切线下侧，且含有根下方半径 $R$ 的整张半圆片，则平均 $q_i(E)$ 在零和 (H) 的上盖之间。若 $U$ 也在下侧，追加 $U$ 给根造成的熵降同样有此上盖。此结论只比较同一侧的嵌套条件，未给任意量子条件下的远距衰减。


## 半无限长条留下的中点

把下半圆片问题换成一个平直几何。对 $x,y,h>0$ 令
$$
     U_h(x,y)=\mathbf E q\big((-x,y)\times(-h,0)\big),\qquad
                U(x,y)=\lim_{h\to\infty}U_h(x,y).
$$
记 $F(w,h)$ 为平均格站矩形熵，横宽 $w$、纵长 $h$。$U_h$ 与 $U$ 非负，对每个参数分别非增。$p(w)$ 为[直扫稿](../../20261214-fixed-point-subtraction/work/sweep.md)的无限纵长熵率。则
$$
 \begin{aligned}
   p(w)&=\int_0^w U(x,w-x)\,dx ,\\
   \int_0^w\big[U_{2w}(x,w-x)-U(x,w-x)\big]dx
                   &\le \tfrac32 L(w/2),\\
   U(w,w)&\le\bar q(w),\qquad
   \bar q(3w)\le U(w/4,w/4)+3L(w/2)/w.                           \tag{I}
 \end{aligned}
$$
这里各式取统一格胞平移及转角平均，根读数只须转角。有限高度的导数可按单侧极限理解。

升高矩形的顶边，按站首次进入的顺序作熵差，得
$$
   F(w,h)=\int_0^h dt\int_0^w U_t(x,w-x)\,dx.
$$
所有有限几何中格站归属的跳点在转角与平移积分后可以忽略。固定 $w$ 后先送 $h\to\infty$ 即得第一式。由凹性及 $F'_+(w,\infty)=p(w)$，第二式的左侧至多
$$
         \frac{F(w,2w)-F(w,w)-w p(w)}{w}.
$$
把正方形向上延长 $w$，向下延长 $b$，给定正方形的两臂条件互信息为
$$
          F(w,2w)+F(w,w+b)-F(w,w)-F(w,2w+b).
$$
此量的 $b\to\infty$ 极限就是上式的分子。在方形中取内切盘。方形余部按上下半边分别分给两条直臂，由链式原条件量至多 $d_{w/2}(3w/2,b+w/2)$。用直扫上盖得到第二式。对 $w/4<x<3w/4$，有限矩形的条件片整个含在下半圆片内，而无限条带包含两端各宽 $w/4$ 的小条，故第二式在中间段给最后一式的上界。反向只用几何包含。

特别在同一条[饱和列](../../20261214-fixed-point-subtraction/work/turn.md) $R\to\infty$，于 $R<w<2R$ 对 (I) 取平均得
$$
                \bar q(6R)\le U(R/4,R/4)+O(R^{-2}),               \tag{J}
$$
只用 $\int_{R/2}^{R}L(v)\,dv=O(1)$。饱和性可作任意固定倍率移动。因此在饱和列上若要得到 $O(R^{-2})$，真正还需处理的量可取 $U(R,R)$，不必同时控制条带长度方向的截断。单凭 $p(w)$ 的总积分还要去掉靠两端的贡献，(I) 未证明该中点上盖。


## 一端连续放大圆盘

接[两条直轴](../../20261214-fixed-point-subtraction/work/cone.md)和[同盘重排](disk.md#重排斜率后的同盘求和)。先固定一种左扫顺序，右边的读数范围依左端新根而变。此顺序能付一部分跨斜率的代价，含两端都远离切点的等斜率情形。其条件也要随左扫顺序一起改。

切点在原点，初盘 $D$ 的圆心为 $(0,-R)$，右缝 $Q$ 为
$$
     0<x<t,\qquad -F_R(x)<z<F_R(x),\qquad
     F_R(x)=R-\sqrt{R^2-x^2},\qquad 0<t\le R/1024.
$$
按 $k\in[1/8,1/4]$ 平均。把 $D$ 向左平移 $u$，同时把半径增至 $r=R+ku$，盘顶留在 $z=0$。记当时盘为 $J_u$，历史并为 $K_u$。$K_t$ 含有左侧 $-t<x<0,-F_R(x)<z<0$ 的下缝。因
$$
      (x+u)^2+z^2+2(R+ku)z
          =x^2+z^2+2Rz+2u(x+kz)+u^2>0\qquad ((x,z)\in Q),
$$
历史不进入右缝。按首次进入 $K$ 的时刻排列根 $i$，记 $K_{u-}$ 为该根之前的全部历史。入盘法向 $n=(-\sin\theta,\cos\theta)$，$0<\theta<\pi+2\arctan k$。在 $\theta<1/16$ 时记 $m_i=r(1-\cos\theta)/(u+r\sin\theta)$，恰为此根的 $z_i/x_i$。令
$$
      Q_i=\begin{cases}
             Q\cap\{z/x\le1.1m_i\}, &\theta<1/16,\\
             Q, &\theta\ge1/16 .
           \end{cases}
$$
记 $\mathcal P(R,t)$ 为
$$
     \mathbf E\sum_{i\in K_t\setminus D} I(i:Q_i\mid K_{u-}),
$$
其中含 $k$ 的平均。可在 $Q_i$ 内先给定任何部分再读另一部分。取 $\epsilon_j=2^{-j}\epsilon_0$，$0<\epsilon_0\le1/1024$。写 $f_r$ 为[直圆头条熵](../../20261214-fixed-point-subtraction/work/sweep.md)。则
$$
  \boxed{\displaystyle
     \int_N^{2N}\sum_{j\ge0}
             \frac{\mathcal P(R,\epsilon_jR)}{\epsilon_j}\,
                                                   \frac{dR}{R}
          \le C\int_N^{3N}
                 [f'_{r,+}(0)-f'_{r,+}(20\epsilon_0 N)]\,dr .}      \tag{K}
$$
右端至多 $C\int_N^{3N}L(r)\,dr$。在[饱和列](../../20261214-fixed-point-subtraction/work/saturate.md)上先取 $N\to\infty$ 上极限再令 $\epsilon_0\downarrow0$，右端趋零。

### 固定另一条公切线

在当时盘心取坐标，水平轴改沿**下方**公切线，转角 $\alpha=2\arctan k$。向右回看 $s$ 的早盘，圆心在 $(s,-ks)$，半径 $r-ks$。新标架中写
$$
  \mathcal K_v(k)=\bigcup_{0\le s\le v}D_{r-ks}(s,-ks),\quad
  \beta=\theta-\alpha,\quad
  V(k,\beta)=\sin\beta+k(1+\cos\beta).
$$
根 $i$ 仍在当时盘 $J=D_r(0,0)$ 边界。$V(k,\beta)=\sin\theta+k(1-\cos\theta)$ 为进盘速度，乘 $r\,du\,d\theta$ 即平移积分的面积元。取
$$
    m=\max(0,-\tan(\beta/2)),\qquad d=k-m .
$$
在 $-\alpha<\beta<\pi$ 上 $d>0$。对 $k>m$，$i$ 不在早盘内。固定 $r,\beta$ 后，$\mathcal K_v(k)$ 随 $v$ 增，随 $k$ 减。后一事实是每枚早盘在减 $k$ 时向上移的距离恰等于增加的半径。故
$$
     G_v(k)=\mathbf E_* I(i:\mathcal K_v(k)\setminus J\mid J)
$$
有相同单调性，此处 $\mathbf E_*$ 只平均有根格的转角。对 $0\le k\le1/4$，两条公切线方向的直扫上盖给
$$
    r\int_{V>0} V(k,\beta)G_v(k)\,d\beta
             \le C[f'_{r,+}(0)-f'_{r,+}(2v)].                    \tag{L}
$$
确实每个早盘分别装入两条方向上长 $2v$ 的直臂加当时盘，按根法向二择一，速度由相应直扫投影的常数倍控制，见[变半径截段公式 (1)](../../20261214-fixed-point-subtraction/work/cone.md)。

### 两种扩张取较小者

在下方公切线标架里，有 $0\le\delta\le 0.7d$ 使
$$
 \begin{aligned}
    K_{u-}\cup Q_i&\subset\mathcal K_{5t}(k-\delta),\\
    \delta&\le C\min\{d,\ t^2/(Ru),\ R d^2/u\}.                    \tag{M}
 \end{aligned}
$$
只论格站，根及零测边界不计。先把 $k$ 减去 $t^2/(Ru)$。若此次改动容许，则 $s=u$ 的早盘已经吃下 $Q$。事实上，每点对早盘的距离平方减半径平方原为 $x^2+z^2+2Rz\le4R F_R(x)$，改动后恰再减
$$
          2(t^2/R)[R+(z+R)\cos\alpha-x\sin\alpha].
$$
后者较大。

另取 $\eta=\arctan\min(t/R,1.1m_i)$，在 $\theta\ge1/16$ 时只取 $\arctan(t/R)$。令
$$
    \delta_1=k-\tan((\alpha-\eta)/2).
$$
因 $m_i\le\tan(\theta/2)$，在 $\theta<1/16$ 有 $\eta\le0.56\theta$、$\delta_1\le0.30\theta$ 和 $d\ge\theta/2$。在其余角区 $d\ge1/32$ 而 $\delta_1<t/R$。故 $\delta_1\le0.7d$，且由 $m_i\le r\theta^2/(2u)$ 得 $\delta_1\le C R d^2/u$。减去 $\delta_1$ 后，新上方公切线相对旧水平线转过 $\eta$。以当时盘心为原点沿新上方公切线取标架，右缝的点有坐标
$$
    X=(x+u)\cos\eta+(r+z)\sin\eta,\qquad
    Y=(r+z)\cos\eta-(x+u)\sin\eta .
$$
在 $Q_i$ 上 $0<X<5t$ 且 $r/2<Y\le r$。因此它就在 $s=X$ 的早盘中，该盘圆心 $(X,(k-\delta_1)X)$，半径 $r-(k-\delta_1)X$。取 $\delta=\min(t^2/(Ru),\delta_1)$ 即证 (M)。

### 同时沿宽度和斜率求和

逐根用链式和 (M)，所求单根期望至多
$$
       G_{5t}(k-\delta)-G_u(k).
$$
先换元 $r=R+ku,\ \beta=\theta-\alpha$。在 $j$ 档置 $T=2\epsilon_j N$，故 $T/2\le t\le T$。非负积分可扩大至 $N\le r\le3N$、$0<u<T$，以 $2\,du/T$ 替代 $du/t$，以 $5T$ 替代 $5t$。将上式拆成
$$
   G_{5T}(k)-G_u(k),\qquad
   G_{5T}(k-\delta)-G_{5T}(k).
$$
第一项按 $du/T$ 积分并沿 $T$ 求和至多 $C G_{10\epsilon_0 N}(k)$。对 $G$ 在宽度 $s$ 的每个增量，它只在 $s\le5T$ 计入，权至多 $\min(1,s/T)$。

第二项固定 $\beta$，按 $D<d\le2D$ 二幂分档。记 $w=\min(1,\pi-\beta)$。原 $k$ 区间上 $V\le CwD$。由 (M) 可将 $\delta$ 向上放为
$$
       \min(0.7d,\Delta),\qquad
       \Delta=C\min(D,T^2/(Nu),N D^2/u).
$$
在每档对 $k$ 积分，$G_{5T}$ 在 $m+0.3D$ 至 $m+2D$ 之间的每个降幅最多被计入宽 $\Delta$ 的区间，故带 $V$ 的积分至多
$$
      C w D\,\Delta\, G_{5T}(m+0.3D)
           \le C w\Delta \int_{m+0.1D}^{m+0.3D}G_{10\epsilon_0N}(l)\,dl .
$$
这里用到的 $l$ 仍在 $[0,1/4]$。设 $\lambda=\min(T/(ND),ND/T)$，则
$$
       \int_0^T\Delta\,\frac{du}{T}
              \le C D\lambda(1+|\log\lambda|).
$$
在 $T$ 两侧作二幂和得 $C D$。余下的 $wD$ 在上述 $l$ 区间由 $C V(l,\beta)$ 控制，区间对 $D$ 的重数有界。代回 $r\,dr\,d\beta$ 积分后，两项均由 (L) 给出 (K)。

(K) 没有付右缝中 $z/x>1.1m_i$ 的小角根项。若将左扫事先截去一部分，进入顺序虽能保留，但缺少的历史不能在条件中直接补回。左侧按斜率截断的版本不能从 (K) 直接推出。


## 同两条切线的单个凸起

下面改用[转帽的一阶矩](turning.md)的记号。设 $\rho>r>0$。在半径 $\rho$ 的盘外取两个相交的切线，外法向夹角 $2\alpha$，$0<\alpha<\pi/2$。在这两线之间放一枚同样与两线相切的半径 $r$ 的盘，中心在两切点所夹短弧的角平分线上。两盘的凸包记为 $K$，每段外公切线长 $l=(\rho-r)\tan\alpha$。记 $P$ 为周长，置
$$
      E(K)=S(K)-s(\rho)-\frac a{2\pi}[P(K)-2\pi\rho].
$$
则在原格上有
$$
   \boxed{\displaystyle
     -\frac{a}{\pi}(\tan\alpha-\alpha)(\rho-r)
       \le E(K)\le
       (\tan\alpha-\alpha)\int_r^\rho L(v)\,dv .}                  \tag{N}
$$
上界的角系数在小角是三次。左式只是非负熵增的粗界。

固定两条切线，令小盘半径 $v$ 从 $\rho$ 减到 $r$。从大盘心量起，小盘心沿角平分线向外走 $(\rho-v)/\cos\alpha$。凸包沿两线不发生法向运动，只有小盘露出的角从 $-\alpha$ 到 $\alpha$ 的圆弧动。按半径减小的正向速度为
$$
       \frac{\cos\theta}{\cos\alpha}-1\ge0 .
$$
故整个凸包嵌套。每根有根条件熵增在零与 $h(v)=s'(v)/(2\pi v)$ 之间。下界由支撑线下方的根反演，上界由当前整枚小盘都在条件中。按首次入站的面积换元，便得
$$
     0\le S(K)-s(\rho)
               \le 2(\tan\alpha-\alpha)\int_r^\rho v h(v)\,dv .
$$
由 $P(K)-2\pi\rho=2(\rho-r)(\tan\alpha-\alpha)$ 及
$s'(v)-a=\pi[L(v)-i_{\rm lat}(2v)]$ 即得 (N)。若同时在互不相交的外法向区间作若干份凸起，同样的上界逐弧相加即可。无需将各弧的量子条件信息当成可加。

### 保持圆心不动的另一种导数

把上侧公切线取为 $z=0$，两盘心分别为 $(0,-r),(l,-\rho)$。以 $g_{r,\rho}(x;l)$ 记给定凸包的上侧根读数，$0<x<l$。$\phi$ 从左盘上切点量起，沿左帽取 $0<\phi<2\alpha$。以 $h(r)-\delta_{r,\rho}(\phi;l)$ 记该根读数。两种根读数沿各自的两条镜像边相同。设 $\mathcal S=S(K)-aP(K)/(2\pi)$。令 $D_r$ 是**两盘心不动**、只增加左盘半径的导数，则
$$
 \begin{split}
     D_r &= \partial_r+\frac{\rho-r}{l}\partial_l,\\
     D_r\mathcal S
        &=2\int_0^l(1-x/l)g_{r,\rho}(x;l)\,dx
            -r\int_0^{2\alpha}\delta_{r,\rho}(\phi;l)\,d\phi
            +\frac{\alpha}{\pi} b'(r).                            \tag{O}
 \end{split}
$$
确实圆心距平方为 $l^2+(\rho-r)^2$。在任一线段法向速度是两端速度的仿射插值，即 $1-x/l$。左圆帽的法向速度为一，右圆帽为零。周长导数为 $2\alpha$，按原格首入换元即得。等半径取 $\alpha=\pi/2$，仍用只改变左盘的导数。对右盘导数交换两端，圆帽半角相应改为 $\pi-\alpha$。

### 同尺度的正差

固定上侧接点，两盘之一增半径时，另一枚盘和上边不动。于是若 $r\le\rho$，
$$
    g_{r,r}\ge g_{r,\rho}\ge g_{\rho,\rho},\qquad
    \delta_{r,r}(\phi;l)\le\delta_{r,\rho}(\phi;l)
                               \quad(0<\phi<\alpha).
$$
后式仅比较仍在露出帽上的同一左根。由 (O)、反射和[直扫根式](../../20261214-fixed-point-subtraction/work/sweep.md)得
$$
 \begin{aligned}
 2\int_0^l (1-x/l)(g_{r,r}-g_{r,\rho})\,dx
   &\le D_r\mathcal S_{r,r}-D_r\mathcal S_{r,\rho}
          +\frac{2L(r)}{\sin\alpha}+|b'(r)|,\\
 2\int_0^l (x/l)(g_{r,\rho}-g_{\rho,\rho})\,dx
   &\le D_\rho\mathcal S_{r,\rho}-D_\rho\mathcal S_{\rho,\rho}
          +2\rho\int_{\pi/2}^{\pi-\alpha}
                          \delta_{\rho,r}(\phi;l)\,d\phi+|b'(\rho)|.
                                                                    \tag{P}
 \end{aligned}
$$
第二式的 $\phi$ 从固定右盘的上接点沿外露圆弧量起。第一式中丢掉了两边同角的非正差，只余 $\alpha<\phi<\pi/2$ 的原直扫亏量。在这里用 $r\int_0^\pi\sin\phi\,\delta_{r,r}(\phi;l)d\phi\le L(r)$。第二式的剩余角区虽在长帽上，也由 $C L(\rho)$ 支付。确实小盘和大盘的凸包全在上公切线方向的直臂内，右盘看到凸起的方向朝左。对前半圆方向的根可直接应用对应的投影权。剩余区间中根的水平向右投影为 $\sin\phi$，若 $\alpha$ 有固定正下界，同一论证已足够。若 $\alpha$ 很小，可在每侧上、下两切线方向中选取投影较大的，并另用远根与小角凸起的固定角分离，具体如下。

当 $\alpha<1/8$，以大盘心为原点，凸起在半径 $\rho/\cos\alpha$ 内，并全部在面向小盘的半角 $\alpha$ 扇区内。该侧外法向的中线在从上接点沿长帽量起的 $2\pi-\alpha$ 方向。凡 $\pi/2\le\phi\le\pi-\alpha$ 均与此中线有固定角隙。在大盘根受测方向和凸起中线之间取一条分离直径，法向在一段固定正长度的区间内仍能将二者分侧，且各有固定投影余量。凸起半径至多 $1.008\rho$，故在相反侧半无限直臂内。用[单根角平均](guard.md#小弧的远根)得 $\rho\,\delta_{\rho,r}(\phi;l)\le C L(\rho)$，即所需上盖。

特别当 $r,\rho,l$ 都是 $N$ 的固定正倍且倍数在紧段时，对三个参数以光滑紧支概率密度平均，有
$$
    \mathbf E_{\rm 参数}\int_0^l\min(x,l-x)
                [g_{r,r}(x;l)-g_{\rho,\rho}(x;l)]dx
       \le C\left(1+\int_{cN}^{CN}L(v)\,dv\right).                 \tag{Q}
$$
为使积分分部方便可先取 $\rho-r\ge cN$。圆头条上 $D_r,D_\rho$ 各为两端同变导数的一半。每项由 $l\,D$ 作用在余熵上，扣去共同常数 $b(N)$ 后积分分部。圆头条用直扫上盖，两个不同半径用[变半径锥的长度项及其损失](../../20261214-fixed-point-subtraction/work/cone.md)，各余熵与 $b(N)$ 之差受右端控制。若只要任一给定紧段上的两端同半径读数之差，可先把较小半径向下放宽、较大半径向上放宽，利用同公切线上整盘嵌套，不需让两半径逼到相等。

(Q) 控制圆帽改半径时的差，尚未给任一半径的绝对一阶矩。若固定 $l$ 直接取 $\rho\gg r$，(P) 第一式中 $1/\sin\alpha$ 会变大。不能单由 (N) 上界忽略这笔无权的帽积分。


## 整段直边的远部

有了 (Q)，[根的远部](guard.md)可以改成直边的一段。设
$$
         T_r=D_r+[0,l]e_x,\qquad J_r=[0,l]\times\{r\}.
$$
这里的盘心为 $(0,0)$。固定 $\epsilon>0$，$l/N$ 在固定正紧段，以有界光滑密度在该段取平均。令 $F_r$ 为 $T_r$ 以外距**整条** $J_r$ 至少 $\epsilon N$ 的任意一组格站，允许无界。仍以 $\mathbf E_*$ 为有根格的转角平均。则
$$
  \boxed{\displaystyle
    \mathbf E_l\int_N^{2N} dr\int_0^l
           \min(x,l-x)\,
           \mathbf E_* I\big((x,r):F_r\mid T_r\big)\,dx
       \ \le C_\epsilon N\left(1+\int_{cN}^{CN}L(v)\,dv\right) .}  \tag{R}
$$
例如在直边中间一半，去掉权 $\min(x,l-x)$ 后的二重积分在饱和列上一致有界。

把 $[N,2N]$ 分成固定数目的短段 $[r_0,r_1]$。按离轴线段的距离扫入 $T_{r_1}\setminus T_{r_0}$，保留上直边和两头法向离向上不及 $\eta$ 的圆帽部分，记这块为 $U$。取 $\eta$ 充分小，$r_1-r_0$ 更小于 $c\eta^2 N$。设 $B=T_{r_1}\setminus U$，在 $U$ 内按原顺序加入，得到根前条件 $B_r=B U_{<r}$。对上直边的新根有
$$
       T_r\subset B_r\subset \widehat T_r
         :=(0,-3N)+D_{r+3N}+[0,l]e_x.
$$
事实上 $\widehat T_r$ 与 $T_r$ 同顶。对离轴线段最近点 $p$ 处的半径方向 $n$，若 $n_z\le\cos\eta$，则
$$
     |sn+(0,3N)|^2-(r+3N)^2
            =s^2-r^2+6N(s n_z-r)\le0,\qquad r\le s\le r_1 ,
$$
从而所有提前加入的站都在 $\widehat T_r$ 中。两张直边读数之差正由 (Q) 控制，固定半径差可按该式末段以稍大的紧段放宽。

以 $V$ 表 $T_{r_1}$ 以外距 $J_{r_1}$ 至少 $\epsilon N/2$ 的区域。$F_r$ 在 $T_{r_1}$ 内的部分已在 $B_r$，在其外的部分属于 $V$。故对所求根 $i$，
$$
  I(i:F_r\mid T_r)
      \le I(i:B_r\setminus T_r\mid T_r)+I(i:V\mid B_r).
$$
第一项按刚才的包含求和。第二项去掉权，扩到 $U$ 所有进入根，恰为 $I(U:V\mid B)$。$U,V$ 正距，可在两头各以角 $2\eta$ 横穿 $T_{r_1}$ 的圆帽，以一段位于 $B$ 深处的线相连，外面仍在 $V$ 之前绕回。两个交点都是严格凸的圆弧，故[凸处切断](../../20261214-fixed-point-subtraction/work/bridge.md)及辅助半径平均给出 $C_\epsilon(1+\int_{cN}^{CN} L)$。乘回最大权 $O(N)$ 即证。等价地可先按给定几何在整张随机格上作链式，再用格胞平移把上直边的进入根换为 $dx\,dr$。

(R) 不只容许未读出的远部。若有某个条件集 $B'$ 与 $T_r$ 在 $J_r$ 的 $\epsilon N$ 邻域内一致，其余部分全在 $T_r$ 外，则根的改变量也由 (R) 付。若还要去掉深部条件，须先有一张较小的同顶圆头条包含在 $B'$ 内，或另作比较。尤其本式没有去掉距直边端点任意近的另一片。将整段距离条件换成只距单根有余量，会改变所需的切口。


## 同时读切口两侧时的一处限制

以下为有限块的纸面检验。以 $X,Y$ 为两端，$A B$ 为量子条件片，$C D$ 为纯态中剩余片。把 $A,C$ 看成靠 $X$ 的两片，$B,D$ 靠 $Y$。令 $Z_A,Z_C$ 是自旋基记录，$Z=Z_A Z_C$。有
$$
 \begin{split}
    I(X:Y\mid AB)-I(X:Y\mid B Z)
        &= I(Z:Y\mid B)-I(A:Y\mid B)\\
        &\quad+I(Z:Y\mid D)-I(C:Y\mid D)\\
        &\le I(Z_C:Y\mid B Z_A)+I(Z_A:Y\mid D Z_C).                \tag{S}
 \end{split}
$$
最后一式允许先后两项分别换记录的读取次序。等号用纯性分别把 $S(XAB),S(XYAB)$ 写成 $S(YCD),S(CD)$，读后也逐结果用纯性。特别，若仅去掉 $A$，其余片都在 $D$，代价至多 $I(Z_A:Y D)$，无需 $A$ 和仍作条件的 $B$ 相离。两侧同读时则同时出现 $A,D$ 和 $C,B$ 两个交叉。

即使有所有共同钉扎后的普通量子互信息上盖，只支付其中一处交叉仍有障碍。这里给**严格正振幅、铁磁两体、无场**的有限例子。还给出[镜面对比较 (18)](disk.md#正则纯化中两个镜面对的比较边界)的加强检验。这些都是一般比较不等式的边界，不是对题定三维原格的反例。

### 弱耦合时的切分

取固定有限图，对每边给定实非负 $J_{ij}$，自旋基中的归一振幅正比于
$$
             \exp\left(\epsilon\sum_{ij}J_{ij}s_i s_j\right).
$$
允许先在任意站集钉住任何图样。对余下纯态的一次二分，写 $M$ 为过切口的耦合矩阵，行、列分别在两侧。令
$$
         H(M)=\operatorname{tr}(M M^{\mathsf T}
                                     \log(M M^{\mathsf T})),\qquad
                   0\log0=0.
$$
则切分熵为
$$
       \epsilon^2\left[(1-\log\epsilon^2)\|M\|_F^2-H(M)\right]
                       +O(\epsilon^3|\log\epsilon|).               \tag{T}
$$
事实上在两侧均匀自旋向量的正交补上，一阶振幅就是 $M$，用每个单站自旋函数作为单位向量即可。另一侧常数向量方向上的一阶项只来自本侧相互作用和钉扎所生的单体场。各侧作一阶正交变换将这些项吸收到常数向量，余项在固定维数下为 $O(\epsilon^2)$。大奇异值以外的奇异值是 $\epsilon$ 乘 $M$ 的奇异值加 $O(\epsilon^2)$，平方和以归一性补回即得 (T)。所有钉扎下误差一致。

两个受测端之间的图距离至少三时，单端与并端的过切矩阵只差把两张行表拼起来，两表的非零列互不重合。故 (T) 的所有主项在互信息中都消失，普通量子互信息为 $O(\epsilon^3|\log\epsilon|)$。先读任意其余站也不会缩短距离。

### 只留一处交叉

取六站单位权路径
$$
                     X\ \text{—}\ A\ \text{—}\ C\
                       \text{—}\ B\ \text{—}\ D\ \text{—}\ Y .
$$
因而 $I(X:YBD),I(Y:XAC),I(A:D)$ 及其一切其余站先读版本均为上述小量。但
$$
          I(X:Y\mid A B)=c_0\epsilon^2
                              +O(\epsilon^3|\log\epsilon|),\qquad
          c_0=\int_0^\infty
           \log\left(1+\frac{t^{-5}}{(1+4/t+3/t^2)^2}\right)dt>0.   \tag{U}
$$
要算系数，可对各表用
$D_M(t)=\det(I+M M^{\mathsf T}/t)$。凡 $H$ 的线性组合中 $\|M\|_F^2$ 同系数之和为零，组合就等于相反系数的 $\int_0^\infty\log D_M(t)\,dt$ 组合。这由对每个本征值 $u$ 积分 $\int_0^T\log(1+u/t)dt=u(1+\log T-\log u)+o(1)$ 得到。令 $z=1/t$，在 $XAB,YAB,AB,XYAB$ 四个切分上，行列式依次是
$$
       1+3z+z^2,\quad 1+5z+6z^2+z^3,\quad
       1+4z+3z^2,\quad 1+4z+3z^2 .
$$
前两者之积比后两者之积多 $z^5$，即 (U)。

### 镜面对的全部钉扎

取上下两行，各四枚自旋。令 $\sigma,\tau$ 分别为两行，振幅矩阵为
$$
       W(\sigma,\tau)\ \propto\
                         \exp(\epsilon\sigma^{\mathsf T}M\tau),
       \qquad
       M_{ii}=1,\quad M_{i,i+1}=M_{i+1,i}=1/4 ,
$$
其余为零。$M$ 正定，$W$ 也正定。后者可将指数展开为点 $M^{1/2}\sigma$ 的各阶对称张量的内积之和。若二次型为零，所有多项式矩皆为零，在这有限个相异点上插值即得系数全零。故 $W$ 是单行约化态 $\rho$ 的正平方根，整体确为正则纯化。

以 $A,C$ 为第一行首、末站，$B$ 为中间两站。由图距，$AA^*,CC^*$ 的普通量子互信息，包括任意中间站共同钉扎后的上确界，仍为 $O(\epsilon^3|\log\epsilon|)$。反之写 $K=M M^{\mathsf T}$，以 $K_S$ 记主子阵。则
$$
 \begin{aligned}
       I_\rho(A:C\mid B)&=c_1\epsilon^2
                                   +O(\epsilon^3|\log\epsilon|),\\
       c_1&=\int_0^\infty
         \log\frac{\det(tI+K_{AB})\det(tI+K_{BC})}
                        {\det(tI+K_B)\det(tI+K)}\,dt>0.             \tag{V}
 \end{aligned}
$$
一侧子集对余下全部系统的过切矩阵恰为 $M$ 的相应行，故再用 (T) 和上面的行列式积分。对中间两站作 Schur 补，被积对数非负。其非对角元为
$$
      K_{AC}-K_{AB}^{\rm cross}(tI+K_B)^{-1}K_{BC}^{\rm cross},
$$
上标表示行列分属两组的长方块。$K_{AC}=0$ 在这里指首末站之间的**单个元素**。两个长方块的乘积严格正，故充分大 $t$ 时非对角元不为零。

两例都可取 $\lfloor\epsilon^{-5/2}\rfloor$ 个独立副本，令各对应组为同一端。任意自旋钉扎后仍逐副本分解，列出的普通互信息上确界都趋零，而 (U)、(V) 的条件量都趋无穷。故仅用这些普通信息的大小，连有共同有限上盖推出目标有共同有限上盖也不成立。题定模型的固定耦合、跨尺度几何及三维 Gibbs 结构没有在这些例子中实现。


## 半平面的有限增量没有对偶误差

设 $H=\{z<0\}$。若 $A$ 是 $H$ 外任意有限站组，写 $q(A\mid H)$ 为 $S(AE)-S(E)$ 沿 $E$ 有限穷尽 $H$ 的极限。由强次可加性及维数界存在。对同一张随机格子，几乎必然对每个这样的 $A$ 有
$$
         \boxed{\quad q(A\mid H)+q(A\mid H^c\setminus A)=0.\quad}   \tag{W}
$$
这里仅指有限站组熵增的对偶等号。没有断言两个无限区域的 von Neumann 代数彼此恰为交换子。

记左端为 $\Delta(H,A)$。它由弱单调性非负，且在 $A$ 下单调。确实若再加有限组 $T$，差正是 $\Delta(H\cup A,T)$。取 $0\le f\le1$ 为光滑紧支函数，在 $[-1,1]$ 上为一，支于 $[-2,2]$。先固定 $h>0$，以
$$
              A_L=\{(x,z):0<z<h f(x/L)\}
$$
为扩大后的有限站组。按 $z=t f(x/L)$ 先后扫入，$0<t<h$。在每一根的两项条件中，一项为当前图下全部站，另一项为当前图上全部站，均去掉根。后一项按逆序展开。零测边界照旧略去。

该图在每个接点两侧均可放相切的半径 $D=c L^2/h$ 的开盘，$c$ 只依赖 $f$。事实上任一点到过接点的切线的有向距离，其绝对值至多 $h\|f''\|_\infty/(2L^2)$ 乘两点距离平方。将圆心放在法向的 $\pm D$ 处即得，取 $c\|f''\|_\infty<1$ 即可。每一项根熵增从上由相应盘给定的熵增控制，按格胞平移与转角积分得
$$
           0\le\mathbf E \Delta(H,A_L)
               \le 2 h L\|f\|_1\, h_{\rm disk}(cL^2/h)
               \le C_f\, h^2/L .
$$
这里 $h_{\rm disk}(D)$ 非增，且 $2\pi\int_0^D s h_{\rm disk}(s)\,ds=O(D)$，故 $h_{\rm disk}(D)=O(1/D)$。单调性用固定根同切线的内含盘。任意固定有界窗内的有限站组均被 $A_L$ 覆盖，只须先选足够大的 $h$。取可数穷尽即得 (W)。改变半平面边的方向和高度也适用，固定参数逐一成立，积分式用 Fubini 即可。

特别取 $U_w=\{z>w\}$、$G_w=\{0<z<w\}$，且 $A\subset G_h$ 有界，$w>h$。对 $U_w$ 内任意有限组 $V$，有
$$
 \begin{aligned}
     I(A:V\mid H)
      &\le q(A\mid H)+q(A\mid G_w\setminus A)\\
      &=q(A\mid G_w\setminus A)
                   -\lim_{t\to\infty}q(A\mid G_t\setminus A).
                                                                    \tag{X}
 \end{aligned}
$$
第一式只用弱单调性，第二式由 (W)。故若对顶边升高估计右边，只须支付有限升高的差并让高度趋于无穷。不需要同时假设无限条带的对偶。


## 升高上半面的有限窗估计

本节不把无限水平线上求导当成已知。沿用 (I) 的 $F(l,w)$ 和 $U_w(x,y)$。令
$$
       E(w,l)=F(l,w)-l p(w),\qquad E_\infty(w)=\lim_{l\to\infty}E(w,l).
$$
对固定 $w$，$E(w,l)$ 非负、非降、凹，且 $E_\infty(w)$ 有限。实际上两张相邻的宽 $w$ 半无限条带互信息为 $E_\infty(w)$。先固定一侧长度 $l$，由矩形熵沿长度的凹性，另一侧趋于无限时恰为 $E(w,l)$。两侧接缝附近长 $w$ 的一块可用其两倍熵删去，代价 $O(w)$，其余两条间距至少 $w$。对剩余细条在离接缝距离 $s\asymp 2^j w$ 的档上用[薄翼 (7)](ribbon.md)从无穷向内求和，给统一上盖。故 $E_\infty(w)=O(w)$ 于大 $w$。由互信息表示，$E_\infty$ 及每个 $E(\cdot,l)$ 均非降。

仍以 $H,U_w,G_w$ 为 (X) 的两半面和中条。设 $A\subset[-a,a]\times(0,h)$，$s\ge 2h$。写
$$
\begin{aligned}
   e(w,x)&=U_w(x,\infty)-p'(w),\\
   T(s,m)&=\frac12[E_\infty(2s)-E_\infty(s)]
                   -\int_s^{2s}dw\int_0^m e(w,x)\,dx .
\end{aligned}
$$
$p'(w)$ 取几乎处处的值，正是给定下方宽 $w$ 无限长条后的平直根熵增。对此在固定有限长度上先升高顶边，除以长度后送长度到无穷，按根熵有界和单调性收敛即可。于是 $e\ge0$。有
$$
 \boxed{\begin{aligned}
     T(s,m)&\ge \int_s^{2s}dw\int_m^\infty e(w,x)\,dx\ge0,\\
     0\le\ &\mathbf E[q(A\mid G_s\setminus A)
                           -q(A\mid G_{2s}\setminus A)]\\
         &\le 2(a+m)\int_s^{2s}[p'(w-h)-p'(w)]dw+2 T(s,m)\\
         &\le C(a+m)h/s^2+2 T(s,m).
 \end{aligned}}                                                     \tag{Y}
$$
第一行允许差严格为正。这里没有把质量在水平远端不逃逸另作假设。

具体地，先把条带截在 $[-L,L]$，$L>a+m$，按顶边高度逐站展开。记 $G_{w,L}$ 为截后的条带。移动顶边根 $i=(x,w)$ 的费用为
$$
     q(i\mid G_{w,L}\setminus A)-q(i\mid G_{w,L}) .
$$
在 $|x|\le a+m$，利用 $G_{w,L}\setminus A$ 含有上靠的宽 $w-h$ 矩形。先固定 $s,h,m,a$ 送 $L\to\infty$，得到第二行上盖的第一项。下面只写右半侧，其余情形作水平反射。

在 $a+m<x<L$，前一条件含有 $(a,L)\times(0,w)$，故平均根差至多
$$
                     U_w(x-a,L-x)-U_w(x+L,L-x).
$$
先在 $a<x<L$ 积分，恰得
$$
            \partial_w F(L-a,w)-\frac12\partial_w F(2L,w)
                +\int_0^a U_w(L+y,L-y)\,dy .
$$
用反射分半即可核对。在 $s<w<2s$ 上积分，送 $L\to\infty$，长度项 $-a[p(2s)-p(s)]$ 与末项相消，余下正是 $E_\infty$ 高度差的一半。再减去固定近段 $a<x<a+m$ 的同一上盖，其极限是 $e(w,x-a)$ 的相应积分。这样所得的远段非负，且由 Fatou 至少为第一行右边。有限窗上的原熵差由单调条件的穷尽趋于 (Y) 的目标。最后利用 $p$ 凹及 $p(\infty)-p(w)=O(1/w)$，有 $p'_+(u)\le C/u^2$，故积分差至多 $C h/s^2$。

例如 $a=O(h)$ 时，取 $s_j=2^{j+1}h$、$m_j=s_j\sqrt{s_j/h}$，(X)、(Y) 给
$$
            \mathbf E I(A:U_{2h}\mid H)
                   \le C+2\sum_{j\ge0}T(s_j,m_j).                  \tag{Z}
$$
左边按有限上半面读数的穷尽理解。一个充分条件是 $T(s,m)\le C(s/m)^\eta$ 对某个 $\eta>0$、$m\ge s$ 成立。远项还未证明可和。只给 $e$ 的点态长距衰减，无从在 (Y) 中直接把第一行的方向反过来。


## 两枚异侧圆弧相切处的局部比较

本节与 (Y) 的条带远端问题无关。采用[凸处切断](../../20261214-fixed-point-subtraction/work/bridge.md)、[凹口反转](../../20261214-fixed-point-subtraction/work/reverse.md)及[直扫](../../20261214-fixed-point-subtraction/work/sweep.md)的候选输入。取给定的两个正紧半径段，$r=N\rho,\ R=N\beta$。在原点附近用水平、竖直坐标 $(x,z)$，令
$$
   f_{r,R}(x)=
       \begin{cases}
             R-\sqrt{R^2-x^2}, &x\le0,\\
             -r+\sqrt{r^2-x^2}, &x\ge0 .
       \end{cases}
$$
设任意两个条件片 $K_1,K_2$ 在 $B_{\epsilon N}(0)$ 内完全等于这条图的下方。在其外允许随参数甚至根的位置改变。记 $h(K;i)$ 为给定不含根的站集后加入 $i$ 的有根熵增。无界条件取有限站组穷尽。令 $ds_i$ 为两圆弧上的弧长。下文所有几何先作相同的格胞平移与转角，根形式只需转角。则存在 $c,C>0$，使
$$
 \boxed{\displaystyle
     \int d\rho\,d\beta\int_{|i|<cN}
         N\,\mathbf E_*\big|h(K_1;i)-h(K_2;i)\big|\,ds_i
         \le C\left(1+\int_{cN}^{CN} L(v)\,dv\right).}            \tag{AA}
$$
内层积分仅在接头两侧的公共弧上。常数只依赖半径段和 $\epsilon$，可取更短的固定正弧。右端也可用
$$
           C\left(1+\int_c^C d_{N v}(C N,C N)\,dv\right)           \tag{AB}
$$
替换。这里的 $d$ 为给定整盘后的两条直臂条件互信息，故不必取原格首斜率。特别在[双直边闭环 (13)](loop.md)的零直长版本，把另一侧朝上重新摆正后，可把接头附近的条件换成交换两盘角色的一份局部图。若只用角长 $\delta$ 及正弦权，误差至多 (AB) 乘 $C\delta$。本节不直接给交换后根增量的绝对上盖。

### 先处理两个二次接头

设 $U,V$ 为两个不交的读入组，条件为 $B$。在尺度 $N$ 的有界片内，$U,V$ 的闭包只在两点 $p_1,p_2$ 相交，$V$ 在远处可无界。约定每处的小邻域中，$B$ 与 $B U V$ 的边界是两条相切圆弧，分处下、上侧，$U,V$ 是夹层在接点左右各一半。接点两侧沿同侧圆弧延续，半径为 $N$ 的固定正倍数。第一处从条件看两条弧严格外凸，第二处严格内凹。还要求在每个近端之外可用分隔圈分开其余各对，分隔圈与自由边的横交处是真圆弧，有固定几何余量。下文直接指明所用的圈。

在每个接点取小半径 $\xi N$ 的近端 $U_i,V_i$，余片为 $U_0,V_0$。按链式两端各先读余片，再读两近端。同一接点的两近端以外，其余项都是正距的条件量。在所用图上，可对一对余片以包住整段 $U$ 的圈作切割，但在两端改为在 $\xi N/2$ 处横切。此处两近端未入条件，穿过的是 $B$ 的弧。若一边是近端、对边为余片，则在该近端那一侧把切线移到对边方向、距端 $\xi N/2$ 处。在本侧沿原来的长圈绕行，另一个接点可在距端 $\xi N/2$ 的空段横切，或直接在两个接点之间的 $U_0$ 已经入条件处横切。若另一处已加入某片，穿过的是 $B$ 或 $B U V$ 的真弧，避开切片的截点。不同接点的近端项用包住一处的圈。这些费用由凹口反转稿的两轮切断支付。

对同一接点两近端，写 $B'$ 为实际前序条件。凸端在 $B'$ 一侧放切盘 $J$，半径 $d$ 在固定小倍 $N$ 的一段中，$d>16\xi N$。盘在条件内，$U_i,V_i$ 均处在盘顶支撑线的下方。置
$$
          B_0=J\cup(B'\cap B_{d/4}(p_i)),\qquad C'=B'\setminus B_0 .
$$
由链式
$$
   I(U_i:V_i\mid B')\le I(U_i:V_i\mid B_0)
                             +I(U_i:C'\mid B_0 V_i).
$$
第二项用半径 $d/8$ 的圈横切，此时离两个截点都有余量，穿过的两处均严格凸。第一项把 $B_0\setminus J$ 依左右分给两翼，仍由链式至多是给定整盘后的两臂量。两翼在距顶 $d/4$ 内，故直臂长 $2d$ 足够。凹端先将同一接点的整项用纯性换成以 $(B'U_i V_i)^c$ 作条件，此时局部正好变成凸端。若有无界片，取整份有限条件或其对偶一侧的有限穷尽，下盖和上盖均在上述固定有界窗内截断。特别，以下可先用有界 $V$ 做此分解，最后将它扩大。每个终端直扫量都可在几何允许的一段盘径上平均，给 (AB)。这一步没有用接点处两条量子薄翼的普通互信息代替其条件量。

### 使两端的法向速度都二阶消失

先在物理坐标中固定一组半径 $\rho_0,\beta_0$。右盘心 $C_0=(0,-\rho_0)$，左盘心 $O_0=(0,\beta_0)$。在接头右方选下盘的上弧一点 $p_1$，左方选上盘的下弧一点 $p_2$。从各自圆心看，两点距原接头的转角都是某个固定小量 $\alpha>0$。两点和沿弧再延伸同样长度的两段仍在公共邻域深处。记相应盘的外法向为 $n_1,n_2$。

固定这两点和法向，让半径变为 $\rho,\beta$，圆心为
$$
          C=p_1-\rho n_1,\qquad O=p_2-\beta n_2,
              \qquad |O-C|=\rho+\beta .
$$
以 $\rho$ 为递增参数。写 $n=(O-C)/|O-C|$。在起点附近有唯一的光滑解，且
$$
        \frac{d\beta}{d\rho}=-\frac{1-n\cdot n_1}{1+n\cdot n_2}<0 .
$$
分子和分母起初都等于 $1-\cos\alpha$。两盘保持外切，接点 $C+\rho n$ 也只作小幅移动。对右边弧上一点，用 $m$ 记从 $C$ 看的外法向，左弧则从 $O$ 看。朝图上方的法向速度分别为
$$
      1-m\cdot n_1,\qquad
           -\frac{d\beta}{d\rho}(1-m\cdot n_2).                   \tag{AC}
$$
两者非负，各自在对应固定点二阶消失，在活动接头及其两边一段统一严格为正。取足够小但固定的参数窗，在固定空间标架里两段及其外延都始终是图，且随时间单调升高。在运动接头处两侧的法向速度相等。按接头和其切向重新摆正，恰是 (AA) 的几何。随机平移与转角平均允许作这样的刚体换元。

### 同一张原格上的夹取

在这两点及其外延处取一个固定的窄矩形窗，长边分居整套图上下，有正余量。$B$ 取窗内起始图的下方。$U$ 取初末两图之间、横坐标在 $p_2,p_1$ 之间的部分。$V$ 取两侧外延内的其余夹层和整个窗外，后者可先取任意有界穷尽。两端正是前段中的二次接头。$U$ 和各侧夹层都是沿横坐标的窄片。所用分隔圈只需在上、下两条水平空带内走过若干横坐标区间，再于所选空段沿竖直方向横切。遇到已读的夹层时，沿竖直线只穿过更新后的上边。圈不必碰窗的边缘。在 $U_0$ 中另选横切时避开全部时刻的移动接头，取固定点稍向内的一段。

在一份格站样本里令 $U_{<\rho}$ 为已进入的部分。对每个新根 $i$，两个真实条件均夹在 $B U_{<\rho}$ 与 $B U_{<\rho}V$ 之间。故根差的绝对值至多
$$
                    I(i:V\mid B U_{<\rho}).
$$
如遇无界条件，先对有界窗外所含的两份条件作有限截断，最后用条件穷尽。扩到全部 $U$ 中的根求和，正好是 $I(U:V\mid B)$。用格胞平移把和换成 $N^2\,d\rho$ 乘物理弧长及 (AC)，在接头中段速度有固定正下盖，得 (AA) 中的一参数积分。

最后允许初始 $\beta_0$ 在一个小区间内变化，点和法向随各自的初始图选取，沿每条路径则保持不动。映射 $(\rho,\beta_0)\mapsto(\rho,\beta(\rho;\beta_0))$ 的第二坐标对 $\beta_0$ 的导数在起始截面为一，故局部有共同正上下界。参数小窗可以跨过初始截面，取足够小的双侧区间并由较小的 $\rho$ 开始扫即可。用有限个这样的窗覆盖给定紧段，完成 (AA)。


## 单圆弧的另一侧

[远根上盖](guard.md)比较整盘与加上远站后的熵增。以下补上从盘内去掉远站的方向。采用[凸体加线段的下界](support.md#方向导数的下盖与均值)，仍保留原格 $L$。设 $D_R$ 为半径 $R$ 的盘，$i$ 为边界根。任一条件片 $W$ 在距 $i$ 不足 $\epsilon R$ 的开球内与 $D_R$ 一致。可任意改变其余站，则
$$
    \boxed{\displaystyle
       \int_N^{2N} R\,\mathbf E_*
          |h(W;i)-h(D_R;i)|\,dR
           \le C_\epsilon\left(1+\int_{c_\epsilon N}^{C_\epsilon N}
                                                   L(v)\,dv\right).} \tag{AD}
$$
对远处增加的站用远根上盖即可。下面证明向内删站的部分。证明也允许远部依赖根和原格样本，因上盖时可先换成所有容许的远站。若两份条件在公共弧附近都等于盘外，则用纯性换到内侧。用到无限补片时，只须有相应的有限增量对偶，例如取有限盘或有界区域与其补片。

### 两种半径向相反方向改变

取 $0<\alpha<1/4$ 足够小，另取小半径 $\rho$，$\rho/N$ 在固定小正数的紧邻域内。用同一中心为原点，构造
$$
     K=D_\rho+\left[D_{R-\rho}(0,(R-\rho)\cos\alpha)
                    \cap D_{R-\rho}(0,-(R-\rho)\cos\alpha)\right].
$$
加号为 Minkowski 和。上、下两弧半径 $R$，各半张角 $\alpha$。上弧所在的整枚盘包含 $K$，下弧同样。左、右两弧半径 $\rho$，各自的整枚切盘都在 $K$ 内。选 $\alpha,\rho/N$ 小到使整个 $K$ 的直径小于 $\epsilon R/2$。在上弧中间半段的任一根处，将上弧盘摆成目标盘，便有 $K\subset W$。所以只须上盖 $h(K;i)-h(D_R;i)$ 在这段圆弧上的积分。转角平均后，每枚根都可比较同一个最大删站量。

固定 $\alpha$，令 $\dot R=-1,\ \dot\rho=\tan^2\alpha$。以从竖直向上起算的外法向角 $\theta\in[0,\pi/2]$ 为例，支撑函数与其导数为
$$
 \begin{array}{c|c|c}
      & \text{支撑函数}&\text{法向速度}\\ \hline
   \theta\le\alpha&
       R-(R-\rho)\cos\alpha\cos\theta&
                 \cos\theta/\cos\alpha-1\\
   \theta\ge\alpha&
       \rho+(R-\rho)\sin\alpha\sin\theta&
                 \tan^2\alpha(1-\sin\theta/\sin\alpha).
 \end{array}
$$
上、下弧速度非负，且在各自中间半段有严格正下界。左、右弧速度非正。两种速度切换的地方恰为零。

置 $\mathcal B(K)=S(K)-aP(K)/(2\pi)$，$P$ 为周长。按[有号一阶公式](support.md)，各弧对 $\dot{\mathcal B}$ 的贡献为
$$
      \int v_n\left[h(K;i)-\frac{a}{2\pi R_{\rm 弧}}\right]ds_i .
$$
此处 $h(K;i)$ 先取转角平均。插入相应整盘的 $h_{\rm disk}(R_{\rm 弧})$，所得根差项在四弧都非负。其余部分由
$$
       2R_{\rm 弧}\,h_{\rm disk}(R_{\rm 弧})
                      -a/\pi=L(R_{\rm 弧})-i_{\rm lat}(2R_{\rm 弧})
$$
下盖。于是
$$
  c_\alpha \int_{\text{上弧中半段}}
                  [h(K;i)-h_{\rm disk}(R)]\,ds_i
                  \le \dot{\mathcal B}(K)+C_\alpha [N^{-1}+L(\rho)] .
$$
先使 $\alpha$ 小到整个 $R$ 从 $2N$ 走到 $N$ 时，$\rho$ 的变化仍在容许的小半径段中。代入 $\dot\rho=\tan^2\alpha$，右端的 $L$ 项只须在固定倍率段积分。

最后 $K=D_\rho+Z$，且有中心对称的 $Y$ 使 $K+Y=D_R$，后者因为每一处曲率半径都不超过 $R$ 且没有直边。两次增加线段的总长度各为 $O(N)$，垂向宽度始终至少为 $2\rho$。由支撑方向稿 (1)，
$$
                   b(\rho)-C_\alpha\le\mathcal B(K)
                                   \le b(R)+C_\alpha.
$$
沿路径积分时只需上盖终点余熵减起点余熵，用 $b'=\pi(L-i_{\rm lat})$ 即得 (AD)。上式只对一段真圆弧使用。接头两侧曲率恰好异号时，用 (AA) 可直接取得不依赖首斜率的 (AB)。


## 真接头的两种带权二根式

接[闭环 (13)](loop.md)与[二根扰动](../../20261214-fixed-point-subtraction/work/pivot.md)。以下取直长零，$t$ 在 $(0,\pi)$ 的固定紧段内。令 $d=R+r$，下盘 $D$、上盘 $H$ 的圆心依次为 $C=(0,-r),O=(0,R)$，半径分别为 $r,R$。沿用 $\Omega=\Omega_t$ 表示环段，$B=R+2r$ 为外半径。前圆帽与内、外圆弧上的点分别为
$$
 \begin{aligned}
       i_\theta&=C+r(\sin\theta,\cos\theta),\qquad 0<\theta<\pi,\\
       j_u&=O+R(-\sin u,-\cos u),\qquad 0<u<t,\\
       k_u&=O+B(-\sin u,-\cos u),\qquad 0<u<t .
 \end{aligned}
$$
写 $e(\theta)=h_{\rm disk}(r)-h(\Omega;i_\theta)$，$E(u)=h_{\rm disk}(R)+h(\Omega;j_u)$。均取有根转角平均。前者非负因 $D\subset\Omega$，后者非负因 $H\subset\Omega^c$。以 $K$ 表示给定 $\Omega$ 时两根的条件互信息密度，用位置扰动后在有限参数窗上积分。以下右端两根项在去扰动时可读成共同正测试上的上、下极限，不要求逐点密度收敛。

置
$$
          a_t(u)=\sin u-\cot(t/2)(1-\cos u)
                  =\frac{2\sin(u/2)\sin((t-u)/2)}{\sin(t/2)}.
$$
则
$$
 \boxed{\begin{split}
       (\partial_\theta-d\cot(t/2)\partial_R+2\partial_t)e(\theta)
        &=-d\int_0^t a_t(u)
               [R K(i_\theta,j_u)-B K(i_\theta,k_u)]\,du,\\
       (\partial_u+\partial_t)E(u)
        &=-d\int_0^\pi \sin\theta\,K(i_\theta,j_u)\,r\,d\theta .
 \end{split}}                                                       \tag{AE}
$$
第一式的 $R$ 导数固定 $C,r$。一侧的内圆核在另一侧整笔出现。外圆项在用第一式作接点上盖时符号有利。

证明第一式。根 $i_\theta$ 角度增加时，把图绕 $C$ 逆时针转动以固定根。内圆的法向速度 $-d\sin u$，外圆为 $d\sin u$。改变 $R$ 时这两个速度分别为 $-(1-\cos u),1-\cos u$。后端圆帽从外接点向内取角 $\psi\in[0,\pi]$，外法向为
$$
       (-\sin t,-\cos t)\cos\psi+(-\cos t,\sin t)\sin\psi .
$$
转图、改 $R$、改 $t$ 三者在此的法向速度依次为
$$
 \begin{gathered}
 d[\sin t\cos\psi+(\cos t-1)\sin\psi],\qquad
 (1-\cos t)\cos\psi+\sin t\sin\psi,\qquad d\sin\psi .
 \end{gathered}
$$
按所写系数组合，后端速度完全为零。前帽在该组合下也没有法向运动，由两根变分公式得到第一式。第二式在内圆上把根固定，绕 $O$ 逆时针转图并同步增大 $t$，只有前帽的速度 $d\sin\theta$ 留下。

### 读内圆根的理由

以 $\mathcal A$ 表示 $r/N,R/N,t$ 在上述范围内的平滑紧支非负密度积分。另用 $\mathcal A_+$ 表示稍大的固定窗上的有界密度上盖，允许把两半径交换。记
$$
      P_D=d r\int_0^\pi\sin\theta\,e(\theta)d\theta,\quad
      P_H=d R\int_0^t u(t-u) E(u)du,\qquad
      \mathcal L_N=1+\int_{cN}^{CN}L(v)\,dv .
$$
则
$$
       \mathcal A P_H\le C(\mathcal A_+ P_D+\mathcal L_N).          \tag{AF}
$$
事实上在 $u=0$ 邻域，把 $\Omega^c$ 绕接点转半周。所得图在小球中恰与交换 $r,R$ 的新环段一致，新环角任取固定正紧段即可。由 (AA) 再作纯性对偶，$E(u)$ 可按积分换成交换后的 $e(u)$。原环的补片是无界的，但其根增量恰为原来有限环段根增量的负值，由有限区域与余部的纯性即可。$t-u$ 小的邻域另作一次反射，得同样结果。中段则因 $\Omega^c$ 超出 $H$ 的站全距根有固定正余量，直接用[远根 (1)](guard.md)。若只看两个宽 $\eta$ 的端区，替换误差本身至多 $C\eta$ 乘 (AB)。

记 $d\nu=K(i_\theta,j_u)\,rR\,d\theta\,du$。对第二式乘 $dR\,u^2(t-u)$ 并对参数分部。$u=0,t$ 的边界均无项，且
$(\partial_u+\partial_t)[u^2(t-u)]=2u(t-u)$，故
$$
     \mathcal A d^2\int u^2(t-u)\sin\theta\,d\nu
                          \le C\mathcal A_+ P_H .                  \tag{AG}
$$
此处及下文将集成量依作用顺序写在平均号之后。

对第一式取 $\chi_\eta(\theta)=(1-\cos\theta)\chi(\theta/\eta)$，$\chi$ 在 $[0,1]$ 上为一，在 $[2,\infty)$ 为零，非负且有界。$\eta$ 充分小。用角度分部，右端的正两根量为
$$
                \mathcal A d^2\int\chi_\eta(\theta)a_t(u)\,d\nu .
$$
其中任取 $K_0>1$，在 $u>K_0\theta$ 区域的部分至多
$$
      \boxed{\displaystyle
            \frac{C}{K_0}
                (\mathcal A_+P_D+\mathcal L_N).}                   \tag{AH}
$$
确实 $\chi_\eta a_t\le C\theta^2 u(t-u)
             \le(C/K_0)\sin\theta\,u^2(t-u)$，再用 (AG)、(AF)。参数分部时只需再放宽一次固定的测试窗。对可能的指示函数可先用小于其上盖的连续测试，再由非负性取极限。

具体地，若 $P_D[\alpha,\beta]$ 表示只取角区 $[\alpha,\beta]$ 的正弦项，则
$$
 \begin{aligned}
 \mathcal A P_D[0,\eta]\le{}&
      \mathcal A d^2\int_{u\le K_0\theta}
                       \chi_\eta(\theta)a_t(u)\,d\nu
        + C\mathcal A_+P_D[\eta,2\eta]\\
      &+ C\eta\,\mathcal A_+P_D
        +\frac{C}{K_0}(\mathcal A_+P_D+\mathcal L_N).               \tag{AI}
 \end{aligned}
$$
这里 $R,t$ 的导数移到测试函数和显式因子上，只用 $\chi_\eta\le C\eta\sin\theta$。外圆项已丢去。各正二根式先在格站位置扰动下成立，涉及一根的量先固定原格尺度再送扰动到零，所用上盖 (AA)、(AF) 只需在未扰动的平均根量上成立。

### 真接头的一根近片

若在 $e(\theta)$ 中只读出离接点小于 $c_0 r\sin\theta$ 的 $\Omega\setminus D$，记这一次降幅为 $e_0(\theta)$，其中 $c_0>0$ 只依赖两半径之比的紧段。则
$$
       d r\int_0^\eta\sin\theta\,e_0(\theta)d\theta
            \le C N [f'_{r,+}(0)-f'_{r,+}(C\eta N)] .             \tag{AJ}
$$
上方只剩 $x<0$ 且 $-F_r(x)\le z\le F_R(x)$ 的薄缝。沿向右下倾 $\theta/2$ 的方向取新水平轴，以盘心为原点。缝中点的新坐标
$$
        X=x\cos(\theta/2)-(r+z)\sin(\theta/2),\quad
        Y=x\sin(\theta/2)+(r+z)\cos(\theta/2)
$$
满足 $-C r\theta<X<0$、$0<Y<r$。最后一项只用 $F_R(x)\le C x^2/R$，取 $c_0$ 足够小即可。故在新负向直臂内。根的正向投影权为 $\sin(\theta/2)$，且新法向角为 $\theta/2$。统一转角重排给出 (AJ)。在有首斜率的整份直扫饱和列上，右端参数平均的上极限随 $\eta\downarrow0$ 趋零。

(AJ) 的读入条件只有整盘。(AI) 的两根信息给定整片 $\Omega$，已含更远的近壁。没有把两者直接相同。当前剩余的接头问题可取为 (AI) 中 $u\le K_0\theta$ 的真实二根项。


## 从内圆弧换到它的切线

同时读真正的帽根和一条延长切线上的根，可先去掉两个角比很悬殊的部分。本节取 $r,R\asymp N$，小常数 $a,b,c,v_*$ 满足 $a$ 远小于 $r/N,R/N$，$4b<a$，$c$ 远小于 $b$，$R\sin v_*<bN/4$。坐标和前帽 $i_\theta$ 仍用 (AE)。保留整盘 $D$，在 $-aN<x<0$ 的上侧添入
$$
     -F_r(-x)<z< f_v(-x),\qquad
     f_v(y)=
       \begin{cases}
          F_R(y),&0\le y\le R\sin v,\\
          y\tan v+R(1-\sec v),&y\ge R\sin v .
       \end{cases}
$$
记所得图为 $G_v$，$0\le v\le v_*$。它随 $v$ 扩大，活动边的根为
$$
    z_{v,s}=(-R\sin v,R(1-\cos v))+s(-\cos v,\sin v),
            \quad 0<s<S_v=(aN-R\sin v)/\cos v .
$$
令
$$
 \begin{aligned}
    e_v(\theta)&=h_{\rm disk}(r)-h(G_v;i_\theta),&
    q_v(s)&=h(G_v;z_{v,s}),\\
    k_v(\theta,s)&=K_{G_v}(i_\theta,z_{v,s}),&
    g(s)&=g_{cN,\,2bN}(s),\qquad M_*=\int_0^{bN}s g(s)\,ds.
 \end{aligned}
$$
$g$ 为半径 $cN$、直长 $2bN$ 的圆头条上直边根读数，距其中一个接点 $s$。按 (AE) 的方法用两根位置扰动。以 $0<\theta<\eta$ 为前角窗口，以 $\mathcal A$ 表示固定紧半径倍率窗上的光滑平均，$\mathcal A_+$ 仍为放宽后的平均。令
$$
  \mathcal P_N=\mathcal A_+
               \left[d r\int_0^\pi\sin\theta\,e_{v_*}(\theta)d\theta\right],
                 \qquad d=r+R .
$$
这里的 $G_{v_*}$ 包含于任一固定正环角的真实零直长环段，只须先把 $a$ 取得足够小。因而 $\mathcal P_N$ 可用相应的真实角量上盖。

在 $(\theta,v,s)$ 空间取非负测度
$$
           d\Gamma=d r\sin\theta\,s k_v(\theta,s)\,d\theta\,dv\,ds .
$$
下面的上盖涉及 $\mathcal A\Gamma$。第一式还允许用整个角窗。
$$
 \begin{aligned}
     \partial_v e_v(\theta)&=\int_0^{S_v}s k_v(\theta,s)\,ds,\\
     \mathcal A\Gamma\{0<v<\lambda\theta,\ 0<\theta<\eta\}
       &\le C_\lambda\mathcal A_+
              \{N[f'_{r,+}(0)-f'_{r,+}(C aN)]\},
                                      \qquad 0<\lambda<1,          \tag{AK}\\
     \mathcal A\Gamma\{0<\theta<\epsilon v,\ 0<s<bN\}
       &\le C\epsilon(1+|\log\epsilon|)
                               [\mathcal P_N+ M_*],
                                      \qquad 0<\epsilon<1/4.       \tag{AL}
 \end{aligned}
$$
对 (AL) 的第一个子区 $s\le N\theta$，可允许 $s<S_v$。两式都先在扰动下对正核求和，再取上极限。$M_*$ 在原格取值。第一式用切线的法向速度恰为 $s$，竖直截口不动。在 (AK)，把 $v$ 从零积分到 $\min(\lambda\theta,v_*)$。上方全部新增片都在向右下倾 $\lambda\theta$ 的负向直臂内。事实上 $f_v(y)\le y\tan v$，旋转坐标如 (AJ) 后上边不超过当时盘顶，横向伸长仅为 $O(aN)$，这里可取 $\eta<a$。根角换为 $(1-\lambda)\theta$，再按直扫的根式积分。

### 三个正速度

对 (AL)，先算 $s\le N\theta$。保持右帽及根不动，让 $R$ 减少，$v$ 不动。左侧整区只增，切线处法向速度为 $1-\cos v$。因此
$$
          -\partial_R e_v(\theta)
                 \ge(1-\cos v)\int_0^{S_v} k_v(\theta,s)ds.
$$
对 $R$ 分部后，取 $s\le N\theta$ 的上界，并用 $e_v\le e_{v_*}$，剩下的比值积分由
$$
        \int_{\theta/\epsilon}^{v_*}
                     \frac{\theta}{v^2}\,dv\le\epsilon
$$
控制。总代价至多 $C\epsilon\mathcal P_N$。这一步允许 $S_v$ 随 $R$ 动，因为只上盖内部的根，并在全部形状变化中使用原来的固定竖直截口。

其次算 $N\theta<s\le Nv$ 且 $s<bN$。保持 $z_{v,s}$ 这枚根不动，令 $r$ 增、$R$ 等量减，$v,s$ 不变。图形向左移动 $\sin v$，向上移动 $1-\cos v$，再叠加两圆半径变化。前盘外法向 $n=(\sin\theta,\cos\theta)$ 上的总速度是 $1-\cos(\theta-v)$，在盘的其余露出部分亦按同一法向式计算。上方内弧为 $1-\cos(u-v)$，左截边速度为 $\sin v$，整段切线速度为零。因而
$$
       -(\partial_r-\partial_R) q_v(s)
                  \ge c_1v^2\int_{\theta<\epsilon v}
                                           k_v(\theta,s)\,r\,d\theta .
$$
在 $0<s<3bN/2$ 都有 $|q_v(s)|\le g(s)$。取长度 $2bN$ 的切线，从内弧切点向左延长。其下方以小半径 $cN$ 作圆头条，含于 $G_v$，上方作同样一条则含于补片。上条可用上盘沿切线平移或直接用切线一侧。下条在内弧处用切线支撑，向右越过原点时用半径 $cN<r$ 的上圆弧从下比较。其在 $x=0$ 处的高度和斜率都非正，随后下降的二阶导数绝对值至少 $1/(cN)$，而所经过的右帽近段二阶导数绝对值至多 $2/r$。左端和下侧留有固定余量。两条的根都在相同直边位置。该比较在扰动时也用同一套根增量及几何包含。

对两半径分部，利用根的位置参数 $s$ 不随半径而变，所余比值积分为
$$
  \int_{s/N}^{v_*}\frac{\min(s/N,\epsilon v)}{v^2}dv
                   \le C\epsilon(1+|\log\epsilon|).
$$
所以第二段总价不超过 $C\epsilon(1+|\log\epsilon|)M_*$。若先对直边根和帽根都放弃对两者间距的约束，会多出随格数增长的对数。

最后算 $Nv<s<bN$。以切线方向平移使根固定，并取导数 $\partial_s-\sin v\,\partial_r$。在整枚前盘上的法向速度是 $\sin\theta\cos v-\sin v$。上方内圆为 $\sin(u-v)\le0$，左截口速度为 $-\cos v$，其余盘边仍用同一前盘式，有正速度的点只可能在前半圆。由两根变分
$$
    c_2 v\int_{\theta<\epsilon v} k_v(\theta,s)\,r\,d\theta
       \le(\partial_s-\sin v\,\partial_r)q_v(s)
                              +\int_0^\pi\sin\theta\,k_v(\theta,s)\,r\,d\theta .
$$
为避免单个端点读数，在第三段把上端由 $bN$ 放宽到 $b'N$，$b<b'<3b/2$，按 $b'$ 平均。用 $\sin\theta\le\epsilon v$，乘 $d\,s$ 并分部。最后一项付 $C\epsilon\mathcal P_N$。对 $\partial_s$ 项，除两个端值外只须上盖
$$
          C N\int_0^{v_*}dv\int_{Nv}^{3bN/2} g(s)ds \le C M_*.
$$
下端值同样换元，上端平均后用 $g(2bN-s)=g(s)$，所用区间 $bN/2<s<bN$ 上 $s$ 与 $bN$ 可比。对 $\partial_r$ 项按半径分部，亦至多 $C M_*$。至此即得 (AL)。

(AK)、(AL) 之间仍有 $v,\theta$ 相当的区域。长切线接近竖截口的 $s>bN$ 部分也还未在 (AL) 中支付。以上估计不是对 $M_*$ 既有统一上盖的断言。


## 正首矩只能向等法向转移

继续用 (AK) 的图，参数窗在放大后仍在一份固定正紧段，常数可以按这些段统一。写
$$
   M_r^{a}(\eta)=\int_0^{\eta N}s g_{r,\,aN}(s)\,ds,\qquad
   \mathcal D_N(a)=\mathcal A_+\{N[f'_{r,+}(0)-f'_{r,+}(C aN)]\}.
$$
以下取 $0<\sigma<1/4,\ 0<\eta<b/4,\ 2\sigma\eta<v_*$，还取 $0<\lambda<1$，并令
$$
         \mathcal R_N(\lambda)
                 = C_\lambda \mathcal D_N(a)+(1-\lambda)\mathcal P_N.
$$
对 $0<\delta<1/2$ 置
$$
    \mathcal X=\{0<s<\eta N,\quad 0<v<2\sigma s/N,\quad
                 (1-\delta)v\le\theta\le v/\lambda\}.
$$
用 (AK) 同一份 $\Gamma$，有
$$
 \boxed{\displaystyle
  \mathcal A M_r^{a}(\eta)
    \le \mathcal A\Gamma(\mathcal X)
       + C\Big[(\eta/b)^2+\sigma/\delta\Big]M_*
       + C\big(\sigma^{-1}+\delta^{-1}\big)\mathcal R_N(\lambda)
       + C_\lambda\mathcal D_N(a).}                               \tag{AM}
$$
$\mathcal A_+$ 可按需要再放宽一次。端点误差在有整份直扫饱和时可以先固定 $\lambda$，再把 $a$ 取得充分小。该式未把 $\mathcal P_N$ 或 $M_*$ 预设为有界。

### 从零角到一段很短的内弧

在 $v=0$，$G_0$ 含于长度 $aN$ 的通常圆头条，故 $q_0(s)\ge g_{r,aN}(s)$。现在增大 $v$ 并绕 $O$ 逆时针转，使整段左切线及其根 $z_{v,s}$ 固定。原盘各露出弧的速度为 $d\sin\theta$，按同一法向从上往右量起。左竖直截口的速度为 $z-R\le0$，内圆和切线不动。故
$$
     -\partial_v q_v(s)\le d\int_0^\pi
                                       \sin\theta\, k_v(\theta,s)r\,d\theta.
                                                                    \tag{AN}
$$
在 $s<\eta N$ 上，把终点 $v$ 于 $[\sigma s/N,2\sigma s/N]$ 取均值。由 (AN)，原来正的首矩至多是 $s<\eta N,\ v<2\sigma s/N$ 范围内的 $\mathcal A\Gamma$ 加这份终点的正部首矩。

为付正部，置
$$
    J(v,s)=r\int_0^\pi(\sin\theta\cos v-\sin v)_+
                                      k_v(\theta,s)\,d\theta .
$$
(AK) 实际给出
$$
        \mathcal A_+\int_0^{v_*}dv\int_0^{S_v} d\,s\,J(v,s)\,ds
                                             \le \mathcal R_N(\lambda).
                                                                    \tag{AO}
$$
在 $v<\lambda\theta$ 直接用 (AK)。其余部分有
$(\sin\theta\cos v-\sin v)_+\le(1-\lambda)\sin\theta$，用第一式。这里用 $v_*<a$，对 $\theta\ge a$ 可将比较倾角换成 $\min(\lambda\theta,v_*)$。所需臂长仍为 $C aN$，新角的斜率至少 $1-\lambda$，投影权仍可比较。正部的端角 $\pi$ 不会引入额外项。

由 (AL) 中第三种速度，
$$
                  (\partial_s-\sin v\,\partial_r)q_v(s)\ge-J(v,s).
$$
固定 $v$，沿 $r'=r-(s'-s)\sin v$ 积到 $s'\in[bN,3bN/2]$ 再平均。终点的正部用 $g(s')$ 上盖。对半径测试先取上盖，沿路的半径换元 Jacobian 为一。乘 $s$，再在所说的 $v$ 窗平均并对 $s$ 积分，终点至多 $C(\eta/b)^2 M_*$。沿路的量至多 $C\sigma^{-1}\mathcal R_N(\lambda)$。确实 $v$ 平均使 $s$ 的系数变成 $N/\sigma$，交换积分后对每个沿路位置 $u$，起始 $s$ 的可用总长至多 $u$。这正给 (AO) 的权。

### 去掉相差固定比例的角

还需从 (AN) 的转移区间去掉 $\theta<(1-\delta)v$。在这个角区上有
$$
       \sin v-\sin\theta\cos v\ge c\,\delta\sin\theta .
$$
例如用 $\tan v\ge v$ 及 $\sin\theta\le\theta$。因而
$$
 c\,\delta r\!\int_{\theta<(1-\delta)v}
                           \sin\theta\,k_v(\theta,s)\,d\theta
       \le (\partial_s-\sin v\,\partial_r)q_v(s)+J(v,s).
$$
乘 $d\,s$ 并在 $0<s<\eta N,\ v<2\sigma s/N$ 内积分。对上端可往上放宽到 $2\eta N$，用支于 $s<2\eta N$、在 $s<\eta N$ 为一、导数为 $O(1/(\eta N))$ 的非负函数。$s$ 导数分部后，内部项用 $v$ 的区间长度 $2\sigma s/N$，下端 $s=Nv/(2\sigma)$ 项用换元，合计至多 $C\sigma M_*$。半径导数分部也至多 $C\sigma M_*$。剩下用 (AO)。$\theta>v/\lambda$ 则由 (AK) 的全角版本支付。合并即得 (AM)。

这特别给出一种条件化的集中断言。若把所有量同除以一个正标度，使 $\mathcal P_N,M_*$ 统一有界，且放大的测试窗中 $\mathcal D_N(a)$ 在先送原格尺度再送 $a\downarrow0$ 时可忽略，则正首矩的保留部分只能来自 $Nv/s$ 任意小、$\theta/v$ 任意接近一的迁移。两根的外法向夹角正是 $|\theta-v|$。尚无理由只因它们的法向接近便断言条件互信息消失。


## 两条反向弧把两枚盘连起来

这里给异号首矩一个不用先做局部替换的有号式。仍在原格，以[独立位置扰动](../../20261214-fixed-point-subtraction/work/pivot.md)定义 $H,K$。用 $a_{\rm len}$ 为整盘周长率，$b(r)=S(D_r)-a_{\rm len} r$，$h_r=S'(D_r)/(2\pi r)$，撇号沿半径。取
$$
  r,R>0,\quad d=r+R,\quad 0<v<1/20,\quad
       c=\sin v,\quad C=\cos v,\quad z=\tan v,\quad a=dc.
$$
以下取 $d(1-C)<r/2$，使上下两片有间距。令 $n_s=(\sin s,\cos s)$。做四段相切的闭边，沿顺时针右手一段及顶部一段为
$$
  P_s=(a,0)+r n_s,\quad -v\le s\le\pi+v,\qquad
  U_t=(0,dC)-R n_t,\quad -v\le t\le v .
$$
另两段 $J_s,L_t$ 分别为 $P_s$ 关于竖轴及 $U_t$ 关于横轴的镜像。$P_s,U_t$ 的外法向均用 $n$，各自的曲率为 $1/r,-1/R$。$P_{-v}=U_{-v}$，$J_{-v}=U_v$。这是将两枚等半径正盘用上、下两小段反向弧连起来。正盘包含在所围区域，负盘在其补面内。可直接按水平截线或竖直截线检验，正负盘两两外切，顶部最低点高为 $r-d(1-C)>0$。记所围区域为 $K_0$，在本节中用 $K$ 只表示其两根核。周长和余熵为
$$
       l=2\pi r+4dv,\qquad E=S(K_0)-a_{\rm len} l/(2\pi).
$$
量 $d\nu_{PQ}=K(P_s,Q_t)\,d\ell_s d\ell_t$ 包含两处格弧长，$Q$ 是其它一段。设 $\mathcal Q$ 是外法向夹角至少 $\pi/2-v$ 的全部无序边对的核积分。

取两份非负量
$$
 \begin{aligned}
 M_+&=r^2\int_{-v}^{\pi/2}
           \frac{\sin s+c}{C}\,[h_r-H(P_s)]\,ds,\\
 M_-&=R^2\int_0^v w(t)[H(U_t)+h_R]\,dt,\qquad
                       w(t)=\frac{\cos t-C}{c}.
 \end{aligned}
$$
两份权在对应接点的向内导数都是一。正面用整段半帽，反面只用半条小弧。结论为
$$
       \boxed{\qquad
       -\partial_r\big|_{R,v} M_-
            \le \frac R{dr}M_+ + C_0 v R\,\mathcal Q .
                       \qquad}                                   \tag{AP}
$$
$C_0$ 为绝对常数。特别是 $M_+$ 前面系数没有放宽。

### 固定反向弧和绕正盘圆心转动

改变 $r$ 时平移图使顶部圆心固定。$P_s$ 的法向速度为 $1-\cos(s+v)$，$J_s$ 有同一速度，$L_t$ 的为 $2C\cos t$。把 $J$ 的项沿竖轴反射到 $P$，即得
$$
  -\partial_r M_- =
        R\int_{PU}w(t)(1-\cos(s+v))\,d\nu_{PU}
         + 2RC\int_{U_{[0,v]} L}w(t)\cos u\,d\nu_{UL}.
$$
第二项已由 (AP) 的大角项控制，因 $0\le w\le \tan(v/2)$。第一项在 $s\ge\pi/2$ 同理。对 $s<\pi/2$，把图绕右盘圆心逆时针转动，固定顺时针向前的根 $P_s$，得到
$$
 \partial_s H(P_s)=
  d\int_U\sin(t+v)K(P_s,U_t)\,d\ell_t
  -d\int_L\sin(t+v)K(P_s,L_t)\,d\ell_t
  +2dc\int_J\cos t\,K(P_s,J_t)\,d\ell_t.
$$
这里 $L_t$ 的参数与所反射的 $U_t$ 相同。$L$ 项及 $J$ 项中 $\cos t<0$ 的部分均为大角对，系数绝对值至多 $2dc$。在 $-v\le t\le v$ 有
$$
 \sin(t+v)-w(t)=C[1-\cos(t+v)]/c\ge0 .
$$
从而除已付的大角项外只须上盖
$$
             \frac{Rr}{d}
                \int_{-v}^{\pi/2}(1-\cos(s+v))\,\partial_s H(P_s)\,ds.
$$
减去 $h_r$ 再分部，上端值为非正，下端权为零。内部项用
$$
      \frac{\sin s+c}{C}-\sin(s+v)=\frac cC [1-\cos(s+v)]\ge0
$$
即为 (AP)。这一步仅让两条正盘弧中离根较近的一条对接点收费，故系数中没有额外的二。

### 两个偏导和半径比

在 $(r,R,v)$ 坐标记
$$
    A=d\,\partial_r\big|_{R,v},\qquad B=d\,\partial_R\big|_{r,v},
       \qquad U_*=\frac dR M_-,\quad P_*=\frac dr M_+ .
$$
(AP) 可写成
$$
                 (A-1)U_*+P_*\ge -C_0v d^2\mathcal Q.              \tag{AQ}
$$
若用 $(r,R,a)$ 坐标，两种有用的一阶形变为
$$
 \begin{aligned}
 X&=\partial_a+c\partial_r=(c A+C\partial_v)/d,\\
 Y&=\partial_R=(B-z\partial_v)/d .
 \end{aligned}
$$
$X$ 只动两枚正弧，速度 $\sin s+c$。$Y$ 只动两枚反向弧，速度 $\cos t/C-1$。端点速度均为零，因而有严格的式子
$$
 \begin{aligned}
 4P_*&=-E_v-z A E+
                   \frac2\pi[1+z(\pi/2+v)]\,d b'(r),\\
 4U_*&=z^{-1} B E-E_v+
                  \frac2\pi(1-v/z)d b'(R).
 \end{aligned}                                                     \tag{AR}
$$
例如 $X E=4r\int_{-v}^{\pi/2}(\sin s+c)[H(P_s)-a_{\rm len}/(2\pi r)]\,ds$，其中括号内可加减 $h_r$。另一式同法，用 $-h_R$。

用总格长缩放和半径比作坐标，
$$
  \rho=\frac r{r+R},\quad q=1-\rho,\quad
          D=\partial_{\log r}\big|_{\rho,v},\qquad
            Z=\frac{b(r)-E}{4c C}.
$$
则 $A=\rho^{-1}D+q\partial_\rho$，$B=-\rho\partial_\rho$。有
$$
 \boxed{\begin{aligned}
  &\partial_\rho\{\rho D Z+\rho^2 q Z_\rho\}
      +(D+\rho q\partial_\rho)(z Z_v)
      +\frac{1+zv}{2\pi C^2}\,D b(r)\\
  &\hspace{35mm}\ge - C_1 v \rho d^2\mathcal Q .
 \end{aligned}}                                                     \tag{AS}
$$
确实 $(A-1)[d b'(R)]=0$。在 (AR) 中先用 $E=b(r)-4c C Z$；(AQ) 左边变成
$$
       C^2[(A+B-AB)Z+A(zZ_v)]+\frac{1+zv}{2\pi}d b'(r),
$$
这里用 $z(cC)' + z^2 cC=cC$。再用
$$
 \rho (A+B-AB) Z =\partial_\rho(\rho D Z+\rho^2 q Z_\rho)
$$
即得。所有二阶式先在同一格上有独立光滑位置扰动时使用，可将左边按光滑参数测试分部。只要给出所需测试下右边的一致上盖，就可先在固定格距送扰动消失，不需要逐点两根核传递。

若 $Z=K(r)/\rho+Z_0(r)$，则 (AS) 首项是 $D Z_0+K$。例如取 $K=-r(f_l-a_{\rm len}/\pi)/2$，$f_l$ 为一份圆头条的直扫斜率，忽略 $v$ 的误差后可得到 $D[b+2\pi Z_0]\ge\pi r(f_l-a_{\rm len}/\pi)$。这段是算子检验。尚未把 $Z$ 证成此形式，也未在全表上消去 $z Z_v$ 和大角项。

## 固定圆心距再将反向半径一直做到零

继续用 (AP)–(AR)。取 $u=a/r\in(0,1/30)$，固定 $u$ 后 $c=\rho u$，$v=v_\rho=\arcsin(\rho u)$，$C=C_\rho=\sqrt{1-\rho^2 u^2}$。令
$$
 \begin{gathered}
     f(r,l)=S(D_r+[0,l]e_1),\quad
     J= f(r,2a)-S(D_r)-2a a_{\rm len}/\pi,\quad E_0=b(r)+J,\\
     e=f_l(r,2a)-a_{\rm len}/\pi,\qquad
     W=\frac{E_0-E}{4u},\qquad D=\partial_{\log r}\big|_{\rho,u}.
 \end{gathered}
$$
$E_1$ 表 $\rho=1$ 时的余熵，此时两反向弧消失，区域恰为圆心距 $2a$ 的两盘并。$\rho=0$ 时为圆头条。写
$$
  {\cal H}_u
       =\frac1u\left[v_1 b(r)+\frac\pi2
                         \{b(r)+C_1 J-E_1\}\right].
$$
则 (AP) 给出
$$
 \boxed{\qquad D{\cal H}_u\ \ge\
       \pi C_1 r e-C_2 u r^2\int_0^1 {\cal Q}_\rho\,d\rho .
                   \qquad}                                       \tag{AT}
$$
$C_2$ 是绝对常数。与 (AS) 不同，右边没有残留的角偏导数。

### 换元

现在 $A=\rho^{-1}D+q\partial_\rho-(qu/\rho)\partial_u$，$q=1-\rho$。以 $P_0$ 表 (AR) 第一式中把 $E$ 换为 $E_0$ 所得的 $P_*$。同一式子在 (AR) 第二式中只剩一份与 $b'(R)$ 成比例的量，受 $(A-1)$ 后为零，因 $Y E_0=0$。有
$$
 \begin{aligned}
  U_*&=C W_\rho+\frac1{2\pi}(1-v/z)d b'(R),\\
  P_*-P_0&=\frac1{\rho C}\big[(1-\rho u^2)(W+uW_u)
                               +\rho u^2 D W+\rho^2 q u^2 W_\rho\big].
 \end{aligned}
$$
故
$$
 \frac\rho{C^2}[(A-1)U_*+P_*-P_0]
    =\partial_\rho
       \frac{D W+\rho q W_\rho-q(W+uW_u)}{C}.                       \tag{AU}
$$
例如不含 $1/C$ 的分子按 $\rho$ 求导后，所余恰为 $\rho u^2/C^2$ 乘分子本身。注意 $A(C)=0$。

用 $J_r|_a$ 表固定 $a$ 时的导数，
$$
 \frac{\rho P_0}{C^2}
     =\frac{C+cv}{2\pi C^3}D b
        -\frac{r e}{2 C^3}
        -\frac{c}{4 C^3} r J_r\big|_a .
$$
(AU) 的原函数在零端为零，在一端为 $D W(1)/C_1$。这一点可先固定格距和位置扰动。顶部弧是圆心高 $dC$ 的圆的下图，横向半宽 $Ru\rho=(1-\rho)ru$，在零端用有理化写成
$d(C-1)+r+x^2/(R+\sqrt{R^2-x^2})$。带 $r,u,\rho$ 的一阶导在零端有界，图连同其 $r,u$ 导数趋向平直段。近一端可将整枚反向弧用 $R$ 乘一段固定角的参数化处理，速度有界，弧长趋零。正弧的端点移动只影响截取区间，故左右端均可取一阶极限，$\rho q W_\rho$ 在两端消失。

用
$$
   \int_0^1 \frac{C+cv}{C^3}\,d\rho=\frac{v_1}{u C_1},
   \quad \int_0^1 C^{-3}d\rho=C_1^{-1},\quad
   \int_0^1 \frac c{C^3}d\rho=\frac{C_1^{-1}-1}{u},
   \qquad r J_r\big|_a=D J-2u r e .
$$
将 (AQ) 乘 $\rho/C^2$ 积分，因 $v\le 2\rho u$，即为 (AT)。这也说明为何反向角的比例不能在半径比求导前固定。

## 大角余量可完全放到凸体上

本节另证 (AT)，并给只涉及凸体的余量。下面写 $v=v_1,\ C=C_1$。令 $T=D_r+[-a,a]e_1$，$V$ 是上述两盘并，$H_T,H_V$ 以各自图为条件。以 $s$ 表右盘根相对竖直向上的法向角，写
$$
     \delta_V(s)=h_r-H_V(P_s),\qquad
     \delta_T(s)=h_r-H_T(P_s),\qquad m(s)=1-\cos s .
$$
两份均非负，分别在 $[-v,\pi/2]$ 与 $[0,\pi/2]$ 使用。若图 $K$ 有共同的上下边投影，定义
$$
           \mathcal F(K)=\int_{\text{上边}} n_y H_K\,d\ell .
$$
竖直平移不改熵，故它也等于下边积分取负号。先保持上边不动，只把下边下降，则根增量逐点下降；保持下边不动只把上边上升时用另一表达式。所以在相同水平投影的上下图间，$\mathcal F$ 随图的扩大而非增。对分段光滑的图即可，转角点不影响一阶换元。

有直接恒等式
$$
 \boxed{\begin{aligned}
 \frac{u}{2\pi r^2}(D{\cal H}_u-\pi C r e)
   ={}&\int_{-v}^{\pi/2}m(s+v)\delta_V(s)\,ds
       -C\int_0^{\pi/2}m(s)\delta_T(s)\,ds\\
     &+\frac C{2r}\{\mathcal F(T)-\mathcal F(V)\}.
 \end{aligned}}                                                     \tag{AV}
$$
确实 $D S(V)=4r^2\int_{-v}^{\pi/2}(1+u\sin s)H_V(P_s)ds$。写 $G$ 为整条上直线上的根增量积分，则 $f_r|_{2a}-S'(D_r)=2G-4r\int_0^{\pi/2}\delta_T(s)ds$。代入左边，得到
$$
   \int_{-v}^{\pi/2}(1+u\sin s)\delta_V(s)\,ds
       -C\int_0^{\pi/2}\delta_T(s)\,ds+\frac C{2r}G-Cu h_r .
$$
用 $1+u\sin s=m(s+v)+C\cos s$ 和两份竖直积分即得 (AV)。

对凸体 $K$，记
$$
   Q(K)=\int q(\angle(n_i,n_j))\,d\nu_K,\qquad
            q(\theta)=2(1-\cos\theta)-\theta\sin\theta
$$
为[支撑函数 Hessian (2)](../../20261214-fixed-point-subtraction/work/shape.md)的无序核积分。可取下列两族凸体使
$$
 \boxed{\begin{aligned}
 D{\cal H}_u\ge \pi C r e
   -C_3 r^2\left[
        \int_0^v Q(K_\alpha)\,d\alpha
         +\frac1u\int_0^{1-C} Q(G_\eta)\,d\eta\right] .
 \end{aligned}}                                                     \tag{AW}
$$
两积分长度各给一份 $O(u)$。没有声称它们的被积量有逐点上盖。

### 两枚不等的盘保留一条共同切线

先把右盘心移到原点。令 $\ell=2a$，$0\le\alpha\le v$，$\beta=v-\alpha$，取凸包
$$
 K_\alpha=\operatorname{conv}\big(
       D_r(0), D_{r-\ell\tan\alpha}
             (-\ell\sec\alpha\,(\cos\beta,\sin\beta))\big).
$$
$K_0$ 是倾斜 $v$ 的普通圆头条。上公切线在右盘的法向为 $n_{-v}$，且直段长为 $\ell$，两端点都不动。$K_v\subset V$。确实右盘两切点正是两枚原盘的交点。终态左小盘和左原盘的圆心差是 $\ell(\sec v-1)$，不超过半径差 $\ell\tan v$，故小盘及从原盘交点连到小盘的两条切段都在左原盘内。用两切段各自与两盘切点的连弦分割凸包，中间梯形也在左原盘内。

以 $\phi=s+v\in[0,\pi/2]$ 取右盘根。它在全程均为边界根。起始读数是 $h_r-\delta_T(\phi)$，末端读数不小于 $H_V(P_s)$，因为比较用反向的包含。左帽从上切点量的法向角为 $\lambda\in[0,\pi-2\alpha]$，它相对于右盘的法向是 $n_{-v-\lambda}$。由于上切点固定，左帽的法速是
$$
                    -\ell\sec^2\alpha\,(1-\cos\lambda).
$$
下切线的对应法速在零与左端值之间，因其右端在固定盘上且相切。其法向与所取根的夹角至少 $\pi/2-2v$。对左帽有
$$
        m(\phi)m(\lambda)\le C_4 q(\angle(n_{-v+\phi},n_{-v-\lambda})),
$$
因 $\phi+\lambda\le3\pi/2$，小角用四次下盖。故用两根变分后，
$$
    \int_{-v}^{\pi/2} m(s+v)\delta_V(s)\,ds
        \ge \int_0^{\pi/2} m(\phi)\delta_T(\phi)\,d\phi
                         -C_4(\ell/r)\int_0^v Q(K_\alpha)\,d\alpha .
$$
这里 $d\ell_{\rm root}=r\,d\phi$。未用到的 $\pi/2<\phi<\pi/2+v$ 只须 $\delta_V\ge0$。

### 单独压低上、下两段

固定一个非负光滑偶函数 $f_0(\theta)$，以 $\pi$ 为周期，支于到 $\pi\mathbb Z$ 距离小于 $\pi/6$ 的位置，在零附近为一，至多一。以 $n_\theta$ 为法向，取
$$
            h(G_\eta)=r(1-\eta f_0(\theta))+a|\sin\theta|,
                 \qquad 0\le\eta\le 1-C.
$$
$v$ 充分小，故第一项有严格正的曲率半径。$G_\eta$ 的水平投影与 $T$ 相同。末态 $G_{1-C}\subset V$，因 $|x|\le a$ 时其高度在 $[-rC,rC]$ 内，$|x|>a$ 时 $T$ 与 $V$ 相同。$G_0=T$。

计算 $\mathcal F$ 时，上、下两份变形可先作为两个独立参数。单独压上边时用下边的根读数，单独压下边时用上边的根读数。在其共同参数 $\eta$ 上取导数后只留下跨这两边的两根核。运动侧法向到相应竖直方向的角差至多 $\pi/6$，不动侧法向在另一半圆，故角差至少 $\pi/3$。从而
$$
        \mathcal F(V)-\mathcal F(T)
            \le \mathcal F(G_{1-C})-\mathcal F(G_0)
                \le C_5 r \int_0^{1-C} Q(G_\eta)\,d\eta .
$$
两份上盖代入 (AV)，用 $\ell=2ur$ 得 (AW)。这一步不接触尖角处两站的点值，所用精确式在扰动恢复后仍只含有限形状熵和有根读数。

## 凸体预算和真实伸长的导数

接 (AW)。本节在固定小的比例 $U>0$ 内作平均。另取 $0<p<1/2$。在 $0<u<U$ 用概率密度
$$
     w(u)=c_p\,p\,U^{-p}u^{p-1}\eta(u/U),
$$
其中 $\eta$ 为非负光滑非增函数，在 $[0,1/2]$ 为一，在 $[3/4,+\infty)$ 为零。$c_p$ 为归一常数。记对应平均为 $\langle\cdot\rangle$，并用
$$
  t=\log r,\qquad y(t)=r L(r),\qquad x(t)=r i_{\rm lat}(2r),
       \qquad j_u(t)=r[f_l(r,2ur)-p_{\rm strip}(2r)].
$$
这里 $p_{\rm strip}$ 表直条率，避免与表密度的幂数混用。按[直扫 (1)–(4)](../../20261214-fixed-point-subtraction/work/sweep.md)，有
$0\le j_u\le y$，$j_u$ 对 $u$ 非增，$r e=j_u-x$，$D b=\pi(y-x)$。对支于单位段 $I$ 的光滑非负测试 $\psi$，$I^+$ 表固定扩张。有
$$
 \boxed{\begin{aligned}
  -\int\psi'(t)\langle{\cal H}_u\rangle\,dt
    \ \ge{}&\pi\int\psi\langle j_u-x\rangle\,dt\\
      &-C_6\|\psi\|_{C^3}\int_{I^+}
             \big[p\,\langle j_u\rangle+U(1+y)\big]\,dt .
 \end{aligned}}                                                     \tag{AX}
$$
常数对小 $U,p$ 一致。第二个误差仍有 $U y$，若 $U$ 固定而尺度列上 $y$ 的局部平均无界，此处不主张它趋于零。以下证明两族辅助凸体的使用不会引入额外的 $y$ 或逐角压力上盖。

### 两条直臂的角度重排

旋转 $K_\alpha$ 使两盘心连线水平，令 $\ell>0$ 暂独立，左右盘半径为
$r'=r-\ell\tan\alpha$ 和 $r$，中心距 $\ell\sec\alpha$。写 $E_\alpha$ 为本段的凸包余熵，不再用它表示 (AT) 的双凹体。设
$$
       A_- =1-(\pi/2-\alpha)\tan\alpha,\qquad
       A_+ =1+(\pi/2+\alpha)\tan\alpha,\qquad
       e(s,l)=f_l(s,l)-a_{\rm len}/\pi .
$$
有
$$
 \boxed{\quad
   \partial_\ell\big|_r E_\alpha\le A_- e(r',\ell),
       \qquad
   \partial_\ell\big|_{r'} E_\alpha\ge A_+ e(r,\ell).
       \quad}                                                       \tag{AY}
$$
两次都固定 $\alpha$。

第一式中只动左帽，以从竖直向上到左边的法向角 $s$ 计上半帽。$s\in[\alpha,\pi/2]$，法速
$w_-(s)=(\sin s-\sin\alpha)/\cos\alpha$，积分等于 $A_-$。将密度 $\sin\theta$ 在 $[0,\pi/2]$ 上单调运到 $w_-(s)/A_-$。则
$$
                         \theta\le s\le\theta+\alpha .
$$
确实第一份密度与未经归一的第二份比较，$w_-(s)/\sin s$ 非降，左端缺口处视为零；把后一份向左移 $\alpha$，则
$w_-(\theta+\alpha)/\sin\theta=1-\tan\alpha\tan(\theta/2)$ 非增，右端以零补齐。单调密度比给出相应分布函数的次序。沿使根的角坐标变为 $\theta$ 的方向，从左盘起作长 $\ell$ 的直臂。臂轴与水平所夹角绝对值 $\beta\le\alpha$，故末盘心到右心距离的平方为
$$
             \ell^2(1+\sec^2\alpha-2\sec\alpha\cos\beta)
                   \le \ell^2\tan^2\alpha=(r-r')^2 .
$$
末盘在右盘内，整只圆头条在凸包内。条件单调性给左根的上盖，关于水平线反射，并减去相应周长导数得第一式。

固定 $r'$ 时对右盘用 $s\in[-\alpha,\pi/2]$，$w_+(s)=(\sin s+\sin\alpha)/\cos\alpha$，积分 $A_+$。归一运输满足 $\theta-\alpha\le s\le\theta$。这次 $w_+(s)/\sin s$ 非增，在零左边有额外的质量；$w_+(\theta-\alpha)/\sin\theta=1+\tan\alpha\tan(\theta/2)$ 非降，右端有额外质量。由右盘出发的长 $\ell$ 直臂，其末盘包含左小盘，仍由上面的距离平方得到。故整个凸包位于圆头条内，证明第二式。所用方向可随根角而变，因为有根转角已平均。这个重排使比较从端点零角开始，未先损掉一截帽角。

### 以普通圆头条为参照

记 $\mathcal B_T(r,l)=f(r,l)-a_{\rm len}(r+l/\pi)$。在 $u\asymp\lambda$、$\ell=2ur$ 时，固定 $0\le\alpha\le C_7\lambda$ 或 $0\le\eta_1\le C_7\lambda^2$。令 $E_*$ 为上节的 $E_\alpha$ 或 (AW) 中 $G_{\eta_1}$ 的余熵，$\omega$ 为支于 $I$ 的任意实光滑函数。则
$$
 \left|\int\omega(t)\,[E_*-\mathcal B_T(r,\ell)]\,dt\right|
        \le C_8\|\omega\|_{C^1}\lambda^2
                           \int_{I^+}(1+y)\,dt .                    \tag{AZ}
$$
允许测试带其它固定参数。在第一族上，由 (AY)
$$
 \begin{split}
 b(r-\ell\tan\alpha)+A_+
           \int_0^\ell e(r-(\ell-s)\tan\alpha,s)\,ds
       &\le E_\alpha\\
       &\le b(r)+A_-\int_0^\ell e(r-s\tan\alpha,s)\,ds .
 \end{split}
$$
与 $\mathcal B_T=b(r)+\int_0^\ell e(r,s)ds$ 比较。先取 $\omega\ge0$，盘的半径移动用 $D b$。积分置 $s=\ell w_0$，$0<w_0<1$。每一项的新半径为 $r_1=r(1-\delta)$，$0\le\delta\le C\lambda^2$，对固定 $u,w_0$ 不依赖 $t$。换元 $t\mapsto t+\log(1-\delta)$，测试和线元倍率的变化都为 $O(\lambda^2)$。余下伸长比例由 $u w_0$ 到 $u w_0/(1-\delta)$，按 $w_0$ 积分后读数变化至多 $C\lambda^2 y$，因可用固定倍率 $1+C\lambda^2$ 和 $j$ 的非增性。$A_\pm$ 的变化为 $O(\lambda)$，这一项外面有 $\ell/r=2u$。这给 (AZ)，有号测试取正、负部即可。

第二族的支撑函数中，半径 $r$ 的盘被 $r(1-\eta_1 f_0)$ 所替。因曲率半径测度及半转对称，可以由半径 $r(1-C'\eta_1)$ 的同长圆头条加物理总长 $O(\eta_1 r)$ 的线段得到，亦可再加同阶线段补到半径 $r(1+C'\eta_1)$ 的同长圆头条。用[加线段下盖](support.md)每次支付 $O(\eta_1)$。余下直接用上一段半径换元，得到 (AZ)。

### 支撑函数的两条方向

以 $B_*(g,g)$ 记支撑形变二阶导。用[形状 Hessian (2)](../../20261214-fixed-point-subtraction/work/shape.md)的 $J_{\rm sh},D_{ij}$。两类凸体的支撑函数均可写为 $r g_0+\ell g_1$。第一类为
$$
       g_0=1,\quad g_1=(-\sin\theta-\sin\alpha)_+/\cos\alpha ,
$$
第二类为 $g_0=1-\eta_1 f_0,\ g_1=|\sin\theta|/2$。置 $m$ 为 $g_1$ 的整圈均值，第一类 $J_{\rm sh}(g_1)=-m\tan\alpha$，第二类为零。第一式可在非零区用 $g_1+g_1''=-\tan\alpha$ 并注意端点 $g_1=0$。两类都有 $m$ 的固定正下界。令 $g=g_1-mg_0$，则 $J_{\rm sh}(g)\le-c_0<0$。又
$$
       |B_*(g_0,g_0)-J_{\rm sh}(g_0) B_*(1,1)|
                        \le C\eta_1 Q ,
$$
第一类读 $\eta_1=0$。确实 $D_{ij}(1)=q$，且 $D_{ij}(f_0)\le C q$，取非负二次型的极化即可。因而在 $D_{ij}(g)\ge0$ 中可得一份统一的上盖
$$
 c_1 Q\le -E_{*,\ell\ell}
            +2m E_{*,r\ell}
            +[J_{\rm sh}(g)/J_{\rm sh}(g_0)-m^2]E_{*,rr}.          \tag{BA}
$$
$\eta_1 Q$ 在第二族吸收到左边。支撑函数的平直原子可按形状稿第 3 节的卷积逼近，$g_0,g_1$ 同步卷积，在固定位置扰动后传递。若 $g_1$ 的角度斜率有跳，$D_{ij}(g)$ 用作非负项删去，不需传递其点值。

### 积分

在 $0<u<U$ 用光滑二幂分割，单段为 $u\asymp\lambda$。每段把 (AW) 内的两个积分上端分别放宽到 $C_7\lambda,C_7\lambda^2$，因为 $Q\ge0$。乘 $\psi$ 及密度后代 (BA)。系数按各自坐标固定，右侧可对 $t,u$ 分部，先在固定格距送位置扰动消失。实际只需 $E_*$ 的传递。算子为
$$
 \begin{aligned}
  r^2\partial_{\ell\ell}&=\tfrac14\partial_{uu},\\
  r^2\partial_{r\ell}&=\tfrac12(D-1-u\partial_u)\partial_u,\\
  r^2\partial_{rr}&=(D-u\partial_u-1)(D-u\partial_u).
 \end{aligned}
$$
现将 $E_*$ 换为 $\mathcal B_T$。(AZ) 付 $C\lambda^2\int_{I^+}(1+y)$ 乘分部后测试的一阶时间范数。二幂分割、$w$ 和 $u^{-1}$ 的导数按每阶 $C/\lambda$ 相对量级估计，用未截断的幂密度作上盖。最差为两份 $u$ 导数。辅助角积分使两族各多一个 $\lambda$，所以合计误差至多
$C\|\psi\|_{C^3}U\int_{I^+}(1+y)$。

在 $\mathcal B_T$ 上，含一份及零份 $\ell$ 导数的项先用
$\partial_u\mathcal B_T=2(j_u-x)$ 及 $D b=\pi(y-x)$，另有 $|\mathcal B_T-b|\le C u(1+y)$。按上式分部后均可用同一误差上盖，包括乘 $u$ 再作用的 $\partial_u$。余下 $-r^2\mathcal B_{T,\ell\ell}=-(1/2)\partial_u j_u$ 为非负测度。两族付出的系数至多 $C u$，故使用原来的 $w$ 积分并在 $u$ 上分部，
$$
           \int_0^U w(u)(-u\,\partial_u j_u)\,du
                              \le p\int_0^U w(u)j_u\,du .
$$
可先对各二幂段使用 (BA)，再对这里非负的项求和。原格上 $j_u\le y$，固定格距时零端无贡献。对 $\mathcal H_u$ 的小端取极限也可直接用固定时间紧段的对称差面积及单站维数上盖；形状在 $u=0$ 的差为 $O(u)$。最后 $1-C_1=O(u^2)$，合并即得 (AX)。

**范围。** (AX) 对正盘与负盘弧相接的位置不需要两根核收敛；势本身用了两个盘的并，带有一对尖角。此处没有消去尖角随格长的增长，也没有由固定场确定其有限部分。

## 固定高度的浅楔，总合力集中在两端

本节独立于 (AP)–(BA)，直接用[水平台阶 (44)–(49)](disk.md)的 $q(x,d),v(d),Q_b(d),H^\circ$ 及 $\tau=a_{\rm len}/(2\pi)$。在平面中沿水平向右，先给左半边顶线 $z=0$，再在右侧按斜率 $-\tan\beta$ 降到无穷，$0<\beta<\pi/2$。条件集为下方。令 $h_\beta(x)$ 是其 $(-x,0)$ 处的 $H^\circ$。更一般地可在凸角的任一径向边上测距，$\beta\in(0,\pi)$ 指外转角。任取固定 $d>0$，有
$$
 \begin{gathered}
      \int_0^\infty h_\beta(x)\,dx=\tau\tan(\beta/2),                 \tag{BB}\\
 \boxed{\quad
     \lim_{R\to\infty}\frac1{\log R}
      \int_{R^{-2}}^{R^{-1}}\frac{d\beta}{\beta}\,
            \frac1\beta\int_{d/\beta}^\infty h_\beta(x)\,dx=0 .
                    \quad}                                         \tag{BC}
 \end{gathered}
$$
(BC) 中的概率密度可用其固定常数倍上盖的任一密度。浅楔的尾上盖采用两级台阶，第二级先做到无穷深。下文将保留第一级外射线的一部分，并用它的更远部分付第二级外力矩尾。

### 半面的两个极限

用 $H^-_K$ 表有限条件增大到 $K$ 的极限，$H^+_K=-H^-_{K^c}$，两者都先删根。因弱单调性，
$H^-_K\ge H^\circ_K\ge H^+_K$。在凸角边界上两份读数都非负，按到角顶距离 $x$ 有共同上盖 $B(c_\beta x)$，$B$ 是台阶稿的半盘界，常数可在开角的内紧段统一。这里用 $\beta$ 为外转角。

先以 $h^-_\beta$ 定义积分 $b_\beta^-=\int h_\beta^-$。对任意固定三角形作等比放大，按全边界平移合力为零。每条边上从各端读到中点，根处的条件通过从该角作位似增加到凸楔，且有上述可积上盖。故设法向为 $n_i$，角顶外转角为 $\beta_j$，
$$
                  \sum_j b_{\beta_j}^-
                           (n_{j-1}+n_j)=0 .
$$
三个法向和中有两个不平行，零关系唯一到倍数。由
$\tan(\beta_j/2)(n_{j-1}+n_j)$ 正是相邻单位切向之差，$b_\beta^-/\tan(\beta/2)$ 在该三角形的三个角上相同。任意两个外角可各配同一枚充分接近 $\pi$ 的外角成为三角形的两角，由此比值为常数。

为让另一份极限也有相同数值，使用[固定端点扫动 (3)](../../20261214-fixed-point-subtraction/work/force.md)的直线版本。转到角平分线竖直，设 $k=\tan(\beta/2)$ 在给定正紧段，图为
$$
                       z=k(T-|x|).
$$
这两条直线均过各自的固定端点 $(\pm T,0)$。对 $k$ 从略小于紧段下界到略大于上界移动，固定比例大框内，$|x|<T$ 是扫入，$|x|>T$ 是扫出。把初末图在框内的共同下方给 $B_0$，两端点以内新增的部分为 $U$，两侧扫出的部分和框外全部为 $V$。任一新根的两份极限均夹在只取 $B_0$ 和此前 $U$ 的读数，与另加 $V$ 的读数之间。后一份用有限补片的负值。于是积分总差至多 $I(U:V\mid B_0)$。这是先在有限纯态的链式中计算，再只用有限片和补面的极限。

两交点处都是有固定角隙的相对尖角，$U$ 其余部分与框外有固定比例间隔。按固定端点稿 (3) 中两交点的锥尖切槽，得 $I(U:V\mid B_0)\le C(1+\log T)^{C'}$，允许常数依赖固定的 $k$ 段。具体分隔线在两点各从公共下片穿到公共上片，两条外延边均与另一翼保持线性距离。两线在上下片各自距端点为固定正比例处接回，顶点折角本身在 $U$ 侧。因 $|x|\le T/2$ 法向扫速至少 $c_0T$，转回边上弧长得
$$
      T\int d\beta\int_0^{T/2}
          (h^-_\beta-h^+_\beta)(x)\,dx
                                \le C(1+\log T)^{C'} .
$$
故几乎每个 $\beta$ 的两份积分相等。以一条边为固定射线增加 $\beta$，楔的条件只减，两份积分都是非降函数。由已求的 $b_\beta^-$ 连续，积分对每个角都相等，特别 $h^+_\beta=h^-_\beta=h_\beta$ 在各角分别对弧长几乎处处成立。

取 $\beta=\pi/2$。在高 $d$ 的单阶竖墙上，固定从上端量的距离 $y$，令 $d\to\infty$，其条件减到直角楔。$H^+$ 由补面增大给出相应楔读数，$H^-$ 在楔读数以下，故 $w_d(y)$ 也收敛到该值。用半盘上盖于上半段，$v_\infty=b_{\pi/2}^-=\tau$，最后一步用台阶稿 (48)，即 (BB)。

### 一个缓长高度

写
$$
      F(d)=d v(d)+2Q_\infty(d),\qquad
       Q_\infty(d)=\int_0^\infty x q(x,d)\,dx .
$$
由 (44) 和 (48)，$F(d)\le\tau d$，$F(d)/d\to\tau$。还用到
$$
                Q_\infty(D)\le C(1+\log(2+D))^2 .                  \tag{BD}
$$
为此在台阶稿 (47) 取 $u$ 在 $(0.45,0.46)$ 的内紧段，两个半径各在固定正紧段上平均。该处高度记为 $d_*$，有 $cN^{0.08}\le d_*\le C N^{0.10}$。按台阶稿使用的单接头矩上盖，(47) 左边的平均绝对值为 $o(\log N)$，而 $Q_h(d_*)\le C(1+\log N)^2$ 由半盘界。故 $d_*[\tau-v(d_*)]$ 有同一二次对数上盖于平均后。对任意充分大 $D$ 取 $N$ 为 $D$ 的固定充分大次幂，使全部 $d_*$ 都大于 $D$。按 $Q_\infty$ 对高度的单调性和 (44) 得 (BD)。没有用到 $d_*[\tau-v(d_*)]$ 的逐点对数界。

### 两级台阶的剩余

取 $D,M,L>0$，$L\ge2$，在 $0,L$ 分别向下降 $D,M$，以 $o_M(x)$ 记最左射线上离第一壁距离 $x>0$ 的根读数。记 $K=L/2$，
$$
             R_K(d)=\int_K^\infty(x-K)q(x,d)\,dx .
$$
把负力矩的中心定于 $(K,-D)$。该图全在两个水平端值之间，故直接适用台阶稿 (45)。各端绝对一阶矩有限，因在最左、最右可用总高度的单阶作上盖。与总高的单级台阶比较，得到这个图的负力矩为 $F(D+M)$，单阶移位不改变总力矩，两方向合力均为零。

在横坐标小于 $K$ 的一带，只取第一级的单级。实际条件比它小，实际根读数不小于单级。另一侧只取第二级的单级，实际条件更大。两种改动对负力矩均给下盖，因为水平边权为 $K-x_{\rm 横}$，第一、第二竖边权分别非负和非正。若左侧去掉第一壁向右 $K$ 以外的尾，第一份单级留下 $F(D)-R_K(D)$，另一份单级同理。保留最左射线的全差得到
$$
 \begin{split}
 F(D+M)\ \ge\ &F(D)+F(M)-R_K(D)-R_K(M)\\
                &+\int_0^\infty(K+x)\,[o_M(x)-q(x,D)]\,dx .
 \end{split}                                                       \tag{BE}
$$
对 $x\ge L$，用 $o_M(x)\ge q(x+L,M)$，这是撤掉第一步而不改变第二竖墙的横坐标。于是
$$
 \int_L^\infty(K+x)o_M(x)\,dx\ge
                 \int_{2L}^\infty(y-K)q(y,M)\,dy .
$$
恰好抵去 $R_K(M)$ 在 $y\ge2L$ 上的部分。所余 $\int_K^{2L}(y-K)q(y,M)dy$ 只须半盘界，至多 $C(1+\log L)$，与 $M$ 无关。其它用 $Q_\infty(D)$ 支付。因此
$$
  K\int_0^L[o_M(x)-q(x,D)]dx
     \le F(D+M)-F(M)-F(D)
                 + C[Q_\infty(D)+1+\log L].
$$
固定 $L,D$，使 $M$ 在 $[B,2B]$ 均匀，再送 $B\to\infty$。由 $F(s)/s\to\tau$，两个长段相减仅留宽 $D$ 的首末段，平均趋于 $D\tau$。左边读数随 $M$ 非降。记第二壁以下直接删掉整个右方后的条件为 $K_\infty$。右侧删去的站在补面递增，所以 $H^+(K_\infty)$ 是各图 $H^+$ 的极限，不超过 $o_\infty=\lim o_M$。此处不把 $H^-$ 对递减条件当作连续。

令 $L=D/\tan\beta$。该 $K_\infty$ 包含在所求楔里，因此
$$
 \begin{aligned}
 \int_{d/\beta}^\infty h_\beta(x)\,dx
  \le{}&\int_{d/\beta}^\infty q(x,D)\,dx\\
       &+\frac{C}{L}\{D\tau-F(D)+Q_\infty(D)+1+\log L\}.
 \end{aligned}                                                      \tag{BF}
$$
的确 $x<L$ 的读数用楔的 $H^+$ 及 $o_\infty$，$x\ge L$ 的读数用半盘界。可固定 $D>2d$ 并只取小角。

### 取浅角表

在 (BC) 的角窗中取 $D=(\log R)^4$。因 $\beta L$ 与 $D$ 可比，(BF) 第二行除以 $\beta$ 后一致趋零。对第一行交换积分，得到
$$
    \frac1{\log R}\int_{R^{-2}}^{R^{-1}}
           \frac{d\beta}{\beta^2}\int_{d/\beta}^\infty q(x,D)\,dx
          \le \frac{Q_\infty(D)}{d\log R}\longrightarrow0,
$$
末步用 (BD)。这就证明 (BC)。其中固定高度 $d$ 允许任意小的正数，无须楔顶的格站在任何特定位置。

## 逐次加高台阶使角度平均也可去掉

这里用与[台阶稿](disk.md)并行推导时提出的多级截断。所有极限先固定真实格距，$q,Q_\infty,F$ 与 (BD) 相同。记
$$
                          G(s)=\tau s-F(s)\ge0 .
$$
有共同的粗幂界
$$
          G(s)+2Q_\infty(s)=s[\tau-v(s)]\le C\sqrt s
                                             \qquad(s\ge1).        \tag{BG}
$$
确实在 (BD) 的证明中取 $N=s^9$。用 $c s^{0.72}\le d_*\le C s^{0.90}\le s$ 及 $v$ 非降，有
$s[\tau-v(s)]\le C s^{0.28}\mathbf E\,d_*[\tau-v(d_*)]$，其余至多是二次对数。有限初段可增大常数。

### 不断延长第二根竖墙以外的图

取 $m>0$ 充分小、$D\ge1$。首级高 $D$ 放在原点。第 $j$ 次再降高 $H_j=2^j D$，位置
$$
                   L_j=\frac{H_j}{4m},\qquad j=0,1,\ldots.
$$
第 $j$ 次添加之前总高恰为 $H_j$，上一墙离原点至多 $L_j/2$。以 $o_j(x)$ 表添加之前左端 $(-x,0)$ 的 $H^\circ$，$o_0=q(\cdot,D)$。令 $o_\infty=\lim_j o_j$。则
$$
                  \boxed{\quad
           \int_0^\infty[o_\infty(x)-q(x,D)]\,dx
                            \le C m/\sqrt D .
                           \quad}                                  \tag{BH}
$$
每一有限段仅用单调台阶。与 (BE) 同法，以 $(K_j,-H_j)$ 为力矩中心，$K_j=3L_j/4$。左侧与此前的全图比较，右侧与第 $j$ 次新增的单级比较。两种比较的条件次序与 (BE) 一致，因先前的墙全部在 $K_j$ 左侧、且位于中心高度以上。先前的全图负力矩是 $F(H_j)$，与单阶的等值用 (45) 和单阶两向合力为零；新图同理。左侧所丢右尾由
$$
            \int_{K_j}^\infty (x-K_j)\,q(x-L_j/2,H_j)\,dx
                         \le Q_\infty(H_j)
$$
支付，这是把以前所有下降都移到 $L_j/2$；右侧所丢左尾也至多 $Q_\infty(H_j)$。留最左射线的超额，得
$$
   K_j\int_0^\infty(o_{j+1}-o_j)\,dx
      \le F(2H_j)-2F(H_j)+2Q_\infty(H_j)
      \le 2G(H_j)+2Q_\infty(H_j).
$$
由 (BG) 除以 $K_j$，再按 $j$ 求和即为 (BH)。末图的 $H^+$ 仍只由补面增大取极限，故不超过 $o_\infty$。

对 $m=\tan\beta$，末图的右侧在 $z=-mx$ 以下。由 (BB) 前的楔两面极限相等及 (BH)，
$$
  \frac1\beta\int_{d/\beta}^\infty h_\beta(x)\,dx
     \le \frac1d\int_{d/\beta}^\infty x q(x,D)\,dx+C/\sqrt D .
$$
先送 $\beta\downarrow0$ 再送 $D\to\infty$，得到 (BC) 的逐角加强
$$
              \boxed{\quad
       \lim_{\beta\downarrow0}
         \frac1\beta\int_{d/\beta}^\infty h_\beta(x)\,dx=0
                               \quad(d>0).
                       \quad}                                      \tag{BI}
$$

### 加上一份固定的竖直落差

令 $b\ge0$ 固定。仍以出发点之前为水平左射线。右方各图 $K$ 夹在两条下斜线之间，即
$$
 \{x>0,\ z<-b-x\tan\beta\}
       \ \subset\ K\cap\{x>0\}
       \ \subset\ \{x>0,\ z<-x\tan\beta\}.
$$
右图可以有竖直台阶。在左侧用 $o_K(x)=H^\circ(K;(-x,0))$。有一致尾界
$$
    \boxed{\qquad
       \lim_{X\to\infty}\limsup_{\beta\downarrow0}
           \int_X^\infty x\,[o_K(x)-h_\beta(x)]\,dx=0 .
                   \qquad}                                        \tag{BJ}
$$
上下两图之间可忽略零测边界。下面不将需比较的 $K$ 送到一个无限条件的递减极限中。

先设 $x\le A/\beta$，$A$ 是依赖 $b$ 的任一固定大常数。用与 (BB) 相同的角平分线标架，取 $k=\tan(\beta/2)$，把上图改为
$$
                  z=-k|x|-(b+1){\bf1}_{\{x>0\}} .
$$
在此标架按竖直方式连接两段。与 (BB) 相同的固定端点扫动证明，对几乎每个 $\beta$，左射线的 $H^-,H^+$ 读数按弧长几乎处处相等。确实在全图加 $kT$ 后，固定端点为 $(\pm T,0)$ 中右端下降 $b+1$ 的两点；扫入、扫出次序不变，中间的竖墙没有横向扫速。$b$ 固定，$T\to\infty$ 时同样留有远端切槽。

将左射线转回水平，竖墙下端成为 $(-(b+1)\sin(\beta/2),-(b+1)\cos(\beta/2))$。所得条件在 $x>0$ 处的顶线高度是
$$
        -x\tan\beta-(b+1)\cos(\beta/2)/\cos\beta .
$$
在 $x<0$ 位于水平线下方。因此它整个含于目标条件。其左射线根给出 $o_K$ 的上盖。对例外角可用另一枚 $\beta'\in(\beta,2\beta)$ 的好角取代，只须比较这个更低的图和原目标。取 $b_0=2(b+1)$，在 $x=-b_0$ 处开始 (BH) 的首级，首高 $D$ 任取充分大于 $b_0$ 的固定值，用 $m=\tan\beta'$，好角为原角时用原角。此无限阶图包含于刚才的带竖墙楔，因为每段右端的总下降至少为该处坐标相对首级乘 $4m$，且有首级高度；在左侧到 $-b_0$ 以前都未变。因此左根 $x>b_0$ 可用带竖墙楔的 $H^+$ 和多级图的比较。由 (BH)，
$$
   \int_X^{A/\beta} x o_K(x)\,dx
       \le \int_X^\infty x q(x-b_0,D)\,dx
                          + C A/\sqrt D ,\qquad X>2b_0 .
$$
上限小于下限时左边按零。固定 $D$ 送 $X\to\infty$ 后再送 $D\to\infty$。

在 $x>A/\beta$ 令 $s=b/\tan\beta$，取 $A>4(b+1)$。将原浅楔顶点水平左移 $s$，即得更小的条件，故
$$
 0\le\int_{A/\beta}^\infty x[o_K(x)-h_\beta(x)]dx
   \le \int_{A/\beta}^\infty x[h_\beta(x-s)-h_\beta(x)]dx .
$$
左移差用共同远端截断，最末的负项删去。所得至多
$(A/\beta+s)\int_{A/\beta-s}^\infty h_\beta$，由 (BI) 为 $o(1)$。这就证明 (BJ)。若取不同截距、在左臂根的坐标有固定有界平移，远端同一估计仍适用。

## 两个同方向的缺片

用[两种有限窗 (54)–(56)](disk.md)和该稿 (66)–(68) 的同一平移、转角、圆窗平均，记有限窗直角系数为 $\tau_M$。设 $H$ 为下半面，$l>0,d>0$ 为格长，在 $H$ 中取
$$
       A=\{x<0,\ -d<z<0\},\qquad
       C=\{x>l,\ -d<z<0\},\qquad B=H\setminus(A\cup C).
$$
令 $J_M^-(l,d)=d_M(A:C\mid B)$。也可同时把两个半带缩小为从平台两端向外逐渐加深的单调缺片，最终各自保持固定高度。或者把全部拿来上盖任意两端子片和其余缺片中先行给定的额外条件，这用两次链式。对 $\beta_s=\arctan(4d/s)$ 有
$$
 \boxed{\begin{aligned}
  \limsup_{M\to\infty}J_M^-(l,d)
    &\le \int_l^\infty \frac{4d}{s}
                     \int_{s/4}^\infty h_{\beta_s}(x)\,dx\,ds\\
    &\le C\tau d^2/l .
 \end{aligned}}                                                     \tag{BK}
$$
积分中的 $h$ 是 (BB) 的单楔读数。特别若 $l\ge 40d$，任取 $D\ge1$ 还有
$$
 \boxed{\quad
 \limsup_{M\to\infty}J_M^-(l,d)
   \le 4d\int_{l/4}^\infty q(x,D)\log(4x/l)\,dx
                   +C d^2/(l\sqrt D).
       \quad}                                                      \tag{BL}
$$
右边第一项可先对固定 $D$ 用 $x q(x,D)$ 积分尾。故固定 $d$ 时为 $o_d(1/l)$，先送 $l\to\infty$ 再送 $D\to\infty$。对所有 $0<d_0\le d\le d_1$ 同时成立。两条原格无限条件的各自单侧 $d^\circ$ 上盖约定与台阶稿 (63) 相同，一份未平均的条件量可用上式的两倍。

证明。用 $K_L=H\setminus A,K_R=H\setminus C$ 及 $K=B$。在有限窗平均中，增加平台水平长度 $s$ 时，只有右端缺片平移。两种等值的压力为
$$
 \begin{aligned}
 P_M^-(s)
      &=-\partial_s J_M^-(s,d)\\
      &=\int_{\rm 右} n_x(H_M(K)-H_M(K_R))\,d\ell\\
      &=\int_{\rm 左} (-n_x)(H_M(K)-H_M(K_L))\,d\ell .
 \end{aligned}
$$
上图条件取下方。实际图中两份根差均非负，另一端缺片增大时只增不减。第二个表达式也可直接令左端缺片向左平移。两翼相距 $2M$ 以上时四熵差为零。可逐次用更深的外斜线扩大两翼，水平合力的等值仍由四图远端的切向逐对相消得到，这与台阶稿 (66) 的有限窗推导相同。若某一翼的折角向平台内移动，可把该翼原来更短的部分补成一段平直边，法向水平分量为零。

各移入 $s/4$ 后用角 $\beta_s$ 的直线向两边下倾。新图中央仍有长 $s/2$ 的平顶。令 $b_{\beta,M}=\tau_M\tan(\beta/2)$，$H_{\rm ray}$ 为一根斜射线上的 $H_M$，$H_{\rm top}$ 为顶线上的读数。把每个转角分开到互距超过 $4M$，再用竖直合力只由远端切向决定，得
$$
    2\cos\beta\int_{\rm 单射线}H_{\rm ray}
           +\int_{\rm 顶线} H_{\rm top}
     =2(1+\cos\beta)b_{\beta,M}=2\tau_M\sin\beta .
$$
每根斜射线的同向单楔都只比新图大，给出相应根的下盖 $h_{\beta,M}$。在顶线上分成左右两半，分别用近端单楔下盖。于是
$$
       \cos\beta\int_{\rm 单射线}(H_{\rm ray}-h_{\beta,M})
                        \le\int_{s/4}^\infty h_{\beta,M}(x)\,dx .
$$
左边的积分再乘 $\sin\beta$ 就是扩大两翼后的水平力。由 $\tau_M\to\tau$、顶点固定段上的单根传递和整份 $b_{\beta,M}\to\tau\tan(\beta/2)$，单楔尾积分收敛。$P_M^-$ 的上盖又至多
$\tau_M\tan\beta\tan(\beta/2)\le C\tau_M d^2/s^2$，故对 $s$ 从 $l$ 到无穷积分即得 (BK)。在 (BH) 用 $m=4d/s$ 得
$$
          \int_{s/4}^\infty h_{\beta_s}
             \le\int_{s/4}^\infty q(x,D)\,dx+C\, d/(s\sqrt D).
$$
交换两次积分得到 (BL)。若 (BH) 所用小角上界更小，(BL) 中 $40$ 相应增大即可。

## 台阶位置价格的系数

用[平直中段 (1)–(3)](middle.md)及该稿的 $G(v,w)$，即圆头条一条直边上到两端点距离 $v,w$ 处的根熵增。这里半径 $r$ 暂固定。$G$ 与 (BG) 中只依赖高度的函数不同。令
$$
 \begin{aligned}
  P(v,w)&=-\partial_w G(v,w),\qquad g_\ell(v)=G(v,\ell-v),\\
  M(\ell)&=\int_0^{\ell/2}v g_\ell(v)\,dv,\qquad
  T(\ell)=\ell\int_0^{\ell/2}(\ell/2-v)P(v,\ell-v)\,dv,\\
   P_0(\ell)&=\ell M'(\ell)-\ell^2 f_{r\ell}(r,\ell)/8
                                      \ \ge T(\ell)\ \ge0 .
 \end{aligned}
$$
取 $0<\gamma\le1$。直长按 $0<\ell<W$ 上的概率密度
$\gamma W^{-\gamma}\ell^{\gamma-1}$ 平均，写 $\langle\cdot\rangle$。则
$$
     \boxed{\quad
       \left\langle\frac{\ell^2}4 G(\ell/2,W-\ell/2)\right\rangle
          \le (1+\gamma)\langle P_0(\ell)\rangle+
                         \tfrac18\langle\ell^2 f_{r\ell}\rangle .
           \quad}                                                  \tag{BM}
$$
关键是同一根可先把另一侧平直段拉到整张长度表的最远端。

置 $M_*(\ell)=\int_0^{\ell/2}vG(v,W-v)\,dv$，$E=M-M_*$。有 $E\ge0$ 及 $E(W)=0$，故长度分部给
$$
       \langle\ell M_*'\rangle
           =\langle\ell M'\rangle+\gamma\langle E\rangle .
$$
再写
$$
     E(\ell)=\int_0^{\ell/2}v\int_{\ell-v}^{W-v}P(v,w)\,dw\,dv .
$$
每份 $0<v\le w,\ v+w\le W$ 的 $P(v,w)$ 在 $\langle E\rangle$ 中的系数，去掉共同归一常数后为
$$
        v\int_{2v}^{v+w}\ell^{\gamma-1}d\ell
            \le (v+w)^\gamma(w-v)/2 .
$$
因为 $v/\ell\le1/2$。右边恰为 $\langle T\rangle$ 的系数，故得 (BM)。可在[首矩稿](../../20261214-fixed-point-subtraction/work/pivot.md)的同一位置扰动下作分部，再按长度、半径测试传递。$\ell=0$ 端有 $M\le C\ell^2$，$T$ 只须非负。

取 $0<\epsilon<1/2$，设
$$
           h=\frac{\ell}{2(1-\epsilon)},\qquad
                   0<d\le\frac{\epsilon^2 h^2}{2r}.
$$
有 $q(h,d)\le G(\ell/2,W-\ell/2)$。把顶边根放在原点，向台阶方向的臂长为 $\ell/2$。从该臂端再向前 $\epsilon h$，圆帽上边已至少下降 $\epsilon^2 h^2/(2r)$；若超过半径则已没有圆帽。故整个圆头条含在台阶内，另一臂的延长不妨碍包含。用根增量单调性即可，台阶也可取 $H^\circ$。于是
$$
      \boxed{\qquad
       \langle h^2 q(h,d)\rangle
          \le \frac{1}{(1-\epsilon)^2}
                 \left[(1+\gamma)\langle P_0\rangle
                         +\tfrac18\langle\ell^2 f_{r\ell}\rangle\right].
                   \qquad}                                        \tag{BN}
$$
高度可以再在上述区间内任意平均。由于右边不再显含 $W$，(BN) 对同指数、不同正上端的混合概率表成立。因此适用于[固定幂表 (1)](angle.md)。具体地，给定 $z,q$ 后只需把 $w^{\gamma-1}\eta(w)$ 中非增的 $\eta$ 由上端截断作正叠加。$f_{r\ell}$ 的有号读数按该稿最后一节分部即可。固定 $D$ 并按同一正时间核平均时，右边除 $P_0$ 一项以外只付 $C_\epsilon D^{15}(1+k*J_D)$。该式把平顶中点上盖中较大的常数降至可任意接近一，但单用此式尚不能把 $P_0$ 的系数降到一以下。

## 圆角两侧各放一枚短圆弧，再删去深部

本节用[单个圆角](fillet.md)的 $C_0$，将左切点放在原点，盘心 $(0,-r)$。记
$$
       e_0(\theta)=h(r)-C_0(\theta),\qquad
       \delta_A(\theta)=h(r)-H_{T_{Ar}}(p_\theta),\quad
       Z_A(t,\theta)=2r^2\sin\theta\,\delta_A(\theta),
       \qquad t=\log r .
$$
$T_{Ar}$ 是右帽为本盘、左伸 $Ar$ 的圆头条。$Z_\infty$ 表 $A\uparrow\infty$ 的非降极限。以下只把它用在误差项，单端主项保留实际的有限臂。取 $0<\beta\ll1$，在左半弧上令
$$
          0<b\le\beta/2,\qquad
          J_b=[b,2b]\cap[0,\beta/2],\quad
          \xi=b^{13/12}/100,\quad M=b^{-1/3}.
$$
令 $k_\alpha$ 为[固定幂表](angle.md)的核，$0<\alpha<1/4$。有
$$
 \boxed{\begin{aligned}
  k_\alpha*\left[r^2\int_{J_b}
       \theta\,[e_0(\theta)-\delta_{C M}(\theta-\xi)]_+\,d\theta\right]
       \ \le{}&
        C b^{1/32}\{1+k_\alpha*J_D\}\\
       &+C b\,k_\alpha*\int_{c\beta}^{\pi/2}
                            \frac{Z_\infty(t,\phi)}{\phi}\,d\phi .
 \end{aligned}}                                                     \tag{BO}
$$
这里 $J_D$ 只用其在 $k_\alpha$ 下上盖 $F_r(Cr)$，$C,c$ 是与角度、表上端无关的固定常数。全部角量可固定后使用，最终再按几何档求和。本式还没有将 $C M$ 改成趋零的直臂比例。

### 高柱的两种截断

先将 $N\le r\le2N$，取
$$
       L=M N,\qquad L'=N\beta^{-1/3},\qquad
                          \rho=\xi L/100 .
$$
$L'\gg N$，$\rho\ll N$。以 $f_r(x)$ 表圆角上图，
$$
 f_r(x)=
 \begin{cases}
  0,& x\le0,\\
  \sqrt{r^2-x^2}-r,&0<x<r\sin\beta,\\
  r(\sec\beta-1)-x\tan\beta,&x\ge r\sin\beta .
 \end{cases}
$$
注意它对 $r$ 非降。取柱 $-3L<x<3L'$，先截在 $|z|<H$，$H\gg L$。对 $0\le p\le\rho$，在 $f_r+p$ 的下片上再并两枚圆盘。顶点固定在
$$
         (x_i,f_r(x_i)+3\rho),\qquad x_1=-L,\ x_2=L',
$$
半径 $6\rho+p$，圆心正对顶点下方。两圆盘均与原下片相接，写 $f_{r,p}$ 为新上图。它随 $p$ 增加，在每个 $x_i$ 处法速二阶消失。在 $|x-x_i|<\rho$ 处均为真圆弧，且
$$
        f_r+p\le f_{r,p}\le f_r+4\rho .
$$
这是以顶点固定而增大圆盘。圆盘上方的横截折角离顶点有固定倍 $\rho$ 余量。

取柱内底线 $b_r(x)=-r/3+\varphi(x)$，其中 $\varphi$ 支于两锚各自半径 $N/4$ 的横段，$|\varphi|\le N/100$。在各 $|x-x_i|\le N/8$ 令
$\varphi(x)=(x-x_i)^2/(4N)$，其余光滑截去。也可在这两个小窗用同量级的真圆弧代替。令
$$
 \begin{aligned}
     B&=\{b_r<z<f_{r,0}\}\cap{\rm 柱},\\
     U&=\{f_{r,0}<z<f_{r,\rho},\ x_1<x<x_2\},\\
     V_s&={\rm 柱}^c\ \cup\
       \{f_{r,0}<z<f_{r,\rho},\ x\notin(x_1,x_2)\},\\
     V_b&=\{z<b_r\}\cap{\rm 柱},\qquad
     D_0=\{z>f_{r,\rho}\}\cap{\rm 柱}.
 \end{aligned}
$$
将 $U$ 按 $p$ 扫入。到达中央弧时，原圆角的平移片位于 $B U_{<p}V_s V_b$ 中。若另一张有限图包含 $B U_{<p}$，则这张图的根读数减 $C_0$ 的正部，至多是 $B U_{<p}$ 与再加 $V_s V_b$ 的根读数差。用格胞平移换元，中央弧的扫速为 $\cos\theta$，所以左边的无权弧积分乘 $\rho$ 由
$$
              I(U:V_s\mid B)+I(U:V_b\mid B V_s)                    \tag{BP}
$$
上盖，常数可取二。全部条件有限或补面有限，两份无限条件都受这对图夹取。以下在式中省略格胞与转角平均。

### 第一项仅在两处需短半径

第一项上盖为
$$
 C\left(1+\log(L/\rho)+
          \sum_{R=N,\rho}\int_{c_0}^{C_0} F_{a R}(C_0 R)\,da\right).
                                                                    \tag{BQ}
$$
这里的 $F$ 是普通直扫的有限长度余量。说明在 (AA) 中改变几何倍率时所用的切法，避免让长柱的长宽比乘这一项。

在两个顶点各取半径 $\varepsilon\rho$ 的近端，分别把 $U,V_s$ 分成近端及余部。每侧按余部在先用链式。各自同一顶点两近端用 (AA) 的第一步，盘径取 $\rho$ 的固定小倍，先前条件在顶点附近介于两条相切圆弧间。终端直臂和截断代价均只用 $\rho$ 一档。两个不同顶点的近端可在其中一处外沿作一次小圈切断。其余项在两处取竖向截面，顶端截点在尚未扫入的一份近端上或已扫满的真圆弧上，水平离顶点可取 $\varepsilon\rho/2$，避开截口，方向按所分开的两方选择。由该点上下稍作调整，顶段在固定比例 $\rho$ 的柱中是[凸处切断](../../20261214-fixed-point-subtraction/work/bridge.md)的图。底端在 $b_r$ 的内弧，取固定比例 $N$ 的小窗也是严格凸的图。若一对近端或余部只需绕单点，优先用那里的小圈。

沿每份竖向截面在 $B$ 深处开槽，顶、底分别保留上述两种比例窗的桥。具体可在距顶部 $t$ 时按 $c_1\min(t,N)$ 给槽半宽，从顶桥的深端延到距底边 $c_2 N$ 处。常数取到顶端与顶桥底的宽度可在 $\rho$ 比例窗内接续，底端可按 $N$ 比例接到底桥。深槽挖去部分到另一翼及未给定外界的距离，在每处至少为
$$
        c_3\max\big(\rho,\min(N,\operatorname{dist}(\cdot,\{\text{两顶点}\}))\big).
$$
因此深槽的普通互信息只需 $C(1+\log(N/\rho))$。这里用 (D) 的两壳证明，把最内档从固定格数提到 $\max(\rho,1)$。若 $\rho$ 比一格小，顶桥的近端和截带可直接按有界站数保留，最内一档按固定格数即可。实际可先在 $\rho$ 足够大时用完整的桥，$\rho$ 小于某一固定大常数时把顶点固定格数内的站作为近端用维数去掉，这只改变最内一档和常数。若 $N$ 本身也小，(BO) 的左边用根维数直接控制，后面只需 $N$ 足够大。

其余每桥同样先读横截带的外护片，再读横截带。每处护片及截带在本桥的尺度上作，读数代价为常数，允许已有其它记录。删去远翼时用完整的普通互信息，不沿柱切成小矩形相加。说明距离下盖。在距某顶点 $t\in[C\rho,cN]$ 的闭层内，除桥所在的小窗，已有左右槽宽至少 $ct$。在 $[cN,c'L']$ 或 $[cN,c'L]$ 各自适用的区域，留在竖截线上下的两侧条件已被切开，横向接近竖截线的点只在 $O(N)$ 高内。两翼继续向两边延伸时，距离有正的线性下盖。若所比的另一方是柱外，则可再以柱端截点 $(-3L,0),(3L',0)$ 计距离，左、右活动区域分别止于 $-L,L'$，终端余量各与本侧长度可比。另一方无界时始终取有界的中央一侧作两壳。故与 (D) 的同一覆盖可用较大尺度 $L$，两顶点内截 $\rho$；允许用有限个中心，壳数至多 $C(1+\log(L/\rho))$。不同桥也只在常数个位置，按各自近片的较小尺度使用正距比较。读完记录再按原切断证明放回各自近端，最后至多固定枚半径 $aR$ 的整盘直臂。各小比例有固定余量，可按辅助半径平均。这样得到 (BQ)。

### 第二项用两个普通互信息相减

由纯性，(BP) 第二项恰为
$$
                  I(U D_0:V_b)-I(D_0:V_b).
$$
先送柱半高 $H$ 到无穷，两个量各自按有限穷尽处理。用 $D_+(r)$ 表柱内 $z>f_r(x)$ 的整块，$D_-(r)$ 表柱内 $z>f_r(x)+4\rho$ 的整块。两端分别用 $D_+(r)$ 和 $D_-(r)$ 上下盖。定义
$$
                        Z(r)=I(D_+(r):V_b(r)).
$$
这是非增函数，因为上片之下界非降，底片之上界非增。把 $Z(r+12\rho)$ 中的两端同时向上平移 $4\rho$，可见 $I(D_-(r):V_b(r))\ge Z(r+12\rho)$。确实 $b_{r+12\rho}=b_r-4\rho$。故以 $dr/N$ 平均，第二项至多
$$
                           C(\rho/N)(1+M).                           \tag{BR}
$$
所用 $Z(r)\le C(1+M)$ 可如下取得。两个半无限柱相距至少 $cN$，横宽至多 $6L$。在上柱高 $8L$ 至 $9L$ 切去水平横截带，先读两侧外护片再读该带，按[先读切口](../../20261214-fixed-point-subtraction/work/pin.md)只付常数。下方余部可包在边长 $C L$ 的方形中，上盖用该稿 (1) 的 $C(1+L/N)$。上方无穷尾与下方所有余部在横截带处相距 $L$，并在更远处有线性距离，用[薄条尖端分档 (7)](ribbon.md)从远往近求和，每档横宽为 $O(L)$，正幂和有界。以上均可先截在任意有限高度，代价与高度无关。

### 分成两条有限的直臂

对已在 $U$ 中进入的中央根，将整图向下移 $p$，再相对盘心取极角 $\phi$，向上为零，向右为正。所需有限比较图可取 $D_r$ 加两份外翼。左外翼位于 $-\pi/2<\phi<0$，高度相对盘心在 $r/2$ 以上，横坐标绝对值不超过 $4Mr$，在法向 $n_\xi$ 支撑线之下。右外翼位于 $\beta<\phi<\pi/2$，同样在半高以上，横距不超过 $4M' r$，其中 $M'=\beta^{-1/3}$，在法向 $n_{3\beta/4}$ 支撑线之下。在这些范围取满盘外区域，但为使图自盘心按径向相连，可把各条径向的起点接回圆上。这样是等比图形。

说明包含 $B U_{<p}$ 的细节。除小圆帽外，所需上方都在原圆角的两条切线之下。两个小圆帽至多超出各自切线 $4\rho$，但其横距分别至少 $L/2,L'/2$。左、右上述倾角留出的竖向距离分别至少 $c_4\xi L,c_4\beta L'$，都超过 $4\rho$。圆的上部只在所选的两个角扇区以外与所求弧重合，中央 $\phi\in(0,\beta)$ 时上图严格用原盘。加回的径向部分也不改变中央读数。左翼位于 $n_\xi$ 下的左直臂中，右翼位于同一标架中的右直臂，因为向右时由 $n_{3\beta/4}$ 转到 $n_\xi$ 上盖仍成立，两个臂的投影深度均小于 $2r$。这里 $\xi M,\beta M'$ 一致很小。两翼共同臂长可用 $C M r$。在 (BP) 应用此图时，图本身已由 $r,b,\beta$ 固定，不依赖根位置及扫入高度 $p$。

用[两翼四熵式](wing.md)的证明。条件量仍由 $F_r(C M r)$ 上盖。公共弧和两翼分别使用那里的非负项。支撑方向的微调如下。左翼缺额在 $\beta/4<\phi<\pi-c_5/M'$ 可由角 $\phi-\xi$ 的 $\delta_{C M}$ 上盖。对 $\phi\in[-\pi-c_5/M',\beta/4]$ 的其余位置，右翼在 $\phi\ge-\pi/2$ 时用 $n_{3\beta/4}$；再往下用 $n_{-2c_5/M'}$，取 $c_5$ 充分小，整只右翼仍放得下。对应盘角到两个端点至少 $c_6\beta$，且每段角换元的斜率绝对值为一。因此按单位时间段上带固定一阶导数上盖的光滑测试，四熵式给出的误差为
$$
    C\int_{I^+}\left[
      F_r(C M r)+\int_{c_6\beta}^{\pi/2}
                             Z_\infty(t,\phi)\,\frac{d\phi}{\phi}\right]dt .
$$
用于 $J_b$ 上的额外右翼单份读数也由第二项支付，因为用 $3\beta/4$ 时角隙至少 $\beta/4$。左翼的主项为 $\delta_{C M}(\theta-\xi)$。这一步沿用两翼稿中对共同圆弧的有号误差绝对值上盖，未取互信息的某一任意角解剖。

最后汇总。以 $\theta$ 为权，(BP) 的总费用乘以 $C b N/\rho$。因此 (BR) 只付 $C b(1+M)$，(BQ) 中不含短桥半径的部分至多 $C b^{1/4}(1+|\log b|+k_\alpha*J_D)$，这里已按时间核求和。短桥半径的时间位移为 $(3/4)\log b+O(1)$，由核的比值最多再损 $C b^{-3\alpha/4}$。四熵式中的 $F_r(C M r)$ 用凹性及[口径平均 (5)](aperture.md)，乘 $b$ 后只付 $C b(1+M) k_\alpha*J_D$。因 $1/4-3\alpha/4>1/16$，得到 (BO)。

## 长直臂的最远段可以单独吸收

接[截角 (1)](inner.md)和[同向平台 (1)](ledge.md)，这里只用有限长上盖的版本。记
$$
       \bar F(t)=F_{e^t}(e^t),\qquad
       j_M(t)=\int_0^{\pi/2}(Z_\infty-Z_M)d\theta .
$$
$Z_M$ 中的 $M$ 为直长与格半径 $r=e^t$ 的比。对任意 $M\ge32$、$0<\sigma<1/8$ 及 $0<\alpha<1/4$，有
$$
 \boxed{\begin{aligned}
 k_\alpha* j_M
    \le{}& k_\alpha*\int_\sigma^{\pi/2} Z_\infty(t,\theta)\,d\theta\\
          &+C_\alpha\,[\sigma M^3+M^{\alpha-1}]
                              (1+k_\alpha*\bar F).
 \end{aligned}}                                                     \tag{BS}
$$
这里 $M^3$ 仅取几何粗上盖。若只估 $0<\theta<\sigma$ 的积分，右边首项不用保留。$M$ 可取 $\sigma^{-a}$ 的足够大常数倍，$0<a<1/3$。第一个小量只调用本页下述有根替换，不用 (BO)。

### 下半面先填到盘心

将圆头条的两个盘心取在 $z=0$，横坐标为 $\pm l/2$，$l=mr$，$M/2\le m\le M$。记整只圆头条为 $T_m$，另取
$$
                      K_m=T_m\cup\{z<0\}
$$
并按开片填缝。用右端位置不变令左段延伸至无穷，所得片分别为 $T_\infty,K_\infty$。右上帽 $p_\theta=(l/2,0)+r n_\theta$，$0<\theta<\pi/2$。有限片用通常 $H$，两只 $K$ 用 $H^\circ$，$T_\infty$ 用 $H^-$，后者正是有限伸长下的根极限。于是
$$
  0\le \delta_\infty(\theta)-\delta_M(\theta)
       \le H(T_m;p_\theta)-H^\circ(K_m;p_\theta)
             + H^\circ(K_m;p_\theta)-H^\circ(K_\infty;p_\theta) .
                                                                    \tag{BT}
$$
两项单独非负。注意这只在上帽使用。

最后一项恰在[同向两翼 (BK)](arc.md)的水平力中。相对顶高 $r$，两翼各在半径 $r$ 的上半帽处从零降到 $r$ 的落差，随后是高差 $r$ 的水平线。$K_\infty$ 正是撤去左缺片的单翼。故
$$
    r\int_0^{\pi/2}\sin\theta
         [H^\circ(K_m;p_\theta)-H^\circ(K_\infty;p_\theta)]d\theta
                    \le P^-(l,r).
$$
纵使末端有竖切线，有限窗内的单调比较只用两翼高度包络，传递时水平速度有界且仅沿有限弧。对 $M$ 充分大，$r\le l/8$。按[平台 (1)](ledge.md)，任取 $l/5\le R'\le l/4$，
$$
                    2r P^-(l,r)\le \frac{C}{M}
                                      [1+F_{R'}(10R')].
$$
取 $R'=l/5$ 并用凹性，按 $k_\alpha$ 卷积只把右端的 $\bar F$ 平移 $\log M+O(1)$，得 $C_\alpha M^{\alpha-1}(1+k_\alpha*\bar F)$。若平台稿取平均上盖，亦用同一时间位移。

### 上方整条直边只在两端切割

对第一项以 $m\in[M/2,M]$ 的均匀分布平均。先取 $N<r<2N$，设 $a=\pi/4$。在左右两帽各固定从顶线量起角 $a$ 的点及法向。以其横坐标的绝对值
$$
           X=l/2+r\sin a
$$
和 $r$ 作新参数。纵向平移使固定点高度为零。于是盘心高度 $-r\cos a$，在固定 $X$ 时 $l'=-2\sin a$。整只 $T_m$ 随 $r$ 增大，上边法速在直段为 $1-\cos a$，在两帽上为 $1-\cos(\theta-a)$。右帽下半也取从上量的整角，左帽用反射角。因此这是一条完整的非负扫动。$K_m$ 的额外下半面会随 $r$ 向下移动，以下将其一次性放在远方。

固定 $X$，在覆盖所需 $r$ 的闭段 $[r_-,r_+]\subset [N,2N]$ 操作，取初始圆头条为 $B$。使 $m$ 只须在 $[M/3,2M]$ 内，或缩短参数段。记 $A$ 为扫入片中 $|x|<X$、在初态**顶边上方**的部分。外端停止处正是两枚真圆相切点。把整份最终圆头条外加 $z<-r_-\cos a$ 的下方，再扣除 $B\cup A$ 作为 $V$。在 $A$ 中按首次进入取根，给定 $B A_{<r}$ 的读数在 $H(T_m)$ 以上，再给定全部 $V$ 后的读数在 $H^\circ(K_m)$ 以下。对无穷下方可在有限纯态中用更大的上下截断，或直接给 $V$ 加上远离所用图的整份外界使其补片有限。故
$$
       c\int_{r_-}^{r_+}dr\ r\int_0^{a/2}
                  [H(T_m;p_\theta)-H^\circ(K_m;p_\theta)]d\theta
                        \le I(A:V\mid B).                           \tag{BU}
$$
分隔圈在两处固定点附近横切，在两点间的 $B$ 内部按距顶面固定小倍 $N$ 的距离延伸，在外部向上绕回。另一面额外给定的下半平面与中央扫片保持 $c N$ 距离，因 $|x|\le X$ 的初始顶面不低于零。两端都是 (AA) 第一节的凸端。于是
$$
       I(A:V\mid B)\le C M^3+
                   C\int_c^{C} F_{Ns}(C N)\,ds .                  \tag{BV}
$$
具体是先读两端固定小倍 $N$ 外的余片，再在各近端放普通切盘。除同点一对近端外的所有项都可在两枚真圆弧的内段横切，不在平直段上横切。每一桥及护片仍在原来的 $N$ 比例上，读取整条中央区域后的远部正距项可用边长 $c'N$ 的三维块覆盖。最长有界直径为 $O(M N)$，[多方片两壳](../../20261214-fixed-point-subtraction/work/bridge.md)中整块支配常数的对数至多为 $C(1+M)^3$。这里不把一个量子互信息当成许多小片互信息的和。曲切终端只须固定数目的直扫量。小于固定大格数的 $N$ 可直接在 (BU) 左边用单站上盖。

从 $dm\,dr/(Mr)$ 变为 $2dX\,dr/(Mr^2)$，$X$ 的总长 $O(M N)$。在 (BU) 恢复 $r^2$ 角积分再用 (BV)，得
$$
 \int_{\log N}^{\log(2N)}\mathbf E_m
    \left[r^2\int_0^{a/2}
      [H(T_m;p_\theta)-H^\circ(K_m;p_\theta)]d\theta\right]dt
          \le C M^3+C\int_{I^+}\bar F(t)dt ,
$$
$I^+$ 表原时间段的固定扩张。用 $2\sin\theta\le2\sigma$ 在 $0<\theta<\sigma$ 上支付，再用 $Z_\infty$ 控其余角，得到 (BS)。

由 $j_u\le\int Z_\infty$ 以及 $F_r(r)=\int_0^1 j_u\,du$，(BS) 将 $F_r(r)$ 的上盖问题减到有限长度之间的差：
$$
     \bar F=j_M+\int_0^1\!\!du\int_0^{\pi/2}
                                     (Z_M-Z_u)\,d\theta .
$$
尤其 (BT) 的同侧平台只用于长端，不能将其中 $M^{-1}$ 的系数原样用于趋零的短臂。

## 圆整的负项保留原系数

仍用[圆整 (1)–(4)](fillet.md)的单角符号，以下用 $D$ 作小角上限，与该页的两尖间距无关。取[口径表](aperture.md)的光滑非增截断 $\eta$，令
$$
 \rho_D(\beta)=\frac{c_p}{D}
       (\beta/D)^{p-1}\eta(\beta/D),\qquad
 \int_0^\infty\rho_D\,d\beta=1,\qquad
 V_D=-\beta\rho_D'(\beta).
$$
$V_D$ 是非负概率密度，$c_p\asymp p$。在 $u=\theta/D$ 上记
$$
    m_D(\theta)=\min(u^p,1),\qquad
    h_D(\theta)=\min(u^p,u^{-1}),\qquad
    m_D^*(\theta)=m_D(\theta)-C_0(p+D^{1/12})h_D(\theta).
$$
$C_0$ 为足够大的固定常数，先固定 $0<\alpha<1/4$，再固定 $C_0$，取 $p<1/12$ 和 $D$ 充分小。$m_D^*$ 在 $[m_D/2,1]$ 内，在每个远离零的角段上一致趋一。以下 $S^m$ 取[截角 (1)](inner.md)，$k=k_\alpha$。有
$$
 \boxed{\begin{aligned}
 k*\int_0^\infty (-\rho_D'(\beta))\,
       [\mathcal D_0-(2z-\beta)B'(t)/\pi]\,d\beta
    \ \le\ & k*(y-S^{m_D^*})
             + C D^{1/32}(1+k*\bar F).
 \end{aligned}}                                                     \tag{BW}
$$
$z=\tan(\beta/2)$。这里没有 $J_D$。右边若另需保留 $C_1(p+D^{1/12}) k*S^{h_D}$ 的正量，可将 $C_0$ 再加 $C_1$，相应再缩小 $p,D$。这也是将 (BW) 用于下盖时把 $m_D^*$ 再减小的含义。

### 连续移动角段

(BO) 中 $J_D$ 可以直接换为 $\bar F$。确实 (BQ) 及四熵式中每份 $F_r(Cr)$ 都由 $\max(C,1)\bar F(t)$ 上盖。现在将主项中的有限 $\delta$ 放至 $\delta_\infty$，定义
$$
 \begin{split}
  \phi_v(\theta)&=\theta-(\theta/v)^{13/12}/100,\qquad
      d\lambda(v)=\frac{dv}{v\log 2},\quad 1\le v\le 2,\\
  R_\beta(t)&=4r^2\int_0^{\beta/2}w_\beta(\theta)
            \int [e_0(\theta)-\delta_\infty(\phi_v(\theta))]_+
                                                   d\lambda(v)d\theta .
 \end{split}
$$
对每个 $b\in(0,\beta/2]$ 用 (BO)，以 $db/(b\log 2)$ 积分。固定 $\theta$ 时恰有 $b=\theta/v$，$1\le v\le 2$。用 $w_\beta\le C\beta\theta$ 得
$$
      k*R_\beta\le C\beta^{1+1/32}(1+k*\bar F)
                  +C\beta^2 k*\int_{c\beta}^{\pi/2}
                                      Z_\infty(t,\phi)\frac{d\phi}{\phi}.
                                                                    \tag{BX}
$$
连续移动的用意在于主项可以对每个 $v$ 作一次一一换元。按单角对称性，
$\mathcal D_0=4r^2\int_0^{\beta/2}w_\beta e_0\,d\theta$。
对固定 $v$，$\phi=\phi_v(\theta)$ 的反函数有
$$
    \frac{\sin\theta}{\sin\phi}\frac{d\theta}{d\phi}
          \le 1+C\phi^{1/12},\qquad
               0<\phi<\phi_v(\beta/2)<\beta/2 .
$$
故由 $w_\beta\le z\sin\theta$，
$$
      \mathcal D_0\le R_\beta+
             2z\int_0^{\beta/2}(1+C\phi^{1/12})Z_\infty(t,\phi)d\phi .
$$
这里没有把相邻两个角段的交叠重复计入。利用盘的一阶式 $B'/\pi=y-x$，$\int Z_\infty=y$ 和 $0\le 2z-\beta\le C\beta^3$，于是
$$
 \begin{split}
 \frac{\mathcal D_0-(2z-\beta)B'/\pi}{\beta}
   \le\ & y-\int_{\beta/2}^{\pi/2} Z_\infty(t,\phi)d\phi
       +C\int_0^{\beta/2}\phi^{1/12} Z_\infty(t,\phi)d\phi\\
       &+R_\beta/\beta+C\beta^2 x .
 \end{split}                                                        \tag{BY}
$$
特别不能先把 $2z$ 直接换为 $(1+O(\beta^2))\beta$ 再丢掉盘项，因那会多出 $\beta^2 y$。

### 按角上限积分

对 (BY) 用 $V_D$ 平均。$\int_0^{2\theta}V_D\,d\beta$ 在 $\theta\ge D/2$ 时等于一，较小角至少为 $(1-p)m_D(\theta)$，因 $V_D\ge(1-p)\rho_D$，高端截断把 $\rho_D$ 的质量向下移。角移的费用由 $\theta^{1/12}{\bf1}_{2\theta<D}\le D^{1/12}h_D(\theta)$ 控制。由
$V_D(\beta)\le C p D^{-p}\beta^{p-1}{\bf1}_{\beta<D}$，
(BX) 的最后一项除以 $\beta$ 平均后在每个 $\phi$ 上的系数至多为
$$
           \frac{C}{\phi}\int_0^{\min(D,\phi/c)}\!\!\beta V_D(\beta)d\beta
                             \le C p h_D(\phi).
$$
其余费用用 $x$ 的统一上盖。合并得到 (BW)。证明也允许在 (BY) 先留出非负余项，再平均。在 $y$ 项与盘导数抵消后，无须对 $y$ 另作关于 $D$ 的一致可积性假定。
