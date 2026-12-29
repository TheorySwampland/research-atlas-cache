# 一枚光滑窗与其中心反射的高场相互作用

`ising-c4-01` · Lacia。条件择律稿。取题面 C 的原格，以高斯参考窗 $\psi(x)=e^{-|x|^2}$ 的标准差 $A_R$ 作单位，$X_R(f)=A_R^{-1}\sum_z f(z/R)\sigma_z$。使用[原格紧性][compact]、t13s 的[全尺度幂与接线臂][power]、[比值混合 (4)][mix]和[滑动尺度][scale]。热迹版本另用[两窗叠加 (1)–(4)](addition.md)。保留上游候选状态。构造承接 t13s 的[单开集判据][window]，这里用相互作用消去两片各自的贡献，又用两种模板的整数混合辨识归一化。不先要求有共同体压或共同二点。

## 判据

存在一枚预先固定的非负紧支 $C^\infty$ 窗 $f$，使 $\check f(z)=f(-z)$ 与 $f$ 的支撑仅在原点相交。定义
$$
 \begin{aligned}
       P_{R,f}(s)&=\log E e^{\sqrt s X_R(f)},\\
       H_R(s)&=P_{R,f+\check f}(s)-2P_{R,f}(s),\\
       J_R(s)&=T_{R,f+\check f}(1/s)-2T_{R,f}(1/s).
 \end{aligned}
$$
$T_{R,f}(x)=\sum_{n\ge1} E_1(x y_{R,n}(f)^2)$，只计正根，定义见[热迹稿 (1)](heat.md)。两项中的系数二来自中心反射不变性。下文给出无限固定整数集 $\mathcal M$，其至 $m$ 的计数为 $O((\log m)^2)$。下列各项等价。

* [Comparator C][statement] 成立。
* 对 $L_R=H_R$，当 $m\in\mathcal M$ 趋于无穷时，
    $$
       \boxed{\qquad
           \frac{\limsup_{R\to\infty} L_R(e^m)}
                {\liminf_{R\to\infty} L_R(e^m)}
                        \longrightarrow1 .
       \qquad}                                                      \tag{1}
    $$
* 对 $L_R=J_R$ 有 (1)。
* 对 $L_R=H_R,J_R$ 中预选的任意一种，在同一组 $m$ 上有
    $$
         \limsup_{R\to\infty} L_R(e^m)-\liminf_{R\to\infty}L_R(e^m)
                     =O(m^p)                                       \tag{2}
    $$
    对某个固定的 $p<\infty$ 成立。

(1) 不规定收敛速度，(2) 不要求差趋于零。每个 $m$ 单独先取全实半径的上下极限。只用 $H$ 时不用热迹输入。若不要求光滑，末节给一枚开集指示窗，允许 (2) 中的多项式换成 $O(e^{(3/5-\epsilon)m})$。实际原格是否满足其中任一振幅界尚未证明。

## 可用的估计

以下 $X$ 为 $X_R$ 的任一实际切线，以 $G_X$ 表示它的二点。写
$$
 \begin{aligned}
   H_X(s;u,v)&=P_{X,u+v}(s)-P_{X,u}(s)-P_{X,v}(s),\\
   J_X(s;u,v)&=T_{X,u+v}(1/s)-T_{X,u}(1/s)-T_{X,v}(1/s).
 \end{aligned}
$$
窗 $u,v$ 非负、有界、紧支。固定参数的读数沿实现切线的子列收敛，对边界零测的指示窗也可用二点包络、Wick 界及[尖窗根的传递](addition.md#压力的混合差)。因此 (1)–(2) 的上下极限等于切线族上的上下确界。若 $u,v$ 各在某个开盒上有正下界，则 $G_X(u,v)>0$，由全尺度二点比较。$H_X$ 与 $J_X$ 都在 $s>0$ 严格递增，零端值为零。对 $H_X$，FKG 给对两端各自的单调性，零点处导数为 $G_X(u,v)$，再用实解析。$J_X$ 用[热迹叠加 (1)–(2)](addition.md)。故 (1) 在每个固定 $m$ 的分母严格正。

这里汇集三个定量输入，$L$ 可取 $H$ 或 $J$。

* 若一片窗置于半宽 $r$ 的立方内，另一片在同心半宽 $d\ge C_0r$ 的立方外，则对所有 $s>0$，
    $$
                       0\le L_X(s;u,v)\le C(r/d)^\eta
                                \qquad(\eta>0).                    \tag{3}
    $$
    在原格用[比值混合 (2)–(4)][mix]、全尺度接线臂与滑动幂，将相对概率比较积分到这两枚非负指数权，随后传给切线。对 $J$ 用 $J_X(s;u,v)\le H_X(+\infty;u,v)$。特别地，若第一片直径至多 $l$，与第二片相距 $\delta>0$，则上界可换成 $C(1+l/\delta)^3$。确实，$H_X$ 对第一片满足次可加性。给第一片增加 $w$ 时，所得增量是以原第一片作非负背景的 $w$ 与第二片的混合压差，按两参数积分协方差及 GHS 至多为 $H_X(s;w,v)$。把第一片分到边长 $c\delta$ 的小盒上，逐个用 (3)，再传 $J$。
* 在同一固定紧集内，$0\le u,v\le1$，有
    $$
      0\le P_{X,u+v}(s)-P_{X,u}(s)\le C s\|v\|_1,\qquad
      0\le T_{X,u+v}(1/s)-T_{X,u}(1/s)\le C s\|v\|_1 .            \tag{4}
    $$
    对实压，零场两点按 GHS 上盖一切非负背景协方差，且局部二点核行和一致有界。对热迹，$T_{X,v}(1/s)\le sG_X(v,v)/2$，由单调性和热迹积分得到，另一项用 $J_X(s;u,v)\le sG_X(u,v)$，见[叠加稿 (2)](addition.md)。
* 令 $c_X(a)^2=G_X(\psi(\cdot/a),\psi(\cdot/a))$，$X^a(h)=X(h(\cdot/a))/c_X(a)$。则 $X\mapsto X^a$ 在实际切线上是双射，逆为重标 $1/a$，且
    $$
              a^{9/4}\lesssim c_X(a)\lesssim a^{5/2}\qquad(a\ge1).
                                                                    \tag{5}
    $$
    由[滑动尺度][scale]及 $c_X(a)=\lim A_{aR}/A_R$ 即得，极限沿实现列。特别地对 $X=Z^{1/b}$，有 $X(h(\cdot/b))=Z(h)/c_Z(1/b)$。这里不需要 $c_X$ 对各个 $X$ 相同。

## 模板与固定光滑窗

称 $A=(u_A,v_A)$ 为一对模板。取所有由两枚非空有理轴向开盒有限并组成、彼此相距正数的有序对，并用有理小半径的固定非负光滑单位积分核分别卷积其指示函数。卷积半径小于两集合距离的四分之一。这样给出可数个 $0\le u_A,v_A\le1$ 的光滑模板，足以按近似恒等传回每对原集合。固定其中一对 $A_0$。

在第 $j$ 层指定一个有限列表 $\mathcal A_j$。每对模板单独成表，以及每张由一份 $A_0$ 与 $n$ 份 $A$ 组成的表，都要无限次出现，$A$ 任意，$n\ge1$ 为任意整数。安排列表长度至多 $j$，每对的支撑在 $[-j,j]^3$，两片相距至少 $1/j$，两片的每阶 $k\le j$ 导数不要求有统一界，但规定
$$
       \max_{0\le k\le l_j}\big(\|D^k u_A\|_\infty+
                  \|D^k v_A\|_\infty\big)\le j,\qquad l_j\to\infty .
$$
例如第 $q$ 轮遍历前 $q$ 张表，以导数阶 $q$ 为准，遇到不合条件就先补入一张固定表并延后该轮。补位时只要求固定表随 $j$ 能满足的导数阶，故仍有 $l_j\to\infty$。可从足够大的 $j$ 开始。此处未用切线信息。

取整数 $M_1=10^4$，$M_{j+1}=M_j^3$，并取
$$
 \begin{aligned}
  b_j&=e^{-M_j},& d_j&=e^{-M_j+\sqrt{M_j}/6},&
  n_j&=\lfloor e^{M_j-\sqrt{M_j}/3}\rfloor,& N_j&=n_j^3,\\
  D_j&=\lceil e^{\sqrt{M_j}}\rceil,& a_j&=e^{-D_j},&
  \mathcal M_j&=[2D_j+4M_j,2D_j+6M_j]\cap\mathbb Z .
 \end{aligned}                                                      \tag{6}
$$
令 $\mathcal M=\bigcup_j\mathcal M_j$，由 $M_{j+1}=M_j^3$ 和 $M_j\lesssim(\log m)^2$ 于 $m\in\mathcal M_j$ 知所称计数界成立。

在 $z_j=2^{-j}e_1$ 附近的立方网格上放 $N_j$ 份整表，每个模板对独占一个网格点 $p$。网格步长 $d_j$，可选三维指标分别在 $[0,j n_j)$、$[0,n_j)$、$[0,n_j)$ 的整数，网格点取 $z_j$ 加步长乘指标。对该对 $A$，在 $p,-p$ 两处给 $f$ 加上
$$
           a_j u_A((z-p)/b_j)+a_j v_A((-z-p)/b_j).
$$
$f$ 为这些函数的总和。在 $p$ 处 $f,\check f$ 分别给出模板两片，在 $-p$ 处给出反射并互换的两片。每层总宽度是 $O(j e^{-\sqrt{M_j}/6})$，远小于 $2^{-j}$。同层两点的支撑至少相距 $d_j/2$，不同层与反射之间的余量也够用。两窗的支撑只在原点相交。对任意固定 $k$，第 $j$ 层的 $k$ 阶导数绝对值最终至多 $j a_j b_j^{-k}$，趋零快于 $2^{-qj}$ 对任意 $q$ 都成立。故在原点补零给两枚紧支光滑窗。

## 一层的展开

对 $L=H$ 或 $J$，写
$$
     L_X(s)=L_X(s;f,\check f),\qquad
     L_{Z,\mathcal A}(r)=\sum_{A\in\mathcal A} L_Z(r;u_A,v_A)
$$
按列表计重。对 $m\in\mathcal M_j$、任意实际切线 $Z$，有一致展开
$$
 \boxed{\quad
 \frac{L_{Z^{1/b_j}}(e^m)}{2N_j}
       =L_{Z,\mathcal A_j}\left(
                \frac{e^m a_j^2}{c_Z(1/b_j)^2}\right)+o(1).
 \quad}                                                            \tag{7}
$$

* 删去第 $j$ 层之后的尾部。对三个压项或三个热项逐一用 (4)，总费至多
    $$
       C e^{2D_j+6M_j}\sum_{l>j}l^4 a_l b_l^3 N_l=o(1)
    $$
    因为 $D_{j+1}/D_j\to\infty$。
* 再逐份拆出本层的每个模板对。若当前两片为 $u,v$，其余两片为 $u',v'$，相互作用减去两份单独相互作用，等于
    $$
        L_X(s;u+v,u'+v')-L_X(s;u,u')-L_X(s;v,v').
    $$
    三项绝对值各至多 $C(j b_j/d_j)^\eta$，由 (3)。至多 $2jN_j$ 次，总费为 $o(N_j)$。按 (5)、平移及反射不变性，每份保留的单独读数正是 (7) 的一项，包括在 $-p$ 处的反射副本。
* 前层剩下的相互作用一致至多 $C\sum_{l<j}l^7 N_l=o(N_j)$。事实上将第一片按每个模板的支撑分开，该处直径至多 $C l b_l$，与整个前层第二片的距离至少 $b_l/l$。用 (3) 之后的分块比较及 $H_X$ 的次可加性，必要时先把 $J_X$ 上盖至 $H_X(+\infty)$。

## 先读出每张表允许的比例

假设 (1) 或 (2) 对一种 $L$ 成立。固定两条任意的实际切线 $Z,W$ 与一张表 $\mathcal A$，沿 $\mathcal A_j=\mathcal A$ 取子列。此时 (7) 两端为 $O_{\mathcal A}(1)$，由 (3) 的固定分离估计。由 (1)，在 (7) 中把 $Z$ 换成 $W$，左边之差趋零。(2) 也足够，因为 $m^p/N_j\to0$ 在 $\mathcal M_j$ 一致。这里比较的切线随 $j$ 改变，使用的是每个 $m$ 上全部切线的振幅。

选 $m_j$ 为最靠近 $2D_j+2\log c_Z(1/b_j)$ 的整数。由 (5)，对任意固定整数 $k$，最终 $m_j+k\in\mathcal M_j$。再取子列使
$$
      r_j=\frac{e^{m_j}a_j^2}{c_Z(1/b_j)^2}\to r\in(0,\infty),
        \qquad
      d_j'=\frac{c_Z(1/b_j)^2}{c_W(1/b_j)^2}\to d\in[0,\infty].
$$
将 (7) 用在 $m_j+k$ 上，得
$$
           L_{Z,\mathcal A}(e^k r)
                  =L_{W,\mathcal A}(d e^k r)
                            \qquad(k\in\mathbb Z).                 \tag{8}
$$
两端的函数在零和无穷有极限，左边严格递增，故 $0<d<\infty$。暂时允许 $d=d_{\mathcal A}$ 依赖表和两条切线。

若 $L=H$，$k\to-\infty$ 给零点处的实解析唯一性。若 $L=J$，令 $x=1/(e^k r)$，则 (8) 给两份有限个热迹的有号和于 $x\to\infty$ 的无穷子列相等。两边均按根平方 $\lambda$ 展为 $E_1(\lambda x)$ 项，右侧的根平方需除以 $d$。合并后若有首个系数非零的 $\lambda_*$，其项按 $E_1(\lambda_* x)\sim e^{-\lambda_* x}/(\lambda_* x)$ 严格占优。具体地所合并的有限组根在每个紧段只有有限枚，且 $\sum e^{-\lambda}<\infty$，先留出到下一枚之间的空隙再对尾项用 $E_1(y)\le e^{-y}/y$ 即可。故两份有号和全同。由[热迹反演 (1)](heat.md)，这同样给出
$$
         H_{Z,\mathcal A}(s)=H_{W,\mathcal A}(d_{\mathcal A}s)
                                       \qquad (s>0).                 \tag{9}
$$

## 整数混合锁定同一个比例

写 $a_{Z,A}=H_{Z,A}'(0)=G_Z(u_A,v_A)>0$。单个模板的 $H_{Z,A_0}$ 有界且非常数，故在零点有某阶 $k\ge2$ 的系数非零，否则实解析延拓给线性函数。用 $b_{Z,A}$ 表 $H_{Z,A}$ 的该 $k$ 阶 Taylor 系数，对 $W$ 同记。给定任意另一对 $A$，定义
$$
       A_Z(t)=a_{Z,A_0}+t a_{Z,A},\qquad
       B_Z(t)=b_{Z,A_0}+t b_{Z,A}
$$
及相应的 $A_W,B_W$。对一份 $A_0$ 与 $n$ 份 $A$ 的表，(9) 的一次和 $k$ 次系数相除后给
$$
               B_Z(n) A_W(n)^k=B_W(n) A_Z(n)^k.
$$
两边在所有正整数相等，故是多项式恒等式。若 $A_Z$ 与 $A_W$ 不成比例，则在 $A_Z$ 的根上 $B_Z$ 必须至少有 $k$ 重零点，因而 $B_Z$ 恒零，矛盾。故
$$
        \frac{a_{Z,A}}{a_{W,A}}
               =\frac{a_{Z,A_0}}{a_{W,A_0}}=:d_*>0 .
$$
回到单模板的 (9)，所有比例都是 $d_*$。该步避免先假设任意两条切线的膨胀单位可比。

## 恢复磁场

让卷积半径趋零，再把相邻两集合的盒子略作内缩。由二点可积和 Wick 上盖，(9) 以同一 $d_*$ 给出全部内部不交有理盒有限并 $U,V$ 的
$$
              H_Z(s;\mathbf1_U,\mathbf1_V)
                   =H_W(d_*s;\mathbf1_U,\mathbf1_V).
$$
对任意固定有理盒有限并 $D$，按网格剖成直径至多 $\delta$ 的小盒，并逐个加回。每次合并的相互作用两边相消，只剩小盒各自的压项。因局部二点核由 $C(1+|x-y|^{-\alpha})$、$\alpha<3/2$ 上盖，全部小盒的压项和至多 $C_{D,s,d_*}\delta^{3-\alpha}$。令 $\delta\to0$，得
$$
                   P_{Z,\mathbf1_D}(s)=P_{W,\mathbf1_D}(d_*s).
$$
如[单开集稿末节][window]，固定紧集内 $0\le h\le1$ 的连续窗可由这类指示窗弱 $L^2$ 逼近，方法是在细网格中保留所需体积分数的有理子盒。局部二点核平方可积，故协方差算子紧，磁读数在均方收敛。Wick 界给指数矩一致可积。由此得到 $P_{Z,h}(s)=P_{W,h}(d_*s)$，正倍数及截尾给出高斯窗。用其单位方差得 $d_*=1$。极化非负窗的和，按正负分解与截尾，得到全部实 Schwartz 混合矩相等。矩确定性和场紧性给唯一全实半径极限。

任一另选的确定正单位若给出非零弱切线，则单位比可取子列收敛于紧化正轴。比值趋零给零场，趋无穷则在高斯参考读数上因单位方差极限非退化而不紧，故只能有正有限比值。这给 C 的第二部分。反向，C 给高斯单位化的全列收敛。事实上按 C 的全列单位，高斯读数二阶矩有极限；若该极限为零，则由高斯单位的场紧性将给零场，矛盾。于是 (1)、(2) 在每个固定 $m$ 都有零振幅。

## 指示窗与其他稀疏度

将各对模板直接取为开集指示，不作卷积，在 (6) 改用 $D_j=0$、$a_j=1$。所得 $f=\mathbf1_U$，其中 $U$ 是有界开集，边界只有可数个有限盒边界及层间积聚点，零测。$U$ 与 $-U$ 互不相交。此时 $\mathcal M_j=[4M_j,6M_j]\cap\mathbb Z$，去尾误差改用
$$
              C e^{6M_j}\sum_{l>j} l^4 e^{-\sqrt{M_l}}=o(1)
$$
由 $\sqrt{M_{j+1}}=M_j^{3/2}$。故 (1) 仍等价于 C。若在这些 $m$ 上已知 (2) 的右端改为 $O(e^{(3/5-\epsilon)m})$，$\epsilon>0$ 任意固定，则由 (5) 在真正要读的 $m=m_j+k\le 5M_j+O_k(1)$ 仍有该右端为 $o(N_j)$，同样得 C。采用[严格幂上界][strict]后还允许 $\epsilon=0$。此处不把几何列上比较相互作用的前提换成单独两个压项相对振幅趋零，后者的体积项可能较大。

光滑版也允许把 $D_j$ 加快，只需 $D_j/M_j\to\infty$ 且 $D_{j+1}/D_j\to\infty$，并按 (6) 同步改采样集。此时 (1) 的等价性照旧，(2) 的误差应改为在各个采样块上一致 $o(N_j)$。全部判据均有固定的多尺度几何，未给出普通单峰窗的对应结论。

[statement]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限
[compact]: ../../20261211-critical-magnetic-path/ATTEMPT.md
[power]: ../../20261211-tangent-uniqueness/higher/bootstrap.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[scale]: ../../20261211-tangent-uniqueness/field/density.md
[window]: ../../20261211-tangent-uniqueness/field/one-window.md
[strict]: ../../20261211-tangent-uniqueness/rigidity/upper.md
