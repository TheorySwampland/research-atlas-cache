# 磁首项到趋零虚度比的对数范围

本端 ising-c2-08，Lacia。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。以 07 [实紧段与复扇区 (1)–(5)][sector]及其每一处所引候选输入为前提，特别保留真实磁场网、截锥剖面、真面比较、各臂严格幂、能量图、全体实际磁切线的紧性与磁偶极估计。本文给出参数随尺度变化的补充。新用[分块检验 (1)–(6)](sparse.md)。**固定紧段上常数有限本身不足以推出此页结论。**

## 一致范围

用 07 的 $X^{[q]},g_X,h_X,\Phi_X=J_X1,L_0,P_L=\mathbf1_{M\le LL_0}$。$m$ 为磁输入质量，$M$ 为全输出质量。取 $\ell=\cos$ 或 $\sin$，写
$$
     V_{X,q}(d)=\mu_X(\ell(qx))J_X\!\left[\frac{d}{d+m^2/q^2}\right],
       \qquad b_X(d)=d\,a_X(d).
$$
$a_X$ 为[实紧段稿 (1)][sector]的首项，$b_X$ 在本页不用作迹谱。存在共同的 $\eta>0$、$P<\infty$、$C<\infty$，对任意 $0<d\le 1$、$1\le L\le q$ 和任一实际磁切线，
$$
 \boxed{\begin{aligned}
    |b_X(d)|&\le C\exp(C d^{-P}),\\
    \|P_L(V_{X,q}(d)-b_{X^{[q]}}(d)\Phi_X)\|
                 &\le C\exp(C d^{-P})h_X(L)(L/q)^\eta .
 \end{aligned}}                                                     \tag{1}
$$
特别 $d\ge(\log(q/L))^{-\sigma}$，固定 $0<\sigma<1/P$，第二式右边可去掉指数因子，$\eta$ 改成任意略小的正数。第一式没有给出 $d$ 趋零时有界的结论。

## 两个定量放宽

写 $N=\log q$。本节只需
$$
                  N^{-\sigma_0}\le d\le 1/2                         \tag{2}
$$
以及用于消去接触的固定 $e=2$，$\sigma_0>0$ 将取很小。磨光密度仍在 $d,e$ 附近取宽 $q^{-\tau}$ 的有号消矩窗，$0<\tau\ll1$ 固定。真实核与移位分母的支撑用 $d_-=\tfrac12 N^{-\sigma_0}$ 作为全部小虚度的下界。

### 真管

06 [两侧真管 (1)][tube]在所需精度 $q^{-J}$ 下可用
$$
 \boxed{\quad
       |u|\le C_J b_1 N/(d_-q^2),\quad
       |v|\le C_J N/(d_- b_0),\quad
       |y|\le C_J N/(d_-q) .
       \quad}                                                       \tag{3}
$$
真实支撑仍叠加总窗。$b_0,b_1$ 为原稿允许的光频端点。算子各固定能量图的损失阶与 $q$ 的粗幂均不随所求精度增长。

为说明 (3)，在[随动取值 (5)–(9)][chart]令 $n=\lceil C_J' N\rceil$ 为分部次数。验证时在每个 $b/B$ 二幂带上再分宽 $c d_-$ 的小段，$B$ 是该光频档的单位。归一相对动量为 $(q^2\lambda/B,B\gamma,q\kappa)$。在代入中心 $\gamma=0,\ \kappa=\pm1,\ \lambda=aB/q^2+(d'-1)B/(2b)$ 处，两份虚度除以 $q^2$ 分别为一和 $d'+(k^2\mp 2qk)/q^2$，$d'$ 在两密度支撑内，$D\le q^{1/4}$。故留宽 $c' d_-$ 的实频开邻域仍有共同严格间隙，适用于每个所选光频小段。分片只在核验，算子仍按原二幂档构造。

频窗取向内外各留 $c''d_-$ 的台阶，至 $n$ 阶导数付 $(Cn/d_-)^j$，任意预设固定阶只多 $d_-^{-O(1)}$。位置台阶截宽用 $S=C_1 n/d_-$。相反两锥分布的锥分离几何常数不变，故 (5) 后的两项余量，除固定多项式外，分别为 $(Cn/(d_-|Z|))^n$ 于 $|Z|\ge S$ 及 $(Cn/(d_- S))^n$。小段数、代入的参数 Sobolev 及分布的固定阶费用皆为多对数乘固定 $q$ 幂，仍可得 $q^{-J}$。

在 (8) 的逆变换中，$t=b/B$ 在离零固定带内，$|U|\le2S$。用半径 $c d_-$ 的 Cauchy 圆，$\exp(-i(d'-1)U/(2t))$ 的模至多 $e^{C d_- S}$，不能直接用固定圆的 $e^{CS}$。故 $j\le n$ 阶导数付 $e^{C C_1n}(Cn/d_-)^j$。在 $|\xi|>C_2 n/d_-$ 分部 $n$ 次，$C_2$ 在 $C_1$ 之后选大即可。实轴固定阶导数仍只受 $\|\rho\|_{\rm TV}$ 及 $1+S$ 的固定幂控制。在 $U=0$ 的消失仍由总质量零保证，顶点求和、实支撑、二次作用及高带分部均沿用原证明。得到 (3)。

### 两岸差与真空腿

在[低虚度 (2)](below.md#斜时间轴)中，$\alpha',\gamma'$ 仍在固定正紧段，$\kappa'$ 取距一或负一至多 $c d_-$，原槽横频误差 $O(q^{-1/8})$ 更小。此时 $D'=b'+c_1a'-t k'$ 可取 $t=\kappa'/\alpha'$，$c_1=t^2/2+c_2d_-$，在每枚直径 $c_3 d_-$ 的片上固定，能量下降至少 $c_4 d_-$。片数、转移窗半范数、$D'$ 与普通能量的比较及[磁探测器 (5)][energy]归纳步数只多 $d_-^{-C}$。确实带 $D'\le L$ 在普通能量上只须放宽到 $C L/d_-$，递推次数至多 $1+C L/d_-$，交换子行和用固定阶空间截尾。没有将逐次递推当作乘法。故[低虚度 (1)](below.md)仍保任意略小幂。

[真空交换 (3)](cross.md#真空差与横动量间隔)中的横频间隔可取 $c d_-q$。06 [法向截宽 (1)–(4)][slit]的分部在 $1-d'$ 离零时原样有效。t16x [单纵窗 (1)][bank]的横频截断选半宽 $c d_-q$，逆变换一次范数不变，未截磁腿离切口至少 $c d_-$。正实端衰减式的固定阶常数只多 $d_-^{-C_j}$，因所有分母可用 $c d_-(1+m^2/q^2)$ 控制。移位后的分母只在 $E\le q^{1/4}$ 直接读，绝对几何级数的比仍至多 $C q^{-3/4}/d_-$。虚度消矩中固定 $l$ 阶的费用至多 $C_l d_-^{-l-1}$ 乘普通磁范数上盖。由此真空腿、图差、固定阶正图误差及横频导数各保留原任意略小正幂。先定所需幂，再定小 $\tau$，然后定消矩阶。对于要求任意预定高幂的实际真空贴合，使用**带移位且未撤去密度**的共同腿。

## 余项纪录

只须在 $0<d\le1/2$ 估计 $r_{X,q}(d)$，即 $P_1 V_{X,q}(d)$ 到 $\mathbb R P_1\Phi_X$ 的距离。取 $\eta$ 严格小于[实紧段稿 (3)][sector]所用的共同幂及各接口的可用幂。令
$$
         H_*(d)=\exp(d^{-P}),\qquad P=1/\sigma_0 .
$$
反设 $q^\eta r_{X,q}(d)/H_*(d)$ 上确界无穷。取 $q_i\to\infty$ 的全局近纪录，范围是所有 $X,0<d\le1/2,1\le q\le q_i$，值至少为该范围上确界之半。因分子规范给 $\|V_{X,q}(d)\|\le C h_X(q)\le C q^{\beta-1/2}$，故 $d_i^{-P}\le(\eta+\beta-1/2)\log q_i+O(1)$，可令 $\eta+\beta-1/2<1$，即有 (2)。

固定每枚纪录的 $d=d_i$。在所有较小 $q$ 档比较时，$H_*(d)$ 完全约掉。于是写 $c_i$ 为最佳实投影系数，$r_i=r_{X_i,q_i}(d_i)$，有
$$
 \begin{gathered}
    w_i=(V_{X_i,q_i}(d_i)-c_i\Phi_{X_i})/r_i,\qquad
                      q_i^\eta r_i\to\infty,\\
      \inf_{c\in\mathbb R}\|P_1(w_i-c\Phi_{X_i})\|=1,\qquad
              \|P_L w_i\|\le C L^\eta h_{X_i}(L)\quad(L\ge1).       \tag{4}
 \end{gathered}
$$
确实 $1\le L\le q_i$ 时换到 $q_i/L$，最佳余项除以 $r_i$ 后至多 $2L^\eta h_{X_i}(L)$。相邻倍率的系数差除以 $r_i$ 至多 $C L^\eta$，连到 $L=q_i$ 即有 $|c_i|/r_i\le C q_i^\eta$，更大带用普通范数。不能把无权纪录的定义域直接改为 (2)，该区域对所需换元不封闭。

## 接回全正虚度证明

下列步骤均以 (4) 为归一，故各共同能量图和相位模可在撤去磁主项之后读取。沿用 07 [实紧段稿强紧性的输入][sector]，只说明变参费用。

* **角频与定宽列。** 06 真管取 $b_0=N^{-4}, b_1=N^4$，由 (3) 半径至多 $C N^6$。t16x [多对数端点][radius]的终端幂据此固定。原轴两侧用 t16v [条带磨光][soften]、08 [撤平均](average.md)与[双锥](pair.md)。真空腿的共同负图及其推进模用 (4)，固定阶误差仍有严格 $q$ 负幂。用[两支磁词 (1)–(4)](half.md)时可指定任意 $N^{-K}$，多对数损失只在有 $q$ 幂裕量的地方支付，最后撤平均只用 (4)。06 [后缀 (1)][scan]及 07 [混合剖面 (5)][shape]的输入长度尾，由 $\sqrt d\,q\ge q N^{-\sigma_0/2}$，在 $\Lambda>q^{-1/2}$ 处有 $e^{-c\sqrt{dq}}$ 乘固定多项式的上盖。实磁点部分按原稿先取余弦近似。故角平均及定宽列消失仍成立。
* **变宽段。** 在[分块稿](sparse.md)取 $\epsilon$ 充分小，$0<\sigma_0<\min(\epsilon,1/4)$。将 11 [接合 §8][glue]的起点改为 $Y_0=N^{1+\epsilon}$，仍取 $r=Y N^{-\kappa}$，$1/2<\kappa<1-1/(2p)$。总窗 (9) 保持 $r_0=N^{1-\kappa}$，不随起点改变。故 $R_*\asymp N^\kappa$、$b_0=k_0^2/(6R_*)$、$b_1=3R_*$ 如前。由 (3)，真管的纵长 $T\le C_J d_-^{-1}N^{1+\kappa}/k_0^2$。于是
$$
      \frac{r T}{Y^2}\le
                   C_J k_0^{-2}N^{\sigma_0-\epsilon}=o(1).          \tag{5}
$$
    对 $Y\ge Y_0/2$ 及任意固定多对数上端，原 (12) 仍给整个 $-6\le s\le S$ 双向管的严格类空。另一段只要 $|\theta|\lesssim N^{-\kappa}$。t16v [对楔图 (1)–(3)][tomita]在 $D\le C N^\kappa$ 的 $k$ 复延拓中，固定复半径的变换后 $|k|\le C' N^\kappa$，仍有上述分母下盖。对 $k$ 求增长阶导数时整份分式先取一次复邻域上界，再用 Cauchy，故小 $d$ 只付一次 $d_-^{-1}$，不使高斯平顶所需次数多出 $N$ 的幂。其余几何、固定精度和实边交换原样。11 §4.3 的同侧小窗保持固定纵支撑。按原两组删区合并时定宽端取到 $2Y_0$，变宽端保留至 $Y_0/2$，交接处按 t16v [两组投影 (1)][join]留半档，不要求跳宽处的两块直径可比。
* **联合读数。** 给定固定精度，先以固定实紧支横卷积代替锐高通，在 $b$ 的一枚固定正紧段上用 (3)，半径 $O(N^{1+\sigma_0})=o(N^{3/2})$，这时 t16x [截尾 (1)–(2)][tail]仍给[分块稿 (1)](sparse.md#几何与命题)。给 (2) 的测试用 07 [菱形 (1)–(8)][diamond]及 t16x [单纵窗][bank]。先保留平滑横频窗，用同一份波取全表配对。实边误差对给定 $A_0$ 可选任意 $q$ 负幂，主项为 $C q^{-\nu}\exp(Cn)$，覆盖数 $n=o(N)$。因此有 (2) 的指数精度。锐横频可用[缝外稿 (3)][outside]所用的 sinc 台阶，横向支撑 $O(N)$，总变差多项式于 $N$，付任意略小的 $\nu$ 即可，锐截误差只在表合并后付一次。也可先对每份固定横卷积作全表估计，最后以统一普通范数去近似。由[分块稿 (3)](sparse.md)得到所需实投影。按 07 [条带 (1)–(5)][slab]及 06 [双模 (1)–(6)][compact]得强紧。

最后沿用[实紧段稿的实局域与实轴余项][sector]，在 07 [剖面 (1)–(7)][shape]中先固定内移及磨光宽度，$q$ 负幂压过各固定多对数，再沿原有图阶去磨光。由 11 接触和 t16x 同伦得到极限真实盘实性。磁偶极的矛盾只用 (4) 与强紧，不再取参数极限。故 $q^\eta r_{X,q}(d)\le C H_*(d)$。在频率一的切线上按低质量阈值逐次减半比较最佳系数，尾和至多 $C H_*(d)(L/q)^\eta$。起点由分子规范有共同上盖，极限系数在每个固定实 $d$ 与 07 的唯一读数相同，给 (1)。

**边界。** 只得到某个正的对数宽度。没有证明 $d=q^{-c}$ 时的同一结论，亦不由 (1) 给 $d=0$ 的磁位置核或真实系数。中段若仍按同一张联合表付完整面积费用，(5) 的起点不能照搬。

[sector]: ../../20261211-ising-c4-07-radial-comparison/pole/sector.md
[tube]: ../../20261211-c4-06-exterior-response/jet/below.md
[chart]: ../../20261211-c4-06-exterior-response/jetcheck/chart.md
[energy]: ../../20261211-ising-kac-fold/mirror/energy.md
[slit]: ../../20261211-c4-06-exterior-response/jet/slit.md
[bank]: ../../20261211-ising-kac-fold/mirror/bank.md
[radius]: ../../20261211-ising-kac-fold/modular/radius.md
[soften]: ../../20261211-tangent-uniqueness/harnack/rotation/soften.md
[scan]: ../../20261211-c4-06-exterior-response/jet/scan.md
[shape]: ../../20261211-ising-c4-07-radial-comparison/pole/profile.md
[glue]: ../../20261212-ising-11-scale-rigidity/glue.md
[tomita]: ../../20261211-tangent-uniqueness/shell/ground/tomita.md
[join]: ../../20261211-tangent-uniqueness/shell/ground/join.md
[tail]: ../../20261211-ising-kac-fold/mirror/tail.md
[diamond]: ../../20261211-ising-c4-07-radial-comparison/pole/diamond.md
[outside]: ../../20261211-conformal-locality/light/exterior.md
[slab]: ../../20261211-ising-c4-07-radial-comparison/pole/slit.md
[compact]: ../../20261211-c4-06-exterior-response/jet/compact.md
