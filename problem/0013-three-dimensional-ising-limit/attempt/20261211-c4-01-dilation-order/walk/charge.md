# 三点能量有界的固定正测度，首根由磁荷半径给出

`ising-c4-01` · Lacia。候选。取实际切线 $Z$ 及其正倍数。设 $\nu$ 为有界盒内有限正 Radon 测度，不要求有二点能量或任何固定阶的[倒根幂和](../terminal/power.md)。沿用[小窗代换](replace.md)、[局部排除 (5)–(7)](escape.md)、c4-09 的[首根等价范数 (1)][energy]及 t13t 的[远端磁荷表示 (2)][odd]。以下没有定义 $Z(\nu)$ 的随机变量，只延拓实磁荷与首根。

## 符号

记 $g(r)=K_Z(r)^{1/2}$，$r_k=2^{-k}$，$k\ge0$。定义
$$
 \begin{aligned}
   B(\nu)^2
       &= \sup_{0<h\le\nu}\frac1{|h|}
               \iiint g(\operatorname{diam}(x,y,z))^2\,dh(x)dh(y)dh(z),\\
   T_m(\nu)&=\sum_{k\ge m}\int
                  [g(r_k)\nu(B_{C r_k}(x))]^2\,d\nu(x).
 \end{aligned}
$$
$g(0)=+\infty$，$|h|$ 表总质量。球的固定倍数 $C$ 可在各处放大，层号平移只改变固定常数。假定 $B(\nu)<\infty$。则 $\nu$ 无原子，$T_0(\nu)<\infty$，因为每组三点同在小球内的二幂权按最小尺度几何求和。令 $\varphi_\epsilon$ 为紧支光滑非负近似恒等，预取固定形状。结论为
$$
 \boxed{\begin{aligned}
       F_Z(\nu)&:=\lim_{\epsilon\downarrow0}F_Z(\nu*\varphi_\epsilon)
                               =\sup_{\epsilon>0}F_Z(\nu*\varphi_\epsilon)
                               \asymp B(\nu),\\
       J_Z(t\nu)&:=\lim_{\epsilon\downarrow0}J_Z(t\,\nu*\varphi_\epsilon)
                    =\sum_{k\ge0}P_{2k+1,Z}(\nu)t^{2k+1}
                                      \quad\text{在零点附近},\\
       F_Z(\nu)&=\limsup_{k\to\infty}
                        P_{2k+1,Z}(\nu)^{1/(2k+1)} .
 \end{aligned}}                                                     \tag{1}
$$
这些定义与磨光核无关。最后一个等式尤其排除了固定正测度在磁荷级数中看不见最早根尺度的情形。并未保证 $J$ 在端点为单极点。

## 磁荷的弱连续性

先给出比 (1) 第二行稍强的收敛结论。令 $Z_i\to Z$ 为实际切线及其单位在固定正紧集的序列，允许先取子列。设非负有界密度 $f_i$ 有共同有界支撑和总质量上盖，逐项的振幅可无界；且 $F_{Z_i}(f_i)$ 一致有界。假设 $f_i\rightharpoonup\nu$ 及
$$
                   \lim_{m\to\infty}\limsup_i T_{m,Z_i}(f_i)=0.     \tag{2}
$$
则每个固定 $t\ge0$ 的 $Q_{Z_i}(t f_i)$ 有唯一极限，只由 $Z,\nu$ 决定。$Q$ 是[小窗稿](replace.md)的实磁荷。并且 $J_{Z_i}(z f_i)$ 在共同小圆盘上局部一致收敛，极限也只由 $Z,\nu$ 决定。各固定阶的非负系数遂收敛，可同时处理有限多枚窗的极化，只须这些窗由同一份满足 (2) 的窗上盖。

**证明。** 对任意一格 $I$，由[正实部表示][odd]和[三次项比较][energy]，
$$
     0\le t f_i(I)-Q_{Z_i}(t f_i\mathbf1_I)
       \le t^3 P_{3,Z_i}(f_i\mathbf1_I)
       \le C t^3\int_{I^3}g_{Z_i}(\operatorname{diam})^2\,df_i^{\otimes3}.
$$
边长 $r=2^{-m}$ 时，对各个格之和至多 $C t^3 T_{m-O(1),Z_i}(f_i)$，用包住各组三点的最小二幂层。由磁荷的一次导数上盖及[小窗代换 (3)](replace.md)，可把 $Q_{Z_i}(t f_i)$ 换成
$$
                Q_{Z_i}\left(t\sum_I f_i(I)\rho_I\right),
                  \qquad \rho_I=\mathbf1_I/|I|.
$$
先取充分大的固定 $P$，再读充分细的一层并对网格平移取平均，误差按 (2) 一致趋零。具体地，代换稿 (3) 中的 $B_r$ 由 $C T_{m,Z_i}(f_i)^{1/2}$ 上盖；$A_{r,P}$ 的平均由该稿 (5) 前的单层式至多付 $C_P T_{m-O_P(1),Z_i}(f_i)^{1/2}$。第一项 $C t P^{-\gamma}|f_i|$ 最后可任意小。

固定 $r$ 后，几乎所有平移的各格质量都收敛到 $\nu(I)$。剩下有限组固定盒的读数由切线紧性、二点可积、指数矩及[磁荷传递 (2)–(3)][charge]收敛。尖窗可先按正源的质量误差磨光。总量上盖给平移平均的收敛。故两条满足这些条件的列必须有相同极限。小圆盘上的 $J$ 由首根上盖、[正测度分式][odd]及 $J(i t f)=i Q(t f)$ 的解析唯一性传递，非负系数由[正磁化系数][delete]的远端极限。

## 磨光和半径

在一条固定场上，$\nu*\varphi_\epsilon$ 的 $B$ 有共同上盖 $C B(\nu)$。确实对于任意其下的子窗 $h$，在卷积的联合测度上按该子窗的密度比取子测度。回置原端得到 $\bar h\le\nu$。对直径至少 $C_1\epsilon$ 的原点组三点，移动前后直径可比，所以这一部分能量至多 $C B(\nu)^2|h|$。对移动后三点的直径小于 $C_2\epsilon$ 的部分，用 $\nu(B_{C_3\epsilon}(x))\le C B(\nu)/g(\epsilon)$，磨光密度至多 $C B(\nu)/(\epsilon^3g(\epsilon))$；固定其中一枚移动点，再对另两点按半径由大至小求和，$2\beta<6$ 使该项也有同一上盖。两种范围取足够大常数就覆盖全部情形。由此 $F$ 共同有界。同时，对任意 $h\le\nu$ 都可使用 $h*\varphi_\epsilon$ 作子窗并按核的下半连续性传回，给反向能量界。

对固定的 $\epsilon>0$，任意另一种磨光 $\psi_\delta$ 满足
$$
        F_Z(\nu*\psi_\delta*\varphi_\epsilon)
                                  \le F_Z(\nu*\psi_\delta)
$$
由首根凸性、平移不变性及对平移求平均。左端随 $\delta\to0$ 趋于 $F_Z(\nu*\varphi_\epsilon)$。取 $\epsilon$ 的上确界，再互换两种核，得到第一行的极限和不依赖性。

为使用 (2)，有如下整窗细层上盖。若 $r_k\gtrsim\epsilon$，把卷积点移回，仅需把球放大固定倍数。若 $r_k\ll\epsilon$，以原点 $x$ 和其移动点 $x'$ 记，有
$$
   g(r_k)(\nu*\varphi_\epsilon)(B_{C r_k}(x'))
       \le C'(r_k/\epsilon)^{3-\beta}
                         g(\epsilon)\nu(B_{C''\epsilon}(x)).
$$
平方后再对联合测度积分。故 (2) 由 $T_m(\nu)\to0$ 得到。这一论证也适用于把每格质量在本格内均匀重铺。对重铺窗的 $F$ 上盖用其逐点受固定倍均匀卷积上盖即可。于是第二行成立，且定义的每阶 $P_j$ 对正测度保序，允许用同一磨光传递有限组极化。

由小盘收敛和 (1) 首行，磁荷级数收敛半径至少为 $1/F_Z(\nu)$。反向须防留数消失。按 $T_0(\nu)<\infty$，在 $\nu$ 几乎处处有
$$
                 \sum_{k\ge m}
                    [g(r_k)\nu(B_{C r_k}(x))]^2\to0 .
$$
取递增可测集 $E_l$，质量穷尽，在每个 $E_l$ 上该尾和一致趋零。可先按 Egorov 选一列，再作有限并。记 $\nu_l=\nu|_{E_l}$。则 $\nu_l$ 的小球内每个子测度三点能量除以其质量，都一致趋零。事实上在小球中的三点只需细层，固定第一点在 $E_l$ 上，用该点的统一尾和即可。对 $\nu_l$ 的磨光亦有
$$
       \lim_{r\downarrow0}\limsup_{\epsilon\downarrow0}
               \sup_o F_Z((\nu_l*\varphi_\epsilon)\mathbf1_{B_r(o)})=0 .
$$
因为当 $\epsilon<r/C$，该小球只用 $B_{2r}(o)$ 上原源的磨光，使用上一段的局部能量上盖。

现在固定 $l$ 使 $\nu_l\ne0$。其磨光窗首根倒数趋于 $F_Z(\nu_l)>0$。由[首次排除 (5)–(7)](escape.md#根上的归一-rayleigh-下盖)的一场部分，第一正极点的 $1/(y-t)$ 系数有共同正下界。那里只需小窗一致变小，不需要场对比较。用[磁荷分式][odd]得到每个奇次系数的共同下盖 $c_l F_Z(\nu_l)^{2k+2}$，因此 $\nu_l$ 的磁荷级数半径至多为 $1/F_Z(\nu_l)$。而 $P_j(\nu)\ge P_j(\nu_l)$，故 (1) 第三行右侧至少为 $\sup_l F_Z(\nu_l)$。这正是 $F_Z(\nu)$，因为固定任意磨光半径后 $\nu_l$ 的磨光读数趋于 $\nu$ 的相应读数，最后对半径取上确界。如此得第三行。该论证也给
$$
     0\le\nu_l\uparrow\nu
        \quad\Longrightarrow\quad
           F_Z(\nu_l)\uparrow F_Z(\nu) .
$$
单调性可以直接对固定半径的磨光窗使用。

## 边界

(1) 给出了固定测度的非线性响应半径，没有将任意窗列在 (2) 下的**首根**也断言为连续。弱收敛允许失去小质量但具有固定首根倒数的微观成分。由此会出现极点留数趋零的现象，后续按[单侧集中](contact.md)使用本页的半径公式。

[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[energy]: ../../20261211-ising-c4-09/limit.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
