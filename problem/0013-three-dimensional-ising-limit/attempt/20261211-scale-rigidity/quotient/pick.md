# 热响应除以磁响应的半平面正性

本稿和后续各稿使用 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md) 的临界自由态。$X$ 是任一实际磁化场切线，允许固定正倍数。所有窗光滑紧支，实窗未指定非负时可以有号。用 t13s 的[磁单位 (3)][mag]与[热单位 (1)–(2)][heat]，记
$$
 \begin{array}{lll}
 Z(z)=E e^{X(z)},&
 L(z)=\mathcal L_X(e^{X(z)}),&
 B(z)=\Lambda_X(e^{X(z)}),\\
 M(v)=Z(iv),&
 H(v)=L(iv)/i,&
 E_2(v)=B(iv).
 \end{array}
$$
$E_2$ 是热插入，$E$ 是期望。$\Lambda_X(X(\phi)^2)=1$，其中 $\phi$ 是固定的非负紧支光滑概率窗。记 $A(p,q)=\Lambda_X(X(p)X(q))$，$|p|=\int p$ 只用于非负窗。

本页新增的是下述热响应与磁响应之比的连续场传递及其应用。直接输入为 c4-09（`53cdd9c1`）[改键 (5)、(7)][edge]，t13s 的磁、热两端传递及本端[远端严格性][ray]。沿用上游候选结论，未独立复核长链。

## 三个整函数

对任一实窗 $v$ 和有限组非零非负窗 $f_j$，令 $w=v+\sum z_j f_j$，$\Im z_j>0$。则
$$
     M(w)\ne0,\qquad
     \Im\frac{H(w)}{M(w)}>0,\qquad
     \boxed{\quad\Im\frac{-E_2(w)}{H(w)}\ge0 .\quad}                 \tag{1}
$$
前两项见[相位稿 (4)](../zero/phase.md)。特别当 $v=0$ 时最后一项也严格，故 $E_2$ 在这里无零。正实源使用的对应分式是
$$
                 R(z)=\frac{B(z)}{L(z)} .
$$
确实 $R(iw)=i(-E_2(w)/H(w))$，代入 $\Im w\ge0$ 时要求其原实部非正，翻号和奇性即得所需方向。

## 保持同一枚远端短键

有限连通铁磁图记 $Z_G$ 为零场归一指数矩。取邻站 $a,b$，$G_{ab}=E_G\sigma_a\sigma_b$。引稿 (7) 给出
$$
  \Re\frac{E_G[(\sigma_a\sigma_b-G_{ab})e^{\sigma(z)}]}
               {E_G[\sigma_b e^{\sigma(z)}]}\ge0                    \tag{2}
$$
于各坐标实部严格正的管。若只非负，可先乘分母模平方，再取连续极限。这一步避免了落到管边界后先要求分母无零。完整自由盒耗尽后，对固定有限支撑复场和固定 $\varepsilon_b=\sigma_b\sigma_{b+e_1}$ 同样有两分子相乘的实部非负。

指定站 $0$ 及 $\varepsilon_0$。在**原格**将 $b$ 送到无穷。先把 (2) 分子的原始期望除以 $\operatorname{Cov}_0(\varepsilon_b,\varepsilon_0)$，分母的原始期望除以 $G(0,b)$，两者都是正的，故乘开形式不改符号。由[热秩一 (3)][rank]和[磁首项 (2)][mag]，这两个读数分别趋于
$$
           L_{\rm lat}(e^{\sigma(z)}),\qquad
                 \ell_{\rm lat}(e^{\sigma(z)}).
$$
第一个是原格热泛函，第二个是原格磁泛函。此处先固定支撑，实部和虚部分开应用估计，故不需要热首项对长距离格宽的统一相对误差。

再取固定有限组连续窗对应的格胞场，磁、热两端分别除以 $u_s,\lambda_s>0$，传给切线。由[热单位 (2)][heat]、[磁单位 (3)][mag]得
$$
                  \Re\left(B(z)\overline{L(z)}\right)\ge0
                                   \quad (\Re z\ge0).               \tag{3}
$$
固定窗上的指数矩传递可先截断再按局部一次范数界和 Wick 延拓至复紧集。对 $\Re z\le0$ 实部换号，得 (1)。$v=0$ 时沿 $w=i t\sum f_j$，$t>0$，有 $L(-t\sum f_j)<0$ 与 $B(-t\sum f_j)>0$，可保留各自正权展开的一次、二次项，后者用[热二点 (5)][heat]。故由最小值原理严格。

## 零磁荷处

在有号实窗上，对任何 $p\ge0$，有
$$
              E_2(v) D H(v)[p]-H(v)D E_2(v)[p]\ge0 .              \tag{4}
$$
在 $H\ne0$ 处这是 (1) 的边界法向导数，亦即实参数上的导数乘 $H^2$。若 $H(v)=0$，则 $M(v)\ne0$ 且 $M(v)D H(v)[p]>0$ 对非零 $p$ 成立，由[远端严格性 (1)][ray]。故 (4) 由连续性延至全体，并得
$$
        H(v)=0\quad\Longrightarrow\quad E_2(v)/M(v)\ge0 .           \tag{5}
$$
这是[中性实源界 (3)](../response/neutral.md)在纯虚源上的相反号版本，允许跨过任意多个配分零点。

若 $H(v)=E_2(v)=0$，则更有
$$
                   D E_2(v)[u]=0\qquad(\text{所有实窗 }u).          \tag{6}
$$
由 $D H(v)[p]\ne0$ 可在 $p$ 方向隐式校准任意 $u$ 的双侧扰动保留 $H=0$。在该超曲面上 (5) 的零值为极值，所以 $D E_2(v)=c D H(v)$。令 $\phi_y$ 是概率窗的远平移。由[两盒公式 (2)](../response/addition.md)的热项，
$$
   D E_2(v)[\phi_y]=-\Lambda_X(\sin X(v)\,X(\phi_y))=o(1).
$$
确实两端皆奇，唯一可能的增长项含 $H(v)=0$，可先固定距离从原格传递两奇量之积，所余绝对误差有严格幂。另一方面由[热读出 (2)][read]，$D H(v)[\phi_y]=M(v)+o(1)$。故 $c=0$。原点即是相消的例子，未据此排除所有非零窗上的相消。

## 正射线上的交错

对非零 $f\ge0$，令 $a_n$ 是 $M(t f)$ 的正零点，$b_n$ 是 $H(t f)$ 的正零点，均按递增列出。则
$$
          a_1<b_1<a_2<b_2<\cdots .
$$
由[严格相位 (1)、(5)](../zero/phase.md)，$H/M$ 递增，在每个配分零点有严格的正权单极点，原点为零。配分的正根有无穷多个，见[固定排名][zeros]。两列零点全为实单根。

另有正测度表示
$$
             R(t f)=\int_{[0,b_1^{-2}]}\frac{t}{1+x t^2}\,d\nu_f(x),
          \qquad \nu_f([0,b_1^{-2}])=\frac{A(f,f)}{2|f|}.          \tag{7}
$$
测度只可能支在零和各 $b_n^{-2}$。这由 (1) 及与[正实部稿 (2)][pick]相同的一元 Herglotz 证明，$B$ 偶、$L$ 奇，原点可去，一次项给总质量。零点上不发生相消时，相应质量恰为
$$
                 \nu_f(\{b_n^{-2}\})=
                         \frac{2 E_2(b_n f)}{b_n^2\,\partial_t H(t f)|_{t=b_n}} .
$$
零处无质量。对 $t\ge1$，$B(tf)/Z(tf)$ 在固定盒内有界，而 $L(tf)/Z(tf)\ge Q_X(f)>0$，故 $R(tf)$ 有界，(7) 排除线性项。因而沿正射线有无穷多个不相消的极点，否则 $R(tf)\to0$，与 $B(tf)/Z(tf)$ 在 $t=1$ 严格正、在 $t\ge1$ 非减及磁荷有界矛盾。热荷的单调性来自有限图正场下 GKS 对短键，再取以上相同顺序的极限。

因此未消去的相邻两个极点之间恰有一个 $-E_2/H$ 的简单零点。若某个 $b_n$ 处相消，由 (6) 在这个点 $-E_2/H$ 也为零。其导数严格正，由 (7) 对实参数 $-E_2(tf)/H(tf)$ 求导即得。故 $E_2(t f)$ 在这样的 $b_n$ 处恰是二重零点。这里没有假定每个磁零点都是热比值的极点。

## 首根上的常数

令 $a=a_1$，则 (7) 还给
$$
 \frac{a\,A(f,f)}{2|f|}
     <\frac{-E_2(a f)}{H(a f)}
     \le\frac{a\,A(f,f)}{2|f|}\frac1{1-a^2/b_1^2}.                 \tag{8}
$$
这是[严格热插入](../zero/strict.md)的定量加强，且对首根处最后一个比值的定义没有除零。严格下界仅用 (7) 的正质量位于正轴。上界也可把 $b_1$ 换成第一个不相消的磁零点。尚未从这一组谱度量得到跨格距选择。

[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[heat]: ../../20261211-tangent-uniqueness/thermal/charge.md
[rank]: ../../20261211-tangent-uniqueness/thermal/rank.md
[read]: ../../20261211-tangent-uniqueness/thermal/read.md
[edge]: ../../20261211-ising-c4-09/deform/transport.md
[ray]: ../zero/remote.md
[zeros]: ../../20261211-tangent-uniqueness/field/zero.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
