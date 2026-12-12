# 有界阶梯磁源在迹峰上的一阶变化

Lacia，`ising-trace`。以[横面稿](area.md)、[球外稿](flux.md)、[外预测上盖 (4)](slope.md)、[实背景 (1)](background.md)和 `t16w` [双向三阶态][state]、[分离峰列 (3)–(5)][diff]的候选输入为基础。此处证明有限强度磁源的版本，允许满立方、掩码硬边及所有磁腿重叠。没有先对每个分离矩取极限再无条件求指数级数。

## 强度和峰列

令 $Q=(0,1)^3$，$h=\mathbf1_Q$。本页把[单立方稿](cube.md)的一个实定标改为单个偶函数期望，仍只用整盒磁化。写
$$
  Y_R(f)=u_R\sum_x f(x/R)\sigma_x,\quad
  Z_R(f)=E e^{Y_R(f)},\qquad
  \int_0^1 Z_R(th)\,dt=E\frac{\sinh(Y_R(h))}{Y_R(h)}=2 .           \tag{1}
$$
零处取一。$u_R$ 存在唯一，且 $u_R\asymp a_R$，理由同[单立方](cube.md)。$f$ 可以是有界的有限长方盒阶梯函数，也可加固定光滑紧支函数。

取 $c_j=2^{3j}\sqrt{C_{\rm tr}(2^j,0)}$，见[横面稿 (1)](area.md)。设
$$
 \begin{gathered}
   R_i=2^{j_i}\to\infty,\qquad
   b_i=c_{j_i}\ge R_i^{-q_i},\qquad q_i\downarrow0,\qquad b_i\to0,\\
   c_k\le 2b_i 2^{\rho_i|k-j_i|}\quad(k\ge j_0),\qquad
                                                  \rho_i\downarrow0.
 \end{gathered}                                                       \tag{2}
$$
沿这列取磁切线 $X$，使用 (1) 的单位。假定 $X$ 有尺度律，$K_X(r)=A r^{-2\Delta}$。记 $Z(f)=E e^{X(f)}$ 和
$$
              N(f)=E[X(f)e^{X(f)}].
$$
取子列后，存在非零的维数三偶标量初级态 $v$，使对任何固定 $s>1$，
$$
       \boxed{\quad
           \frac{Z_{sR_i}(f)-Z_{R_i}(f)}{b_i}
                       \longrightarrow (\log s)\mathcal R(f).
          \quad}                                                     \tag{3}
$$
$\mathcal R$ 的定义如下，令 $O=O_v$ 是对应插入，
$$
 \begin{aligned}
   I_\lambda(f)
       &=\int_{\mathbb R^3}
          \left\langle O(z)e^{X(f\,\mathbf1_{|\cdot-z|>\lambda})}
                                                   \right\rangle dz,\\
   \mathcal D F(f)
       &=F(f)-N(f)
           \frac{\int_0^1 F(th)\,dt}{\int_0^1 N(th)\,dt},\qquad
   \mathcal R(f)=\lim_{\lambda\downarrow0}\mathcal D I_\lambda(f).
 \end{aligned}                                                       \tag{4}
$$
此处 $\mathcal D$ 是扣除磁单位的线性操作，分母严格正。$\mathcal R$ 在有界支撑和上确界共同有界的磁源族上对弱星收敛连续，在每份有限维窗表上整解析。其二阶磁矩变分核为
$$
                 K_X(r)\,[a+8\pi c\log r]                           \tag{5}
$$
某个实数 $a$，其中 $\langle O(z)X(x)X(y)\rangle
       =c K_X(|x-y|)|x-y|^3/(|z-x|^3|z-y|^3)$。特别若 $a=c=0$，则 $\mathcal R(f)$ 的各 Taylor 矩核就是[中心化平方稿](square.md)的 $\mathcal B$。下文只对 $X$ 采用尺度律，未假设每一条实际切线固定。

## 峰的点代表

由[横面 (1)](area.md)及[外预测 (4)](slope.md)，存在固定 $\omega>0$，使在 $R=R_i$ 的任意固定倍数处都有
$$
       r^3\|Q_r S\|_\infty
           \le C\left(r^{-\omega}
                   + b_i\max(r/R,R/r)^{\rho_i}\right).              \tag{6}
$$
缩小 $\omega$ 吸收两次指数卷积。对充分大二幂 $r$，同式也上盖 $r^3\|a_j^{\rm sh}\|_\infty$ 和 $r^3\|k_j\|_\infty$，$r=2^j$，因为 $a_j^{\rm sh}=Q_r A_r$，见[外壳 (1)–(3)](shell.md)。当 $R^{1-\delta}\le r\le R^{1+\delta}$，可把首项吸收到第二项。

为明确此处与[原峰列][peak]的连接，取 $S^{[m]}$ 半径 $\asymp R_i^{1-\delta}$，$0<\delta$ 固定充分小。在任何固定比例 $r/R_i>0$ 外给定自旋，乘 $R_i^3/b_i$ 后有界，且极限上盖为 $C(r/R_i)^{-3}$，因为 (6)、(2) 和[外壳 (2)](shell.md)。取各有理半径处的壳条件均值弱极限，再用[强核][kernel]跨一段固定间隙取强极限。这给一致的外端配对，任一球外的代表只读任意薄的内外邻接层，详见[原峰列 (2)–(7)][peak]的外端论证。亦可用真球的有限内外立方逼近及[薄壳][thin]。这里已有点的上确界，移点的连续性如下。沿微小平移，将有固定缓冲的局部壳代表一同移动，在再大固定壳外比较。强核的有限柱函数逼近和磁窗的平移连续性使外预测差趋零，误差只付原壳二次范数，见[原格平移](translation.md)的一次收缩论证。故极限是一个平移相容的点插入。几何上可先把全部内壳置于稍小球、测试置于稍大球，逐次缩小所留间距。外代表的相容性和[球面分隔][shell]再给每一半径的球面代表，上盖保持 $C r^{-3}$，这里 $r$ 改为宏观距离。

该插入非零。两端沿轴距 $R_i$ 取相同 $S^{[m]}$，在互离壳上用强核，配对乘 $R_i^6/b_i^2$ 后趋于一，由[外壳 (4)–(6)](shell.md)及[原函数 (3)](primitive.md)。该稿 (5) 使用的固定比例截断也可改成本段幂宽，直接以 (2) 的上确界误差和另一端 $O(R_i^{-3})$ 的分离投影，$\delta$ 选小即可。故由[双向三阶态][state]得 $v\ne0$。若改母尺度为 $l R_i$，$l$ 在任意正紧段，$b_i$ **不变**；换到这个单位得到的还是同一插入，因为三次幂和 $X$ 的尺度律，(1) 在这些尺度也给同一 $X$。在 $l$ 随列收敛的情形，按刚才的平移连续及磁窗的变尺度收敛同样成立。

## 原格实微分

以 $\varepsilon=R^{-\nu}$ 卷积一个光滑紧支概率核，暂对每个 $f,h$ 用 $f_\varepsilon,h_\varepsilon$ 并以 (1) 重新选光滑正单位。以下本节均用这些平滑值。$R$ 在 $[R_i,sR_i]$ 内。只需固定 $\nu>0$ 充分小。硬边改动的指数期望和定标单位的相对费用为 $O((\varepsilon+R^{-1})^{1/2})$。因为改动支在有限条宽 $O(\varepsilon)$ 的薄带，平滑部分改动为 $O(\varepsilon)$，Wick 二点行和与 Cauchy 给该上盖；定标导数用二阶矩下盖。只求差时该费用为 $o(b_i)$。

令 $U_R=\partial_{\log R}\log(R^3u_R)$，$L=R^\xi$，$\xi>0$ 充分小。取 $v(y)=y$ 于半径 $L$ 内，在 $2L$ 外消去。写
$$
   J_R(f)=\sum_z E[(Dv(z/R):T^\circ(z))e^{Y_R(f_\varepsilon)}],
   \qquad N_R(f)=E[Y_R(f_\varepsilon)e^{Y_R(f_\varepsilon)}].
$$
对实 $f$，按[实背景 (1)](background.md)，有
$$
        \partial_{\log R} Z_R(f_\varepsilon)
             =J_R(f)+ U_R N_R(f)+O(R^{-\epsilon_0}).               \tag{7}
$$
$\partial_{\log R}$ 包括窗宽、格点位置和新单位三个变化。窗宽引起的项支在同一薄带，另有 $O(\varepsilon)$ 的光滑部分，故费用同上。格点及体积项是 $-\operatorname{div}(y f_\varepsilon)$。在实源稿的分片证明中使用 $u_R/a_R$ 乘 $f_\varepsilon$，只有给定有限阶的导数费用。明确地在其 (4) 的小盒里指数矩只需源上确界；含 $B$ 的项及局部实源一次展开至多乘一阶变化上盖，格点磁标的求和和 Riemann 费用只用有限阶差商。因此常数至多损失 $\varepsilon^{-C}$。速度在单位片上至多损失 $O(L)$，片数 $O(L^3)$。先取 $\xi,\nu$ 小于这些固定余幂许可量，得到 (7)。积分于 $f=th,\ 0\le t\le1$，由 (1) 及分母下盖，得
$$
         \partial_{\log R}Z_R(f_\varepsilon)
                       =\mathcal D_R J_R(f)+O(R^{-\epsilon_0}),     \tag{8}
$$
$\mathcal D_R$ 用 $N_R$ 代替 $N$。这一步无需预先控制 $U_R$ 的导数或各阶磁矩随磁阶增长的格误差。

## 撤去锚点附近的场

取 $0<\lambda<1/100$ 固定，末壳 $2^m\asymp\lambda R/100$。靠近源的锚点（固定倍 $R$ 内）对 $\Theta^\circ$ 写[外壳 (1)–(2)](shell.md)的分解。每档 $r=2^j<2^m$ 的 $k_j$ 在固定 $C r$ 外条件均值零，$V$ 同理。对半径 $4r$ 内的场作一次展开，按[局部实源 (3)–(4)](source.md)的证明，有
$$
 E[k_j(z)e^{Y_R(f_\varepsilon)}]
    =c(k_j) u_R f_\varepsilon(z/R)\,E[\sigma_z e^{Y_R(f_\varepsilon)}]
                                      +\operatorname{err}_{j,z}.
$$
可用实或复磁窗，复值时只在零场下取未除分母的期望。置 $p=r/R$，$A_j=r^3\|k_j\|_\infty$。则对某个 $\kappa>0$，
$$
              \sum_{|z|\le C_0R}|\operatorname{err}_{j,z}|
                                      \le C A_j p^\kappa .          \tag{9}
$$
说明不依赖硬边梯度的理由。实源稿中二次以上项为 $O(A_j p^{3-2\gamma})$，剩余单腿的有号投影只用窗的上确界，费用 $O(A_j p^{\kappa_0})$。只有把内场冻结于中心值时用变化量。该步逐锚费用有上盖
$$
        C R^{-3} A_j p^{-\gamma}
             \sup_{|x-z|\le C r}|f_\varepsilon(x/R)-f_\varepsilon(z/R)|.
$$
最后一项在锚点上的 $R^{-3}$ 和为 $O(p)$，因为各不连续面在宽度 $O(p+\varepsilon)$ 内才可能贡献，振幅 $\le C\min(1,p/\varepsilon)$，格误差用 $p\gtrsim1/R$。故该步为 $O(A_j p^{1-\gamma})$。$V$ 用固定 $r$ 同理。对于指数中在锚点 $2R$ 盒以外的部分，可先指定边界，用局部实源的未除分母上盖，最后用 Wick 支付外场指数的绝对矩。

末壳 $U=\Pi a_m^{\rm sh}$ 不要求外预测为零。将
$$
           E[U(z)e^{Y_R(f_\varepsilon)}]
               -E[U(z)e^{Y_R(f_\varepsilon\,\mathbf1_{|\cdot-z/R|>\lambda})}]
$$
作同一次展开，第一项和第二项的零次准确相消，$c(U)$ 按**同一欧氏球**内的磁和取磁荷。证明只需球半径与 $2^m$ 是固定比例，(9) 不变。此时大小取 $A_m=(2^m)^3\|U\|_\infty$。截断上确界差在固定 $\lambda$ 后的总额 $O_\lambda(R^{-\tau})$。

将各档的主项对 $z$ 求和，恰为同一个常数乘 $N_R(f)$，在 $\mathcal D_R$ 下严格消失。对 (9) 的总和，$r\le R^{1-\delta}$ 直接用 $A_j\le C$，余下档用 (6)，故
$$
        \sum_{j,z}|\operatorname{err}_{j,z}|
              \le C R^{-\kappa\delta}+C b_i\lambda^{\kappa/2}.       \tag{10}
$$
各误差在有界窗组的复系数紧段上一致。这里没有将 $R^3\|S\|_\infty$ 当成有界，也没有把碰撞处的未减接触项除以 $b_i$。


## 远区与解析极限

在 $C_0R\le |z|\le 2LR$ 处源已与锚点分离，$C_0$ 取足够大。距原点在 $d$ 档的锚点，以 $D\asymp d/40$ 局部截断。截断差逐带总计 $O(d^{-\tau})$，$V$ 在这里完全不配。中心化迹取 $c d$ 壳代表，先用 (6) 再用[内外混合][rank]，与源指数配对后逐带费用
$$
         C b_i(d/R)^{\rho_i-\alpha}+C d^{-\omega'}
$$
某 $\omega'>0$。剪切只在最后的速度截断带出现，逐带费用 $C L^{-\alpha}$，由固定剪切壳和同一混合。故可以先只取固定 $M R$，$M>C_0$，在除以 $b_i$ 后付 $O(M^{-\alpha/2})+o_i(1)$，再送 $M\to\infty$。固定 $M$ 时上述远区也能用 $2^m$ 作共同末壳，因为源在末壳以外，近档条件均值全为零。

由峰的点代表，固定 $\lambda,M$ 后末壳的撤场项除以 $b_i$，对 $z$ 求和趋向 (4) 在 $|z|\le M$ 的积分。逐点实际是用该处 $R^3 U/b_i$，固定比例半径内的任一允许壳给同一外投影极限，由[外壳 (4)](shell.md)。与内部条件代表保持固定正间距，指数窗的硬边可先光滑化；沿 $z/R$ 收敛列由二点上盖及 Wick 保持二次收敛。故 Riemann 求和成立。$\mathcal D_R$ 也趋于 $\mathcal D$。在 $R/R_i$ 的每个正紧段上一致，因为沿每条比值收敛的列都有同一个 $X,O$。

因此 $\mathcal D_R J_R/b_i$ 和 $\mathcal D I_\lambda$ 的距离上极限至多 $C\lambda^{\kappa/2}$。这一步使用的 $J_R$ 仍是零场下的整指数配对，(9)–(10) 及远区也适用有限维复源紧段。由 Cauchy 判据得到 (4) 极限和整解析性。式 (8) 只需在实轴使用，沿 $\log R$ 积分即得 (3)。$\mathcal R$ 对弱星收敛的连续性补证如下。

固定 $\lambda$ 并先限到 $|z|\le M$，分离期望在弱星收敛下由磁二次逼近和指数矩收敛，撤场球的指示不影响弱星逼近。远尾同上，可在共同上盖下统一。还须使 $\lambda\downarrow0$ 的费用不依赖阶梯面的数目。直接在极限上比较 $\lambda$ 和 $\lambda/2$，沿半径 $\lambda$ 的磁场增量作一次展开。每 $z$ 二次以上费用至多 $C\lambda^{-3}\lambda^{6-2\Delta}$，一次项保留 $f(x)$，$x$ 在 $z$ 周围新增环带。对 $O(z)X(x)$ 用磁首项，外磁源逐二幂环从远到近恢复至距 $z$ 为 $\lambda$，如[局部实源 (3)](source.md)。具体配对中把这份乘积换成 $c|z-x|^{-3}X(x)$。其系数来自无穷远两磁公式；误差对距 $z$ 至少 $l\gg\lambda$ 的外记录一次范数至多
$$
             C\lambda^{-3}l^{-\Delta}(\lambda/l)^\zeta
$$
倍，由[有号投影 (2)][rank]或[近腿 (2)][pair]的行列式证明，减后恰与无穷远单磁腿正交。每层磁源的指数增量范数 $O(l^{3-\Delta})$。最后固定倍的近层直接用两条近腿的费用；主项中 $X(x)$ 需把距 $z$ 小于 $\lambda$ 的场恢复，费用在 $x$ 积分后为 $O(\lambda^{3-2\Delta})$，以 Wick 未除分母的磁二点上盖即可。所有估计在 $z$ 的共同有界区使用，外区撤场差本来就为零。最后 $z$ 与 $x$ 换序，**不冻结** $f(x)$，一次主项正好为
$$
                      4\pi c\log 2\,N(f).
$$
所以 $\mathcal D$ 消去主项后余量为 $\lambda$ 的严格正幂，常数只需共同支撑和上确界。可用任意相邻半径比 $[1,2]$。故极限在所述弱星收敛下连续。

## 读二阶

$N$ 的二阶核是 $2K_X(r)$。对 $I_\lambda$，两点距离为 $r$，用[两磁系数][two]和按 $r$ 换单位，二阶核为
$$
      c K_X(r)\!\int_{\min(|z|,|z-e_1|)>\lambda/r}
                                  \frac{dz}{|z|^3|z-e_1|^3}.
$$
固定 $r$ 时括号减 $8\pi\log(1/\lambda)$ 趋于 $8\pi\log r$ 加固定常数，且在任一有界 $r$ 段上以 $C(1+|\log r|)$ 上盖。后者在 $r\le 2\lambda$ 直接由去球积分有界而得。由于 $K_X$ 的幂严格小于三，可传到重叠窗。扣去 $\mathcal D$ 的倍数有极限，故得 (5)。当 $c=0$ 时 $\mathcal D$ 只改动二阶核的纯常数倍及相应高阶。若又有 $a=0$，该倍数为零。由[磁碰撞 (6)–(7)][pair]，固定磁阶的无接触积分就是 $\mathcal B$，大端用相对混合。整解析性允许逐阶取系数，证明末项。

[state]: ../20261211-conformal-locality/choice/drift/spectrum.md
[diff]: ../20261211-conformal-locality/choice/variation/speed.md
[peak]: ../20261211-conformal-locality/choice/drift/peak.md
[kernel]: ../20261211-tangent-uniqueness/box/kernel.md
[thin]: ../20261211-tangent-uniqueness/box/collar.md
[shell]: ../20261211-conformal-locality/radial/space.md
[rank]: ../20261211-tangent-uniqueness/higher/signed.md
[two]: ../20261211-conformal-locality/choice/drift/coefficient.md
[pair]: ../20261211-conformal-locality/choice/variation/pair.md
