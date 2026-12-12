# 互离磁根的通量与累积量

固定一条实际磁切线。使用 05 [链式公式 (1)–(2)][chain]、[单梯度 (1)–(2)][rank]、[两点核 (1)–(4)][kernel]、[贴面偶块 (1)、(5)][block]、[能量测度 (1)、(4)–(5)][measure]、07 [标记与分离散度 (1)–(5)][form]、[全平面尾][tail]、本端[联合梯度 (1)][domain]和[物理图范数 (1)](commute.md)的候选输入。$A,P_s,D,L_f$ 分别为真面物理能量、物理传递、梯度、位置加权能量，$L_1=A$。$H$ 是固定正磁参考，$M=M^H$，$k$ 为 05 两点核。内积右槽线性。全篇的互离均指**各支撑有正距**。

## 记号

$S$ 是有限指标集，各 $i\in S$ 的水平位置 $y_i$ 限于互离紧片。取 $B_i=A_{\ell_i}^{y_i}$，$w_i=\Gamma_\xi(B_i,H)$，$w_S=\prod_{i\in S} w_i$，$\ell_i>0$ 足够小。按[平方标定][measure]用 $d_2(\ell)\asymp\ell^{-3}$。对正高度紧支有界读数 $F$，记 $u=u_F=E[F\mid\xi]$。写
$$
 \begin{aligned}
      V_S^\ell(F)&=\kappa_\xi(F,(B_i)_{i\in S}),&
           C_S u&=\lim_{\ell\to0} V_S^\ell(F)/w_S,\\
      U_R^\ell&=\kappa_\xi((B_i)_{i\in R}),&
           K_R&=\lim_{\ell\to0} U_R^\ell/w_R\qquad(|R|\ge2).
 \end{aligned}                                                       \tag{1}
$$
$\kappa_\xi$ 为条件累积量，$C_\varnothing u=V_\varnothing^\ell(F)=u$，$U_{\{i\}}^\ell=u_{B_i}$。下标 $Sx$ 表添加位置 $x$。$C_xu=D_xu$，$C_{xy}u=c_u(x,y)$，$K_{xy}=k(x,y)$，$C_{xyz}u$ 是[四阶核 (5)](smooth.md)。位置顺序无关。$dM_S=\prod_{i\in S}M(dy_i)$，所有因子采用同一张记录。对有界非负位置权 $h_i$，写
$$
   \langle a,b\rangle_{S,h}
          =E_\pi\int h_S\bar a b\,dM_S,\qquad h_S=\prod_{i\in S} h_i(y_i).
$$
空指标的内积就是 $L^2(\pi)$ 内积。允许一个位置在其余片的固定正距外遍及无穷远，其余位置仍限在固定紧片。

$f$ 为实光滑紧支权或常数减去紧支权，支撑与 $S$ 的各片互离。定义
$$
 \begin{aligned}
     R_{f,S}(u)
       &=\sum_{\varnothing\ne R\subset S}
             \int f(x) K_{Rx}\, C_{(S\setminus R)x}u\, M(dx),\\
     T_{f,S}(u)&= C_S(L_f u)+2R_{f,S}(u).
 \end{aligned}                                                       \tag{2}
$$
空集时 $T_{f,\varnothing}=L_f$。下面给出 $C_S(L_fu)$ 的二次意义，不预设 $L_fu$ 在高阶物理算子域。普通预测及其多项式的 $C_S$ 取相容的链式版本。

## 三个恒等式

第一式在 $f$ 与 $S$ 互离时成立，
$$
 \boxed{\quad
   \langle C_S u,T_{f,S}(u)\rangle_{S,h}
         =E_\pi\int h_S f(x)|C_{Sx}u|^2\,dM_S M(dx) .
 \quad}                                                             \tag{3}
$$
第二式把整个 $A$ 分片。取不交的小邻域分别包住各片，$f_i$ 光滑实权支在相应邻域，$f_i=1$ 于该片附近，$f_0=1-\sum_i f_i$。$h_i$ 光滑紧支在该片上。则
$$
 \boxed{\begin{split}
    \langle C_S u,C_S(Au)\rangle_{S,h}
       ={}&\langle C_S u,C_S(L_{f_0}u)\rangle_{S,h}\\
          &+\sum_{i\in S}
           \langle T_{h_i,S\setminus i}(u), C_{S\setminus i}(L_{f_i}u)
                                                \rangle_{S\setminus i,h} .
 \end{split}}                                                       \tag{4}
$$
这里 $S\setminus i$ 表去掉 $i$。每个通量下标只保留与通量互离的磁根。$C_S(Au)$ 采用正高度代表，见 [07 标记稿 (1) 后][mark]。

第三式中 $f,g$ 均紧支、互离且与 $S$ 互离，
$$
 \boxed{\begin{split}
  \langle T_{f,S}(u),T_{g,S}(u)\rangle_{S,h}
      = E_\pi\int h_S f(x)g(y)
       \left[ |C_{Sxy}u|^2-2k(x,y)\overline{C_{Sx}u}\,C_{Sy}u\right]
                                                dM_S M(dx)M(dy).
 \end{split}}                                                       \tag{5}
$$
三式均可在两个输入间极化，(3)、(5) 也可由下文的双线性证明直接取两个输入。它们只用于互离根，不含碰撞位置的附加解释。

## 各份极限及测试

先核对 (1)。每枚根先投到自己的半盒侧顶壁，减去底面常数，按振幅除以 $w_i$ 后有确定上盖。各半盒可同时更换，因给定壁后的分隔在任一乘积矩中成立。对多于一槽的累积量，逐一对每根作协方差展开，剩下的有界读数均与这枚根有正距，故[相对单梯度 (2)][rank]给一致收敛和连续版本，同[三根稿 (5)](smooth.md)的第一步。这个论证在互离处只用固定阶的有限次乘积，不需任意阶的近对角上盖。一个位置 $x$ 趋向无穷远时，其余根均限紧片。先处理紧片上的根，所余是 $x$ 与固定有界区域的条件协方差除以 $w_x$。按 [07 闭型稿的全平面上盖][form]切两端振幅，仍有确定界。远根的读数本身可以先用其分离壳的有界代表，整个证明只在固定正宽度上用实际读数。

因此 $V_S^\ell/w_S$ 收敛到 $C_S u$，$D_x V_S^\ell/w_S$ 收敛到 $C_{Sx}u$，$D_x U_R^\ell/w_R$ 收敛到 $K_{Rx}$，后两式的 $x$ 与 $S$ 互离。确实对累积量中的条件矩求一次梯度，正是插入另一磁根再取极限。可以在各根的形式变量 $\theta_i^2=0$ 下验证。令
$$
   Z=\prod_{i\in S}(1+\theta_i B_i),\quad
   J=u_Z,\quad \mathcal U=\log J,\quad \mathcal V=u_{FZ}/J .
$$
$\mathcal U$ 的非空多线性系数为 $U_R^\ell$，$\mathcal V$ 的系数为 $V_R^\ell$。插入另一变量 $1+\theta_x B_x$ 并取其一次系数，即得到所述梯度。对普通预测的多项式 $v$，$C_S(v)$ 定义为同时将每个预测 $u_F$ 换成 $u_{FZ}/J$ 后取系数、除以 $w_S$ 并传极限。这也给出常规的高阶链式法则。

有限宽度的内积记为
$$
          (X,Y)^\ell_{S,h}
          = E_\pi\int h_S\bar X Y\prod_{i\in S}d_2(\ell_i)d^2 y_i .
$$
将 $X,Y$ 各除以 $w_S$ 后，内积中的测度改成 $dM^\ell_S$，即将每一 $M(dy_i)$ 换成 $d_2(\ell_i)w_i^2 d^2 y_i$。对上面这些互离核及其有限乘积，有限宽度和相应积分收敛，由[随机测度 (1)、(5)][measure]的联合弱收敛及高矩上盖。允许一个自由位置的对无穷尾用 [07 远尾稿][tail]的质量上盖。连续位置权先取，确定片限制可取边界零面积的片。使用 (1) 的任一固定正高度读数时，所有这些积分有限。

进一步给出弱导数的判定。若 $x$ 与 $S$ 互离，$q$ 支在 $x$ 片，$a$ 是有界预测多项式，取实测试，则
$$
 \begin{split}
 E\int h_S q(x) a\, C_{Sx}u\,dM_S M(dx)
      ={}& E\int h_S C_S u\,a L_q u_H\,dM_S\\
          &-E\int h_S q(x) C_S u
                \Big(D_xa+a\sum_{i\in S}c_H(x,y_i)\Big)dM_S M(dx).
 \end{split}                                                       \tag{6}
$$
确实先对 $V_S^\ell$ 的梯度使用[真面链式法则][chain]，测试乘 $a w_S$。对 $w_S$ 求导后留下每个根的一份 $c_H$。与 $L_q u_H$ 的配对可先截断该变量取极限，因 $V_S^\ell/w_S$ 有界、质量有一致高矩且 $L_q u_H$ 平方可积。公式对预测多项式也成立。第一个右项在 $C_S u$ 的二次范数下连续，因为
$$
                   E\int h_S |L_q u_H|^2\,dM_S<\infty .
$$
此式正是 [07 闭型稿 (4)][form] 的多个互离位置版本。各 $w_i^2$ 由只读小片的 $U_i^2$ 控制，$E\prod U_i^2\lesssim\prod \ell_i^3$ 由[质量 (5)][measure]证明中的相对表。把所有 $d_2(\ell_i)U_i^2$ 的积作 [05 偶块 (1)][block] 的外权，余同该稿的单片证明。第二项由质量高矩有相同连续性。故当一列预测多项式及其每一阶至 $|S|+1$ 的互离核都在相应二次空间收敛时，各阶极限由零阶唯一决定。测试的稠密性可先在 $\pi$ 下用有界预测的同界逼近，再用 $E\int dM_S$ 的记录边际对 $\pi$ 绝对连续。在 $|S|=0,1$ 时，(6) 与普通梯度及[联合闭型 (3)][form]一致。特别对 $\operatorname{Dom}A$ 的向量，二根核与 $D_yD_x u+c_H(x,y)D_xu$ 一致，只要后者在互离片二次可积。

## 应力传递和有限宽度公式

仍让 $f$ 与 $S$ 互离。令
$$
   P_{f,S}^\ell
       =L_f V_S^\ell-2\sum_{\varnothing\ne R\subset S}
                          \Gamma_f(U_R^\ell,V_{S\setminus R}^\ell),
   \qquad
      \Gamma_f(v,w)=\int f(x)D_xv D_x w\,M(dx).
$$
这里 $\Gamma_f$ 双线性，$\Gamma_\xi$ 表条件协方差。$T(f,t)$ 为高度 $t$ 的 $T_{33}$ 面积读数。有
$$
 \boxed{\quad
   \big\|P_{f,S}^\ell+
              \kappa_\xi(T(f,t),F,(B_i)_{i\in S})\big\|^\ell_{S,h}
                       \le C t^\kappa,\qquad 0<t<c .
 \quad}                                                            \tag{7}
$$
先固定 $\ell$ 令 $t\to0$。按条件通量定义，$-\Gamma_\xi(T(f,t),I)\to L_f u_I$。用上面的 $J,\mathcal V$，负协方差在形式倾斜 $Z/J$ 下的极限为
$$
       \frac{L_f(J\mathcal V)-\mathcal V L_f J}{J}
                      = L_f\mathcal V -2\Gamma_f(\mathcal U,\mathcal V).
$$
这是 [05 链式公式 (1)–(2)][chain]的乘积微分，对 $L_f$ 亦可直接从 $D^* fD$ 验证。取全系数即 $P_{f,S}^\ell$，符号与 [05 贴面偶块 (5)][block] 一致。

为取一致误差，按该稿 (5) 的证明，原格上每枚 $B_i$ 分别投到一张小固定半盒的壁，减常数后除以它的振幅 $U_i$。它们不读应力附近底面且与 $F$ 支撑有余量。累积量展开为有限个与 $T$ 的条件协方差乘有界系数，再乘 $\prod U_i$。把 $W=\prod U_i^2$ 放到 [05 偶块 (1)][block] 的外部权。$E W\le C\prod \ell_i^3$，给紧片内的应力单层二次界 $C t^{-1+\kappa}\prod \ell_i^{3/2}$。使用[分离守恒 (5)][flux]对高度积分，得到 (7)。有限宽度、固定高度传格极限时只保留原条件矩。也允许 $S$ 为空。

当 $f$ 在远处为常数，另按半径 $R$ 的二幂环切开，权及 $R$ 倍导数一致有界。上面的远端紧组在送到半宽 $cR$ 侧顶壁前先减条件均值，按[全记录影响 (1)][osc]再得 $R^{-p}$。这里将各有界读数的乘积作为一个读数，紧组内的底面可作为固定参数。于是对 $t\ll R$，环带单层的费用为
$$
         C R^{-p} t^{-1}(t/R)^\kappa \prod \ell_i^{3/2}.
$$
对 $t\asymp cR$ 直接用该档上盖，对较小 $t$ 从那里用守恒向下积分，另有 $1/R$ 的导数。费用按环可和，(7) 亦保留。固定正 $t$ 处可先截断再用此界去掉截断。

写 $v_f(t)=-\Gamma_\xi(T(f,t),F)$。其 $S$ 阶核即 (7) 中负累积量除以 $w_S$ 的极限，由形式倾斜的乘积法则。对每个固定 $t$ 先作 $\ell\to0$，再按 (7) 对两个高度作差，得 $C_S(v_f(t))$ 在二次空间趋于某个极限。对 $S$ 的所有子集均成立，故由 (6) 它正是 $C_S(L_fu)$ 的唯一弱导数版本。$S$ 为空时是物理通量本身。由 (1) 的互离测度收敛，$P_{f,S}^\ell$ 的修正项对应 (2) 中 $2R_{f,S}(u)$。总之在有限宽度内积中有以下替换规则，
$$
           V_S^\ell \longmapsto C_S u,\qquad
           P_{f,S}^\ell\longmapsto C_S(L_f u),\qquad
           L_f V_S^\ell\longmapsto T_{f,S}(u).                      \tag{8}
$$
确切地说，任意两项的内积趋于右边的对应内积。证明先用 (7) 换成固定正高度，费用一致趋零。其余有限宽度核由 (1) 的收敛和质量高矩传递，最后去高度。这里未把不同测度上的向量作逐点等同。

## 证明三个恒等式

式 (3) 直接把 $(V_S^\ell,L_f V_S^\ell)^\ell_{S,h}$ 写成梯度平方，按 (8) 和 (1) 取极限。式 (5) 将 $(L_f V_S^\ell,L_g V_S^\ell)^\ell_{S,h}$ 用[两位置分离公式 (4)][boost]展开。固定宽度时 $V_S^\ell$ 是有限个有界正高度预测的多项式，属于 $\operatorname{Dom} A$。分离公式可直接用[联合闭型 (2)][form]和 $d(DV_S^\ell)=0$，$D V_S^\ell$ 乘光滑紧支权入型如下。对谱段 $E_N$，由[能带 (1)–(5)][weight]得 $\|f D E_N\|_{\mathscr V}\le C_f N$。对一般 $\operatorname{Dom}A$ 向量，固定位置乘子的额外跳能由该稿 (2) 第一行按输入谱段求和，上盖 $C N^r$ 的 $r<1$ 足够。原记录、原跳差和势用梯度交织连续传递。故谱截断后可取型极限。代入 (1) 得 (5)。

最后证 (4)。在正高度 $t$，
$$
                v_{f_0}(t)+\sum_i v_{f_i}(t)=A u
$$
由[常权通量 (8)][flux]，只需 $t$ 低于 $F$ 的固定余量。该式也可取互离的所有 $C_S$。确实用有限环截断定义正高度的左侧，各阶均由上述单层的无穷尾收敛，按 (6) 与 $A u$ 的相应核一致。对 $f_0$ 项直接用 (7) 得第一行。对 $i$ 项写 $I=S\setminus i$。固定 $t>0$，以 (1) 的互离极限将
$$
          \langle C_S u,C_S(v_{f_i}(t))\rangle_{S,h}
$$
写成
$$
       \lim_{\ell\to0}\left(
          L_{h_i} V_I^\ell,
          -\kappa_\xi(T(f_i,t),F,(B_j)_{j\in I})\right)^\ell_{I,h}.
$$
这是因为取掉 $i$ 根后，给两份累积量各求一次 $D_{y_i}$，再用 $h_i$ 在真面分部积分，所得内积正好如此。应力高度固定时与后取的 $i$ 根仍有竖直分离。由 (8)，第一槽的范数在小宽度下一致有界。第二槽可按 (7) 以 $O(t^\kappa)$ 代价换成 $P_{f_i,I}^\ell$，因为 $f_i$ 与 $I$ 的各片互离。再用 (8) 并送 $t\downarrow0$，得 (4)。此步没有给 $C_S(L_{f_i}u)$ 单独设定二次范数。

[chain]: ../../20261211-ising-c4-05/energy/chain.md
[rank]: ../../20261211-ising-c4-05/energy/rank.md
[kernel]: ../../20261211-ising-c4-05/energy/kernel.md
[block]: ../../20261211-ising-c4-05/energy/block.md
[measure]: ../../20261211-ising-c4-05/energy/measure.md
[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/shell/tail.md
[mark]: ../../20261211-ising-c4-07-radial-comparison/shell/mark.md
[domain]: ../mirror/domain.md
[weight]: ../mirror/weight.md
[boost]: ../mirror/boost.md
[osc]: ../../20261211-ising-c4-05/oscillation.md
[flux]: ../../20261211-conformal-locality/choice/comparison/flux.md
