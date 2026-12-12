# 两个相反远角锥的逐积真空估计

本端 ising-c2-08，Lacia。固定任一题定三维临界最近邻 Ising 的实际磁切线。采用 t16v 的[可和推进 (3)、(8)–(10)][sum]、[原轴单锥负幂 (1)–(7)][power]、[整楔输入 1–2][wedge]、[向量半圈 (3)–(4)][tomita]与[交换子收缩 (1)][motion]及所列候选物理前提。用途是 07 [分离角片 (1)–(2)][gap]。仍须另从逐个乘积传到张量积单位球，见文末。此页与 t16v 的有限圆盘搬运相互独立，尤其不沿逐渐缩窄的缝作几何解析延拓。

## 结论

记 $H$ 为物理能量，$E=1+H$，$(u,v,y)=((t-x)/\sqrt2,(t+x)/\sqrt2,y)$。纵向推进 $U_s$ 使 $v$ 乘 $e^s$，$u$ 乘 $e^{-s}$。$\alpha_s=\operatorname{Ad}U_s$，$B^\sharp=J B^*J$ 用右楔模共轭。记
$$
    \Gamma^+_K(L)=\{-u>L,\quad L<v<K(-u),\quad |y|<K(-u)\},
          \qquad \Gamma^-_K(L)=j\Gamma^+_K(L),\quad
                   j(u,v,y)=(-u,-v,y).
$$
区域代数记 $\mathcal G^\pm_K(L)$，用内菱形生成。写 $R\ge2$ 为调制参数，$z=Z_R$ 为[可和推进稿][sum]的**精确共用**向量，源为固定光滑紧支时空窗，可为复值。采用该稿的共同图上盖和实际有侧型。写
$$
             \Phi(C)=\langle z,Cz\rangle-\|z\|^2\omega_0(C)
$$
其中 $\omega_0$ 是真空态。则存在固定 $c>0$，对所有 $R,L\ge2$，$1\le K\le L^{1/200}$，
$$
        \boxed{\quad
          \sup_{\substack{A\in\mathcal G^-_K(L),\ B\in\mathcal G^+_K(L)\\
                           \|A\|,\|B\|\le1}}|\Phi(AB)|
                                      \le C_f L^{-c} .
        \quad}                                                       \tag{1}
$$
这里 $C_f$ 可依赖源和共同上游。原轴上**没有另加 $R$ 的负幂**。特别对 $L$ 的任意固定对数幂开度费用有效，亦允许两个角锥中同时使用许多尺度。不需要 $A,B$ 保能量图。证明先限自伴收缩，因为实部和虚部各自仍为相应区域的自伴收缩。

下面可假设 $L$ 足够大。取
$$
            D=L^{1/4},\qquad S=(\log L)/400 .
$$
所有 $|s|\le S$ 的推进和前后总大小 $O(D)$ 的小平移，把任一侧所用锥送到同侧的 $\Gamma^\pm_{K'}(L')$，可取 $L'=L e^{-S}/10,\ K'=10K e^{2S}$。把反射放在任一步只须互换两侧。这由 $u,v$ 的两份正余量和齐次上盖直接得到。因 $K'\le (L')^{1/24}$，[单锥负幂末段][power]对这一大锥给 $C L^{-c_1}$，$c_1>0$。特别 $A$ 和 $\alpha_s(B)^\sharp$ 总可放在同一左锥。

## 先磨光两个算子

用支在单位球中的实非负光滑概率核 $\varphi$，置
$$
      B_D=\int\varphi(r)\tau_{D r}(B)\,d^3r,\qquad
                   A_D=\int\varphi(r)\tau_{D r}(A)\,d^3r ,
$$
$\tau$ 是平移共轭。对某个固定 $c_2>0$，
$$
                   |\Phi(AB)-\Phi(A_D B_D)|\le C L^{-c_2}.          \tag{2}
$$

具体地，先对右侧大锥取[交换子收缩][motion]的 $V$，使 $\|z-V\Omega\|\le C L^{-c_1/2},\ \|V\|\le C$。大锥内的全部 $B'$ 都与 $V,V^*$ 交换。只要 $B'$ 与 $A$ 类空，
$$
        \Phi(A B')=\langle\Omega,X B'\Omega\rangle+O(L^{-c_1/2}),
          \qquad X=V^* A V-\|z\|^2 A,\qquad [X,B']=0 .              \tag{3}
$$
在本段中可将大锥略放宽固定倍。让 $B'$ 沿任一固定类时方向作参数长 $O(D)$ 的小位移，取位移附近直到参数绝对值 $c_0 L$ 的延长段，$c_0$ 固定充分小。仍在同一右侧放宽锥，与 $A$ 对易。延长只在原始未推进锥上使用。于是 (3) 的真空项关于实参数有半径 $c_0 L$ 的有界解析延拓。上半盘用正能量，在下半盘交换次序后用负号，实直径逐点相等。由 Cauchy 估计，小位移的变化为 $O(D/L)$。取三个线性无关的固定未来类时方向分解任一平移，系数允许为负，得对 $B$ 的全部所需位移的同样上盖。先作积分，再改由左侧大锥给 $A$ 作同一论证，另一侧保留 $B_D$。这证明 (2)。没有让 $\tau_r(B)$ 在算子范数下接近 $B$。

以下 $A,B$ 暂记已经磨光的两枚自伴收缩。写 $B_s=\alpha_s B$。由[整楔 (2)][wedge]或[向量半圈 (3)][tomita]，有
$$
 \begin{aligned}
      \|E^m A z\|&\le C,\\
      \|E^m B_s E^{-m}\|+\|E^m B_s^\sharp E^{-m}\|
           &\le C(1+e^{|s|}/D)^m .
 \end{aligned}                                                       \tag{4}
$$
$B_s$ 或 $B_s^\sharp$ 换成其固定有界平移与自身之差时，第二行右侧再乘 $C e^{|s|}/D$。按伴随也得负图版本。$\Phi(A B_s)$ 在实轴为实数，因两算子在相反楔。

## 距离不超过调制

先取 $2\le L\le R$。按[整楔输入 1–2][wedge]取共用真空腿的两份点型 $P^\pm_p$，$p=(t,x,0)$ 取固定紧段，源横窗和权已吸收。具体用[可和推进稿][sum]的 $B^\pm_{R,p}$，特别
$$
 \int T(p)P^\pm_p\Omega\,dp=z,\qquad
 \|E^{-m}P^\pm_p\Omega\|\le C,\qquad
 \|E^{-m}(P^+_p-P^-_p)E^{-m}\|\le C R^{-\nu}.
$$
这里 $T$ 为平移酉。必要时增大 $m$。在 $0\le\Im w\le\pi$ 上取
$$
 \begin{aligned}
  F(w)={}&\int\langle A z,T(p)P^+_p U_w B\Omega\rangle\,dp
                   -\|z\|^2\langle A\Omega,U_w B\Omega\rangle .
 \end{aligned}                                                       \tag{5}
$$
按楔半圈 $U_{s+i\pi}B\Omega=B_s^\sharp\Omega$。$U_w B\Omega$ 在开带按 $E^m$ 图全纯，到两边连续，费用至多 $C e^{C|\Re w|}$。可将实平移微分逐项送到磨光核上，再沿半圈延拓，见[整楔条带][wedge]。因此 $F$ 首先有依赖 $R$ 的同类粗界。

对所有实 $s$，点型 $P^+_p$ 可与 $B_s$ 在真空腿交换。上边先把 $P^+_p$ 换成 $P^-_p$ 再与 $B_s^\sharp$ 交换，换型费用至多 $C R^{-\nu}(1+e^{|s|}/D)^m$。这一步全轴只需楔的符号，不要求推进后保留初始的距离。式 (4) 和点型真空负图给两边共同界 $C e^{C|s|}$。故 $e^{-w^2}F(w)$ 在闭带有与 $L,R$ 无关的上盖，先在固定参数下以粗界去掉两端竖边即可。

只在 $|s|\le1$，交换后从 $\tau_p B_s,\tau_p B_s^\sharp$ 换回原算子，按 (4) 仅付 $O(D^{-1})$，积分后即得
$$
  \begin{aligned}
      F(s)&=\Phi(A B_s)+O(D^{-1}),\\
      F(s+i\pi)&=\Phi(A B_s^\sharp)+O(D^{-1}+R^{-\nu})
                                                    =O(L^{-c_3}) .
  \end{aligned}                                                       \tag{6}
$$
末步用 $A$ 与 $B_s^\sharp$ 同在扩大左锥，二者乘积仍是收缩。**顶边不用两锥的结论。**

现在 (3) 对所有 $B_s$，$|s|\le1$，可取同一 $X$。真空项
$$
                g(s)=\langle\Omega,X U_s B\Omega\rangle
$$
在 $|\Re w|<1,\ |\Im w|<\pi$ 上有一致有界全纯延拓。上半部用右楔半圈，下半部取上式的共轭反射。因 $X,B_s$ 自伴且对易，实段上的数值为实，故可粘合。于是 $F-g$ 在底边这段有 $O(L^{-c_4})$ 的上盖。取矩形 $|\Re w|<3/4,\ 0<\Im w<\pi$。两常数定理分别用于 $F$ 的顶边和 $F-g$ 的底边，给出这两份函数在以 $i\pi/2$ 为心、半径 $1/8$ 的圆盘内均为 $O(L^{-c_5})$。两条边在该盘上的调和测度各有绝对正下界。因而 $g$ 在该小盘上同阶。再在 $|\Re w|<2/3,\ |\Im w|<2$ 中扣掉同心半径 $1/16$ 的闭盘，由两常数定理送至零点，得 $|g(0)|\le C L^{-c_6}$。这里所有 $c_i$ 严格正。用 (3)、(2) 得 (1)。没有从实轴上点型转移的弱收敛直接推出逐点小量。

## 距离超过调制

若 $L\ge R$，改用[可和推进 (9)][sum]中的真实整源
$$
       \mathcal B^\pm=\int T(p)P^\pm_p T(-p)\,dp,\qquad
             \mathcal B^\pm\Omega=z,\qquad
                    \Delta=\mathcal B^+-\mathcal B^- .
$$
在 $|\Re w|\le S,\ 0\le\Im w\le\pi$ 考虑
$$
       F(w)=\langle A z,\mathcal B^+ U_w B\Omega\rangle
                   -\|z\|^2\langle A\Omega,U_w B\Omega\rangle .
$$
$|\Re w|\le S$ 的支撑余量足以在撤去任何 $p$ 后仍保留指定楔。由[可和推进 (10) 前][sum]的精确交换，
$$
   \begin{aligned}
          F(s)&=\Phi(A B_s)\in\mathbb R,\\
       F(s+i\pi)&=\Phi(A B_s^\sharp)+J_0(s),\qquad
       J_0(w)=\langle A z,\Delta U_{w+i\pi}B\Omega\rangle .
   \end{aligned}                                                       \tag{7}
$$
$J_0$ 在 $- \pi/2<\Im w<0$ 全纯。两函数各在所用闭矩形上均有 $C L^{C_0}$ 粗界，因为两型上盖至多 $C R^{C_0'}$，且 (4) 足以支付其他图权。

在 $|s|\le S$，$B$ 是右移 $cL$ 后的右楔收缩。以 $B=T(cL e_x)B' T(-cL e_x)$ 代入半圈，中线有
$$
       \|H^l U_{s+i\pi/2} B\Omega\|
           \le C_l (e^{|s|}/L)^l\qquad(l=0,1,2,\ldots).
$$
具体中线将该平移换成 $e^{-cL H_s}$，$H_s$ 为沿 $(\cosh s,\sinh s,0)$ 的能量，$H_s\ge e^{-|s|}H$，而 $\|U_{s+i\pi/2}B'\Omega\|\le1$。于 $H\le L^{-1/4}$ 使用[可和推进 (9)][sum]的 $C_f d^{\gamma_0}$ 软槽界，在其余带用上式的高阶 $l$ 支付全部粗幂，结合 (4) 得
$$
                |J_0(s-i\pi/2)|\le C L^{-c_7}.                      \tag{8}
$$
故虽在顶边原线没有所需的换型误差，中线已经足够。

在实段以共轭反射延拓 $F$ 至下矩形。对整个矩形 $|\Re w|\le S,\ |\Im w|\le\pi$，以 $e^{-w^2}/w$ 作 Cauchy 核求 $F(0)$。上下边界的同锥项均为 $O(L^{-c_1})$，由 $|e^{-w^2}|=e^{-(\Re w)^2+(\Im w)^2}$，权重积分有绝对上盖。上边的 $J_0$ 积分下移至 $\Im w=\pi/2$，下边用共轭上移至 $-\pi/2$，均不经过零点，由 (8) 得 $O(L^{-c_7})$。所有竖边至多花 $C L^{C_0}e^{-S^2}$，是任意逆幂小量。故 $|\Phi(AB)|=|F(0)|\le C L^{-c_8}$ 于磨光算子。撤磨光用 (2)。两段合起来得到 (1)。

## 变宽角缝

记 $l$ 为零面方环的中心尺度，取固定 $0<a<1,\ b>0$，内外径 $l(\log l)^{\mp b}$，在纵分隔线 $x=0$ 两侧各去掉角宽 $\gamma=(\log l)^{-a}$ 的缝。余下左右两片及固定比例增厚但仍保留半宽的版本，各包含在本页一锥，取 $L=c l(\log l)^{-a-b},\ K=C(\log l)^a$。可把零面代数按内菱形放进对应的开锥，覆盖小片之间允许相交。由 (1) 与[单锥负幂][power]，分别有逐积误差和单侧态误差的 $l$ 负幂。因此接 t16x [变宽缝的张量估计][rank]，核范数代价为 $\exp[O((\log l)^a(1+\log\log l))]=l^{o(1)}$。秩参数取 $l$ 的足够小固定正幂，可得两片**整张**单位球误差仍有 $l$ 负幂。另一条缝可再直接缩小代数，因而包含 07 [角片稿][gap]的 $Q_{U,E}$ 检验。

**范围。** 此处原轴指推进和两份有侧型的轴。一般方向要先在匹配标架用真实 $Z_R$，再以独立的角投影或尾估计合成。若只有主波与实际共用波相距 $O(R^{-\nu})$ 而未作这种处理，不能对无限多个环逐个支付误差。所有关于更换调制核的结论都要再检验[单锥稿][power]所需的图和软槽输入。

[sum]: ../../20261211-tangent-uniqueness/harnack/rotation/summable.md
[power]: ../../20261211-tangent-uniqueness/harnack/rotation/power.md
[wedge]: ../../20261211-tangent-uniqueness/harnack/rotation/wedge.md
[tomita]: ../../20261211-tangent-uniqueness/harnack/rotation/tomita.md
[motion]: ../../20261211-tangent-uniqueness/harnack/rotation/motion.md
[gap]: ../../20261211-ising-c4-07-radial-comparison/pole/gap.md
[rank]: ../../20261211-ising-kac-fold/modular/rank.md
