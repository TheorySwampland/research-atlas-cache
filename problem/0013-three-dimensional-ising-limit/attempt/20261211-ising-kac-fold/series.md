# 任意非负实场的环带屏蔽级数

固定三维最近邻临界自由格，$h_i\ge0$，每个站的场有限，不限大小或支撑密度。取 $G(0,x)$ 为零场二点，$q_r=G(0,\lfloor r\rfloor e_1)$。沿用[实际磁荷的振幅界](amplitude.md)、[任意有号投影][signed]、[实场比较][odds]、[偶图样融合][fusion]及 t13t 的[双流根删除 (2)][delete]。下文不假设 C。主要新点是各环带不必极疏，允许相邻环带接壤。

## 陈述和两个极限的顺序

记 $h_j$ 为 $h$ 限制到 $2^j\le |x|_\infty<2^{j+1}$，$j\ge0$，对任一有限支撑场 $v$ 记
$$
  W_v=\frac{e^{v\cdot\sigma}}{E e^{v\cdot\sigma}},\qquad
  a(v)=\ell(W_v),\qquad
  b(v)=\lim_{|z|\to\infty}\frac{\Gamma_v(0,z)}{G(0,z)}
      =\ell(\sigma_0 W_v)-E_v\sigma_0\,a(v).
$$
令 $a_j=a(h_j)$。定义 $b_\infty(h)$ 为 $h$ 限到越来越大的有限区域后 $b$ 的极限。GHS 保证它等于对有限子集的下确界。它先送外站趋无穷，然后再扩大场的支撑。

**判据。**
$$
 \boxed{\qquad
      b_\infty(h)>0
            \quad\Longleftrightarrow\quad
               \sum_{j\ge0} q_{2^j}a_j^2<\infty .
 \qquad}                                                            \tag{1}
$$
若级数发散，在先给**整个**场后也有 $\Gamma_h(0,z)/G(0,z)\to0$，所有方向成立。若级数收敛，对任何满足
$$
              |z-x|_\infty\ge c\,\max(|z|_\infty,|x|_\infty)
                      \quad (x\in\operatorname{supp}h)               \tag{2}
$$
的远站列，先给整个场后该比值仍有严格正下极限。常数可依赖 $c>0$ 及 $h$。一般收敛方向不要求穿入强场所在处的终点也有正下盖。若只需发散方向，可加入无穷强的正钉值。允许截断原点的硬壁见[硬钉补充 (1)](wall.md)，任意终点的全场精确渐近见[两端分解 (1)](endpoint.md)。

## 预备估计

非负场的磁荷随场增加而增，并有 $a(v+w)\le a(v)+a(w)$，由 FKG、GHS 在远点读出。若 $v$ 支于半宽 $r$ 的盒且 $x$ 距盒心为 $d\gg r$，则
$$
                      m_v(x)\le C q_d a(v),                         \tag{3}
$$
由[振幅稿 (3)](amplitude.md)后的远端式。若 $v$ 支在一组或两组相邻环带中，$x$ 到其支撑距离有固定比例的环带半径下界，则仍可使用 (3)，$d$ 取两者距离。只须把环带分成固定多个小盒，在每盒使用 (3) 后以 GHS 相加，每份磁荷至多为 $a(v)$。下文常数允许依赖固定分盒比例。

若 $l\ge j+2$，则
$$
  0\le P(h_j+h_l)-P(h_j)-P(h_l)
                  \le C q_{2^l} a_j a_l,\qquad
                 P(v)=\log E e^{v\cdot\sigma}.                     \tag{4}
$$
在 $h_l$ 分成的小盒上逐一估计，$h_j$ 亦然，因非负场下混合二阶导数为非负协方差且随场逐项下降，全部跨项至多为分盒配对之和。这里各小盒可取两个尺度中**较大的**半径的固定小倍，保证盒间距是盒宽的充分大倍，盒数有固定上界。对每对小盒，分别投到半径 $c2^l$ 的两张不接触界面，[振幅稿 (3)](amplitude.md)使两个归一权的投影偏一至多 $C g_{2^l}a_j,C g_{2^l}a_l$。直接在该尺度用振幅稿 (2) 的证明亦可，因从鬼点向完整界面的接线估计只用界面尺度。于是两个归一权的乘积期望减一至多 $C q_{2^l}a_j a_l$，再用 $\log(1+x)\le x$。小半径的有限尺度误差可增大常数，或从固定大 $j$ 起算。

## 收敛时允许相邻环带接触

以下在一份零场有源双流的根分量 $K$ 上，记
$$
      A_K(v)=P(v)-P_{G\setminus K}(v).
$$
$P_{G\setminus K}$ 是删图后以其零场归一的压强，删去站的场一并删去。由 GKS，$A_K(v)\ge0$。先在有限自由宿主上计算，固定有限份场、端点后耗尽。令 $H=\sum_{i=m}^{l-2}h_i$、$v=h_{l-1}$、$w=h_l$。有
$$
   A_K(H+v+w)\ \le\ A_K(H+v)+A_K(v+w)
         +\sum_{i=m}^{l-2}\big[P(h_i+w)-P(h_i)-P(w)\big].          \tag{5}
$$
确实 $P(H+v+w)-P(H+v)-P(v+w)+P(v)$ 是两组正方向混合导数的积分，GHS 允许撤掉 $v$ 再分拆 $H$ 上盖。删图中同一混合差非负。相减后丢掉 $-A_K(v)$ 即得 (5)。这避免了对共边的两个环带直接作小相互作用估计。

对有限尾段 $h_{[m,n]}$ 迭代 (5)。以 $e^{-2A_K}$ 表示[双流根删除][delete]的截断二点比，用 $1-\prod p_i\le\sum(1-p_i)$ 于 $0\le p_i\le1$，再用 (4)，得
$$
 \begin{aligned}
   1-\frac{\Gamma_{h_{[m,n]}}(0,z)}{G(0,z)}
   &\le \sum_{j=m}^n
       \left(1-\frac{\Gamma_{h_j+h_{j+1}}(0,z)}{G(0,z)}\right)
       + C\sum_{m\le j<l-1\le n-1}q_{2^l}a_j a_l .                 \tag{6}
 \end{aligned}
$$
末组令 $h_{n+1}=0$。在有限图先保留 (5) 的原压强差，耗尽后才用 (4)。因 $g_{2^l}/g_{2^j}\le C 2^{-\alpha(l-j)}$，双和至多 $C\sum_{j=m}^n q_{2^j}a_j^2$。

先送 $z$ 至无穷，或直接让它满足 (2)。每对相邻组 $V=h_j+h_{j+1}$，GKS 给
$$
    1-\Gamma_V(0,z)/G(0,z)
         \le m_V(0)m_V(z)/G(0,z)
         \le C q_{2^j}(a_j+a_{j+1})^2                             \tag{7}
$$
由 (3) 和 $a$ 的次可加性。故取 $m$ 大，整个尾段的比值至少 $1/2$，一致于 $n$。再令 $U$ 为前面全部有限个场，包括原点。逐图有
$$
             A_K(U+v)\le A_K(v)+2\sum_i U_i ,
$$
因为原图和删图的 $P$ 对场的每一偏导绝对值至多一。双流公式遂给尾段的正下盖乘 $\exp(-4\sum_i U_i)$。这证明 (1) 的收敛方向及 (2) 的断言。

## 远处增加一小片的严格损失

以下常数和尺度门槛可依赖固定的 $\delta>0$。设 $u\ge0$ 支在 $B_R(0)$，$b(u)\ge\delta$。设外侧 $v\ge0$ 支在 $B_s(o)$，$d=|o|_\infty$，要求 $R/d,s/d$ 均充分小。则
$$
       b(u)-b(u+v)\ge c_\delta q_d a(v)^2 .                          \tag{8}
$$
重要的是余项必须相对 $a(v)^2$ 很小，不能仅用整盒的最大代价。

写 $U=W_u$，$F=(\sigma_0-m_u(0))U$，$W_{\rm e},W_{\rm o}$ 为 $W_v$ 的翻号偶、奇部。把 $U,F$ 投到半径 $d/5$ 的原点界面，另把 $W_{\rm e}-1,W_{\rm o}$ 投到以 $o$ 为心半径 $d/5$ 的界面，以下仍用原字母表示这些投影。任何远端系数、各处的均值、跨两处的配对都不变。令
$$
          e=(R/d)^\gamma,\qquad f=(s/d)^\gamma,\qquad
                            t=g_d a(v).
$$
取各处通用的充分小 $\gamma>0$。有
$$
 \begin{gathered}
       EU=1,\quad \|U-1\|_\infty\le C e,\quad
       EF=0,\quad \ell(F)=b(u),\\
            F=b(u)\,M+O_\infty(g_d e),\qquad
              M=E[\sigma_0\mid\text{原点界面}],\\
       EW_{\rm e}=1,\quad \|W_{\rm e}-1\|_\infty\le C t^2 f,\qquad
                 W_{\rm o}=a(v)\,N+O_\infty(t f),\qquad
              N=E[\sigma_o\mid\text{外片界面}] .                   \tag{9}
 \end{gathered}
$$
第一行用相对混合。第二行先把 $F$ 投到半径 $C_0 R$ 的界面，$U$ 的投影有常数上盖。按该界面条件，$u$ 下中心均值与 $m_u(0)$ 的差至多 $C g_R$，因为[共同实场差比较][odds]用零场全正臂上盖其振幅。故这一次投影的上确界至多 $C g_R$，再用[有号首项][signed]得到第二行。第三行先在 $C_0s$ 投影，用[振幅稿 (3)](amplitude.md)后分别用[偶融合][fusion]与有号首项。$M,N$ 有 $C g_d$ 的上盖，且 $E MN=G(0,o)$。

现先只给 $U W_{\rm e}$ 归一，对其余量定义
$$
 \begin{gathered}
      p=E U W_{\rm e},\quad q=E U W_{\rm o},\quad
      r=E F W_{\rm e},\quad v_1=E F W_{\rm o},\\
      P_1=\ell(U W_{\rm e}),\qquad Q_1=\ell(U W_{\rm o}).
 \end{gathered}
$$
由 (9) 及半径 $2d$ 的磁荷一次范数上盖，
$$
 \begin{aligned}
 &p=1+O(t^2 f),\quad q=O(e t),\quad r=O(g_d t^2 f),\\
 &v_1=b(u)a(v)G(0,o)+O(g_d t(e+f)),\\
 &P_1=O(1/g_d),\qquad Q_1=a(v)+O(e t/g_d).
 \end{aligned}                                                       \tag{10}
$$
$t$ 有固定上盖。按该偶混合律的零远端极限计算，原点与远站的归一截断二点为
$$
           \ell(F W_{\rm e})/p-rP_1/p^2
                                    =b(u)+O(t^2 f).                 \tag{11}
$$
最后一步仍用 (9) 和一次范数上盖。这里 $W_{\rm e}$ 是密度的偶部，未将它当成外图实场。

这个混合律正好是 $u+v$ 和 $u-v$ 两份律按 $(p\pm q)/(2p)$ 混合。给两份均值取差，原点的差和远站的差除零场二点后的极限分别为
$$
              \frac{2(pv_1-qr)}{p^2-q^2},\qquad
              \frac{2(pQ_1-qP_1)}{p^2-q^2}.
$$
由 (10) 和 $b(u)\ge\delta$，前者至少 $c_\delta g_d t$，后者至少 $c t/g_d$。两种混合概率都有固定正下界。全协方差公式显示，两份 $b(u\pm v)$ 的加权平均比 (11) 至少小 $c_\delta t^2$。由[同异号比较][real]，$b(u+v)\le b(u-v)$，故令 $s/d,R/d$ 足够小，吸收 (11) 的误差，即得 (8)。

## 发散时抽取互相分离的环带

反设 $b_\infty(h)\ge\delta>0$。把每个环带划成固定个小盒，每盒半径与距原点之比足够应用 (8)，可让小盒比原环带窄任意固定倍。由磁荷的单调与次可加，若 (1) 的级数发散，至少有一类对应的小盒使该级数仍发散。再将这些半径的二幂下标按充分大的固定整数取余，选一类和仍发散。这样当前小盒以前的所有选中小盒都在 (8) 要求的原点内盒中。每次只加当前小盒的场，GHS 保证加完以后的每份 $b$ 仍至少为 $\delta$。但 (8) 的损失和发散，与 $b$ 在 $[0,1]$ 内矛盾。这证明 (1) 的另一方向。对先给整个场的全方向消失，用 GHS 将 $\Gamma_h$ 上盖于任何固定有限截断的协方差，再将其 $b$ 送零。

[odds]: ../20261211-tangent-uniqueness/box/posterior.md
[signed]: ../20261211-tangent-uniqueness/higher/signed.md
[fusion]: ../20261211-tangent-uniqueness/fk/fusion.md
[delete]: ../20261211-conformal-locality/choice/magnetic/delete.md
[real]: ../20261211-tangent-uniqueness/core/surface.md
