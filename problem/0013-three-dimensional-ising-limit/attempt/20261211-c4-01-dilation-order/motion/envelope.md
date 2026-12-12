# 膨胀最优比的相邻两次检验

Lacia，ising-01。候选。用本端[全排名比较 (1)][count]、[方差余量 (7)][variance]、[固定点出口 (1)][exit]与[首根恢复][recover]。其中出口调用 07 端局部长度与共轭等工作稿。上游保留原核验状态。不用 07 端游走测度的强版。本文没有证明下文的亏量能任意小。

## 结论及原格版本

以 $\mathcal K$ 表按同一正探针标准差定标的实际磁切线紧集，$S_h X=X(e^h\,\cdot)$，$\sigma_h X$ 为重新定标后的像。令 $g_X(r)$ 为分离二点核平方根。$f$ 遍取三维非负非零光滑紧支窗，$j\ge1$，$\lambda_j$ 表第 $j$ 个正 Lee–Yang 根的倒数。设
$$
 \begin{aligned}
   m_X(h)&=m(S_hX,X)=\sup_{f,j}\frac{\lambda_{j,S_h X}(f)}{\lambda_{j,X}(f)},
       & Q(h)&=\sup_{X\in\mathcal K}m_X(h),\\
   B(h)&=\max_{X\in\mathcal K} g_X(e^h)/g_X(1),
       & d&=-\lim_{t\to+\infty}t^{-1}\log B(t),\\
   w(h)&=\log Q(h)+d h, & h&\in\mathbb R.
 \end{aligned}                                                   \tag{1}
$$
则 $d$ 存在，$1/2<d<3/4$，$w\ge0$ 在任意紧区间有界且下半连续。若 Comparator C 成立，则 $w\equiv0$。若 C 失败，则
$$
       \boxed{\quad
        \exists c,\eta>0\quad \forall s,t\in\mathbb R,\qquad
        |s-t|\le\eta\ \Longrightarrow\ w(s)+w(t)\ge c|s-t| .
       \quad}                                                    \tag{2}
$$
因而证明 C 足以找到任意两列实数，$0<|s_i-t_i|\to0$ 且 $w(s_i)+w(t_i)=o(|s_i-t_i|)$。也可用任意一列长度 $0<r_i\le1$ 的区间 $I_i$ 使 $\int_{I_i} w(h)\,dh=o(r_i^2)$。区间可以趋于无穷远。确实对长度 $r\le\eta$ 的区间，分半后逐点相配，(2) 给积分至少 $cr^2/4$。更长时先分成有界数目的等长短段。特别地，反例下每个单位长度区间中 $w\le\epsilon$ 的集合长度至多 $C\epsilon$，由分段及 (2) 给各段内直径上盖即可。

(1) 可以直接在原格读出。令 $g(R)=\sqrt{G(0,\lfloor R\rfloor e_1)}$，$\lambda_{j,R}(f)$ 在未重取单位的格窗 $R^{-3}\sum_x f(x/R)\sigma_x$ 上取。则
$$
   B(h)=\limsup_{R\to\infty}\frac{g(e^hR)}{g(R)},\qquad
   Q(h)=\sup_{f,j}\limsup_{R\to\infty}
                    \frac{\lambda_{j,e^hR}(f)}{\lambda_{j,R}(f)} .    \tag{3}
$$
每个 $h$ 先固定，每个窗和排名也都先固定。不能把上确界移到格上极限的内部。证明由[格距衔接][mesh]、[分离点传递][point]和整函数根的连续性，任意实半径列取到的共同极限分别读作 (1) 的两比，反之每条切线都可实现。原格光滑窗在充分晚时非空。允许同时用格胞权。

## 速率与最优平均

令 $b(X,t)=\log(g_X(e^t)/g_X(1))$。这是连续加性余循环，满足 $b(X,t+s)=b(X,t)+b(\sigma_t X,s)$。故 $\log B$ 次可加，且由[滑动幂][power]对实时间局部有界。长时斜率存在，$d$ 位于该稿的闭指数区间。由[全排名比较][count]以及 $\sigma_r X$ 仍在 $\mathcal K$，有 $Q(t)\asymp B(t)$，常数与 $t$ 无关。各个固定窗及排名的比连续，故 $\log Q$、$\log m_X$ 下半连续，后一项可同时看作 $X,h$ 的函数。

存在连续伸缩流的不变概率 $\pi$ 使对所有实 $h$，
$$
                   \int b(X,h)\,d\pi(X)=-dh .                    \tag{4}
$$
取 $T_i\to\infty$ 及 $X_i$ 满足 $b(X_i,T_i)=\log B(T_i)$，沿 $[0,T_i]$ 的轨道时间平均取弱极限。每个固定 $h$ 的平均取值由
$$
  \int_0^{T_i} b(\sigma_t X_i,h)\,dt
       =\int_{T_i}^{T_i+h} b(X_i,t)\,dt-\int_0^h b(X_i,t)\,dt
       =h\log B(T_i)+O_h(1)
$$
得到。任何连续正场单位读数 $A(X)$ 若满足 $A(cX)=c A(X)$，则 $\log(A(S_hX)/A(X))$ 与 $b(X,h)$ 相差连续函数 $\log(A/g_X(1))$ 的一步差，亦有 (4)。对正窗标准差，由[全排名平方和 (7)][real]，$\sqrt{V_{S_hX}(f)/V_X(f)}\le m_X(h)$，其中 $V_X(f)=E X(f)^2$。这已给所有实 $h$ 上 $w(h)\ge0$，包括负时间。

## 统一的方差代价

对每条切线，设
$$
       D_X(h)=m_X(h)m_X(-h),\qquad
       a_X(h)=\min\{1,\log D_X(h)\}.
$$
因窗 $f\mapsto f_{e^t}$ 的保质量伸缩是双射，$m_X(h)$ 在 $\sigma_t$ 轨道上恒定，$m_X(-h)=m(X,S_h X)$。故 $D_X\ge1$，$a_X$ 偶且次可加。由根恢复，$a_X(h)=0$ 等价于 $\sigma_h X=X$。

固定一枚正窗 $f$，写 $P_Z(f)=[t^3]J_Z(tf)$。以 $A=S_hX/m_X(h),\ Y=X$ 适用[短距传递 (1)–(4)][transfer]。若 $Z\in\mathcal K$ 是 $X$ 的任意负时间聚点，则两场用同一单位的对应短距极限为 $S_h Z/m_X(h)$ 和 $Z$，必要时共同乘一固定正常数。具体可按 $X$ 在小尺度的同一参考探针标准差除两场。因 $h$ 预先固定，场单位相对有界。对这对极限用[方差余量 (7)][variance]，得
$$
   1-\frac{V_{S_hZ}(f)}{m_X(h)^2 V_Z(f)}
        \ \ge\ \frac{2P_Z(f)}{V_Z(f)\int f}
                         \tanh\!\left(\frac{\log D_X(h)}4\right).
$$
$D_X(h)=1$ 时该式也成立。右边前因子有只依赖 $f$ 和模型的共同正下界，由[三点能量比较][energy]与切线紧性，亦可直接用单位盒质量下界和方差上盖。故
$$
 \boxed{\qquad
    \log m_X(h)-\log\sqrt{V_{S_hZ}(f)/V_Z(f)}
                      \ \ge\ c_f a_X(h)>0\quad
                      \text{若 }\sigma_hX\ne X .
 \qquad}                                                         \tag{5}
$$
在 $\sigma_hX=X$ 时保留首个弱不等号。这里只用 $1-e^{-2u}\le2u$。同一枚窗可通用于任意 $X,h,Z$，包括 $|h|$ 很大时。没有把短距极限上的最优常数误作 $m_X(h)$。

## 检出小时间的进动

对任意 $X\notin\mathcal F$，其中 $\mathcal F$ 是全流不动点集，存在一枚邻域 $O\ni X$、$c,\eta>0$ 使
$$
             a_Y(t)\ge c|t|\qquad (Y\in O,\ |t|\le\eta).         \tag{6}
$$
由[首根恢复][recover]，有两个正窗 $f_1,f_2$ 的首根倒数比的对数 $U$ 在 $X$ 的全轨道不恒定。沿轨道 $U$ 连续可微，且导数随切线和时间连续。事实上只对两枚固定的光滑窗作保质量伸缩求导，特征函数的导数为乘入一次导窗后的有界指数期望，局部一致矩界允取极限，再用[正根单纯性][phase]和隐函数定理。若非零导数出现在时间 $t_0$，就把两窗预先伸缩 $e^{t_0}$ 倍。于是在某邻域和某小时间段上导数同号、绝对值有正下界。由 $|U(\sigma_tY)-U(Y)|\le\log D_Y(t)$ 即得 (6)。此步不需要对所有窗或排名取统一导数上界。

## 两种最优概率

若 (4) 所取的概率的支撑含非固定点，则 $\pi$ 几乎处处 $X$ 可以取 $Z=X$ 于 (5)。这只要对 $\sigma_{-1}$ 用 Poincaré 回返和紧度量空间的可数基。由 (4) 的标准差版本，
$$
       w(h)\ge c_f\int a_X(h)\,d\pi(X).
$$
于是对 $|s-t|$ 足够小的任意实 $s,t$，
$$
       w(s)+w(t)\ge c_f\int a_X(s-t)\,d\pi(X)\ge c'|s-t|
$$
由 (6) 在一个 $\pi$ 正测邻域内积分即可。此分支不用 07 端输入。若 $w$ 在任一时刻为零，则该步长固定 $\pi$ 支撑内全部切线，由 $a_X$ 下半连续。因此此分支中 $w$ 的零集限在同一个真闭子群内。

若 $\pi$ 集中在 $\mathcal F$，对其中每枚 $P$ 写 $S_hP=e^{-\Delta(P)h}P$，指数存在由连续换元。每枚均有 $\Delta(P)\ge d$，因为 $B(t)\ge e^{-\Delta(P)t}$。由 (4) 至少有一枚 $P$ 满足 $\Delta(P)=d$。若 C 失败，由[出口 (1)][exit]取 $X\ne P$，$\sigma_{-t}X\to P$ 当 $t\to+\infty$。在 (5) 代入 $Z=P$ 得
$$
         w(h)\ge\log m_X(h)+d h\ge c_f a_X(h).
$$
这条 $X$ 没有任何非零周期。由 (6) 以及 $a_X$ 的下半连续性，在任意有界时间段都有 $a_X(h)\ge c\min(|h|,1)$。在 $|h|\to\infty$ 时，取一枚将 $X,P$ 分开的首根比对数 $U$，则
$$
        \log D_X(h)\ge |U(\sigma_{-|h|}X)-U(X)|
                       \longrightarrow |U(P)-U(X)|>0 .
$$
因此有全实时间的 $w(h)\ge c\min(|h|,1)$，给出 (2)。这个证明只需**一条**从 $P$ 出发的轨道。对任意有负时间极限 $P$ 的非定常 $X$，无论 $P$ 是否达到 $d$，同法得到
$$
       \boxed{\quad \log m_X(h)+\Delta(P)h
                    \ge c_X\min(|h|,1)\quad(h\in\mathbb R).\quad}  \tag{7}
$$
最后若 C 成立，归一切线唯一且全流不动，(1) 直接给 $w\equiv0$。

## 回返严格改进所需的补充

* 若能对每个负时间回返的非固定 $X$ 找到某个 $h$，在 $\sigma_h X\ne X$ 时证明全排名上确界换最优单位后在共同短距极限上**一致**小于一，则这类 $X$ 不存在，因为它自己的回返已实现该对。于是所有不变概率都集中于 $\mathcal F$。这个条件只用在任一优化概率的非固定部分也够。若只用 $h=\log2,\log3$，其中至少一个不是周期。
* 此时排除纯游走还须一个额外输入。例如只要 $\liminf_{h\to+\infty} w(h)=0$ 就够。更局部地，只需存在一枚 $P\in\mathcal F$，对所有负端趋 $P$ 的非定常 $X$，有某个非零实数列 $h_i$ 满足 $\log m_X(h_i)+\Delta(P)h_i=o(\min(|h_i|,1))$。这是 (7) 的直接逆否。倍率、方向和序列均可依 $X$；不要求同一 $P$ 以外的出轨有此性质。若已由其它方法得到这样一枚 $P$，回返分支本身也不必再处理。
* 单有[同窗三次比][cubic]的一致严格性，目前可排除[弥散首根][diffuse]极值。若另证所考察的每个回返非固定 $X$ 有一枚非周期 $h$ 满足 $m_X(h)=\sup_f\sqrt{P_{S_hX}(f)/P_X(f)}$，则同窗三次比的严格性已给第一项。这里的等号不来自固定排名传递，仍待证。其下盖由[反复替换 (1)、(3)][cascade]得到。

[count]: ../rank/count.md
[variance]: ../audit/transfer.md
[exit]: ../terminal/exit.md
[recover]: ../../20261211-tangent-uniqueness/field/first-zero.md
[mesh]: ../../20261211-tangent-uniqueness/transport/mesh.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[real]: ../rank/real.md
[transfer]: ../rank/transfer.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md
[energy]: ../../20261211-ising-c4-09/limit.md
[cubic]: ../rank/cubic.md
[diffuse]: ../terminal/diffuse.md
[cascade]: ../../20261211-ising-c4-09/cascade.md
