# 热留数不消失时的磁根距离

来自与 01、05 的讨论。采用 05 [清洁环 (1)–(2)][barrier]、t16v [热秩一 (2)][rank]、[热单位 (1)–(2)][heat]、[热下幂 (1)][power]、[磁单位 (2)–(3)][mag]及本端[热磁商 (1)–(3)](pick.md)、[热插入 (1)](../zero/strict.md)。上述工作稿均未在此通审。固定实际切线 $X$，$K_X(1)=1$，热单位按热单位稿。$v$ 为非零非负光滑体窗，支撑在半宽一的盒内，$F_X(v)=1$。允许每次更换切线和窗口，不需密度共同上盖。

用[热磁商](pick.md)的三个整函数，在 $0<t<1$ 写
$$
       J(t)=H(tv)/M(tv),\quad T(t)=-E_2(tv)/M(tv),\quad
       U(t)=T(t)/J(t).
$$
两个正留数取 $p=\lim_{t\uparrow1}(1-t)J(t)$ 和 $e=\lim_{t\uparrow1}(1-t)T(t)$。记 $y_H>1$ 为 $H(tv)$ 的第一枚正根，$y_2$ 为第二枚配分正根，置 $b=1-y_H^{-2},\ d=1-y_2^{-2}$。由[交错](rank.md)有 $0<b<d<1$。

## 两个结论

存在统一指数 $1<q<3$ 使
$$
 \boxed{\begin{aligned}
       T(t)&\le C\left(J(t)^2+J(t)^{q+1}\right),\\
       e&\le C p\left[(p/b)+(p/b)^q\right],\qquad
                    b\ge 2p d/|v| .
 \end{aligned}}                                                     \tag{1}
$$
$|v|=\int v$，其在此支撑和单位中有共同上盖，见 09 端[三点能量 (1)][energy]。特别若 $p\downarrow0$ 而 $e\ge c>0$，则
$$
             b\le C_c p^{1+1/q},\qquad
             d\le C_c |v|\,p^{1/q}.                                \tag{2}
$$
$1+1/q>4/3$。因此 [01 的两站反测 (11)][filter]不能直接在这样的有界几何和单位下实现。尚未排除两枚配分根和第一枚磁根一起靠近。在支撑尺度不定时先把整窗和两套单位一起换到此处，再使用 (1)。

## 清洁外壁

在原格取单位长度 $n$ 格，$v$ 按磁定标 $g_n^{-1}$ 放回。记原格磁荷除以 $M$ 后为 $J_{\rm lat}$，热荷取负再除以 $M$ 为 $T_{\rm lat}$。对任意固定 $0<t<1$，充分细原格在整段上均在首根前，
$$
       g_n J_{\rm lat}(t)\to J(t),\qquad
       T_{\rm lat}(t)/\lambda_n\to T(t),\qquad
       \lambda_n\asymp P(1,n)^{-1}.
$$
先固定充分大的 $L$，$R=\lfloor nL\rfloor$。若 $g_R J_{\rm lat}(t)\le c_*$，取半径 $R$ 的整壁作为[清洁环 (2)][barrier]的 $P$（与双臂函数 $P(1,n)$ 分开）。实部减一的上确界至多 $C g_R^2 J_{\rm lat}(t)^2$。对远处任一键，先给整壁后内外独立，故这份壁上读数有与原来归一余弦相同的热荷。按[热秩一 (2)][rank]，
$$
         |T_{\rm lat}(t)|\le
                 C g_R^2 J_{\rm lat}(t)^2/P(1,R).
$$
$P$ 准乘及[热下幂 (1)][power]给
$$
          \frac{|T_{\rm lat}(t)|}{\lambda_n}
              \le C L^{1-\gamma}(g_n J_{\rm lat}(t))^2 .
$$
取 $L=C_0\max(1,J(t)^{1/\alpha})$，其中 $\alpha>1/2$ 是磁滑动下幂，$C_0$ 一致足够大。这样在固定 $t$ 后所有充分细格满足清环前提。传到切线得 (1) 第一行，取 $q=1+(1-\gamma)/\alpha$，可先减小 $\gamma>0$。此步未在原格把 $t$ 同步送到一。

## 两条正测度

由[热磁商](pick.md)和[磁标权 (1)][weight]，奇 Pick 表示给
$$
       \frac{J(t)}{t}=\frac{2p}{1-t^2}
                 +\int_{[0,1-d]}\frac{d\eta(x)}{1-t^2 x},\qquad
       \frac{U(t)}{t}=\int_{[0,1-b]}\frac{d\nu(x)}{1-t^2 x}.
$$
两测度非负，总质量分别是 $|v|-2p$ 与 $\Lambda_X(X(v)^2)/(2|v|)$，允许原点原子。第二式也可从上半面表示将相反极点配对得到，$0$ 与 $1$ 均无极点，首个可能极点是 $y_H$。记第一式的积分项为 $A(t)$。由 $J(y_H)=0$，
$$
          A(y_H)=2p(1-b)/b,\qquad
                   A(y_H)\le(|v|-2p)(1-b)/(d-b).
$$
故 $b\ge 2p d/|v|$。若 $b\le1/2$，取 $t=\sqrt{1-b}$。则 $J(t)/t\le4p/b$，且 $U(1)\le2U(t)/t$，后一式因 $1-t^2x\le2(1-x)$ 于第二份支撑。结合第一行及 $e=p U(1)$ 得 (1) 第二行。$b>1/2$ 时改取 $t=1/\sqrt2$，仍有 $J(t)/t\le C p/b$ 和 $U(1)\le2U(t)/t$。

同理在 $0<s\le1/2$ 任取，
$$
         e\le C p(1+s/b)
                 \left[J(\sqrt{1-s})+J(\sqrt{1-s})^q\right].       \tag{3}
$$
因此可择清环半径与内谱距分别优化。另有下盖 $e\ge p\,\nu([0,1-b])$。单取 (3) 并不能在无根隙时把 $e$ 由 $p$ 一致压至零。

[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[rank]: ../../20261211-tangent-uniqueness/thermal/rank.md
[heat]: ../../20261211-tangent-uniqueness/thermal/charge.md
[power]: ../../20261211-tangent-uniqueness/thermal/wedge.md
[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[energy]: ../../20261211-ising-c4-09/limit.md
[filter]: ../../20261211-c4-01-dilation-order/walk/filter.md
[weight]: ../../20261211-c4-01-dilation-order/gauge/tail.md
