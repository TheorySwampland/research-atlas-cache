# 两个真实出口在整条切线和无穷切面上的抵消

采用[盒外并合的两出口恒等式 (1)](two-exit-merger.md)。$L$ 为内盒半径，$s=|D|\asymp (L+1)^2$ 为跨边数，$2\le L\le c_0R$，其中 $c_0$ 留两窗的法向缓冲。对正、负两条面对角先作差；在同一面元，将所有无序出口对或者仅将两个相对象限类的出口对合在一起。两种选法记作 $F=\mathrm{all},\mathrm{opp}$。令 $V_F(x;y,z)=\sum_{\{e,f\}\in F}\Delta U(T_{ef})$。两类相对象限单列时，仍沿用 $S_{\nearrow}\le0,S_{\searrow}\ge0$ 的取向。

不依赖近根接通率，有下列统一上界，其中 $\delta_R=\chi_R/R^2$，$\gamma\omega$ 是原切面源权：
$$
 \begin{aligned}
 \gamma\sum_{y,z,x}\omega_{yz}|V_F(x;y,z)|&\le C e^{-c s}R\delta_R,\quad
 \gamma\sum_{y,z,x:\ x_2=j}\omega_{yz}|V_F(x;y,z)|
       \le C e^{-c s}\delta_R\qquad(j\in\mathbb Z),\\
 \gamma\sum_{y,z,x:\ |x|_\infty\ge T}\omega_{yz}|V_F(x;y,z)|
       &\le C e^{-c s}R\chi_R/T^2\qquad(T\ge C_0R).
 \end{aligned}                                                        \tag{1}
$$
在磁端切向投影之间的整个走廊 $z_q<x_q+1/2<y_q$，还可逐点取负部并保持所有法向、切向高度：
$$
       \gamma\sum_{y,z}\omega_{yz}\sum_{x\ {\rm in\ corridor}}
                   [V_F(x;y,z)]_-\le C e^{-cs}\delta_R .              \tag{2}
$$
将每一对出口与其全部镜像合组，(1) 还允许先按组取绝对值；(2) 在 $F=\mathrm{opp}$ 时也可先按组取负部。

## 外部四点矩与两个磁腿的不同格差阶数

记 $w_{ef}=\langle P_x\sigma_i\sigma_j\rangle_B$。在两出口公式中将 $\kappa_{4,H}$ 展为完整四点矩、真空乘积和两项交叉缩并。对每个镜像轨道，真空项随 $w$ 的单镜反号而严格消失，因为 $G_H(u,v)$ 在共同反射下不变，$G_H(y,z)$ 固定。完整四点矩剩下局部乘积 $\sigma_u\sigma_v$ 的双奇投影；两交叉缩并则要求两条单磁腿的字符互补，总字符为 $d=11$。

令 $o_0$ 为面元的腔内代表，$l\asymp R$ 于固定倍率切盘，$l\asymp |x|_\infty$ 于其外，$a_l=\chi_l/l^3$。在[双镜正展开与对称删边界 (2)](sparse-merger-boundary.md)中，对每个非零字符分子先恢复切断的全部跨边，未归一化的断图分子至多是原图分子的 $e^{-b s}$ 倍。用于四点矩，只需 $Q_B=Z_BZ_H/Z_G$ 的一份，另一份 $Q_B\le1$。两个局部标记各距 $o_0$ 至多 $C(L+1)$。沿腔内两条路径改为四色幅度，逐色翻边把标记移至 $o_0$。两枚近标记的字符之和为 $d$，它们是 $(0,d)$ 或 $(q,n)$；在 $o_0$ 站两组奇偶相差 $1111$，可统一取 $Y_0(o_0)Y_d(o_0)$。这一步的局部正权比和逆像数合计只需 $e^{C(L+1)}$。在交叉缩并上分别对一枚近标记作同样的移根。至多 $O(s^2)$ 对出口，$|w_{ef}|\le2$，故全部损失可吸入 $C e^{-c s}$。这里的 $Y$、$Y_d$ 符号约定与[原面元双镜分解](compact-shear-bridge.md)相同。

两条交叉腿合计的格差阶数为二，所以绝对值上盖是 $C e^{-cs}a_l^2/l^2$。完整四点矩的正分子则由所有远端色对 $(0,d),(d,0),(q,n),(n,q)$ 的和上盖。把两个远端分别放到相对的左下、右上腔，以各自腔代表为准；这四个分子恰为原单位面元在这样放置下的正剪切（差固定因子）。沿真正法向面折叠，条件奇域与偶域独立，域的 FKG 将每个非负异号腿与普通腿的联合读数上盖为边缘核的乘积。原面元每项的异号腿是法向相差一格的普通磁核之差，普通腿是相邻两层的核之和。[原切口的两腿估计](cut-current-pairing.md) 于是四点矩部分至多 $C e^{-cs} a_l^2/l$。在远壳上，两远端的法向深度仅 $O(R)$；法向一步差利用磁核关于法向偶，从深度零的中心对称步起逐层加二阶格差，得 $C R a_l/l^2$。全段离两端的切向距离始终 $\gtrsim l$。即使切向被独立反射到另一侧，各坐标至面元的绝对距离也保持。这给远壳改进为 $C e^{-cs} R a_l^2/l^2$。

乘 $\sum\omega\asymp R^4/\chi_R$。对全盘计 $O(R^2)$ 个面元、对整条切线在同一盘仅计 $O(R)$ 个；外壳相应为 $O(l^2),O(l)$。用 $a_l\le C\delta_R/l$ 作二倍壳求和，得 (1) 的两行。交叉缩并在任何子集上的绝对费用同时至多 $C e^{-cs}\delta_R$。

## 走廊内的符号与增长条带的绝对精度

在走廊内，将外端 $z,y$ 分别放入左下与右上腔。取正腔为右上，在 $(0,q,n,d)$ 次序下，左下自旋系数为 $(1,-1,-1,-1)$，右上的系数为 $(1,1,1,-1)$。每个互补色对给同一个系数 $-1$。对 $F=\mathrm{opp}$，在每个出口轨道中选代表使内端为左下及右上，$w_{ef}\ge0$，外侧两出口也在这两个腔。外部出口对投影为 $d$ 后，四项均取系数 $-1$；和两磁端的系数相乘全正。故每组的四点矩部非负。

对 $F=\mathrm{all}$，记 $J=\sum_{(i,u)\in D}\sigma_i\sigma_u$。所有四点矩部除去共同的 $o^2Q_B^2$ 正因子后正是 $\langle P_x\sigma_y\sigma_z J^2\rangle_{B\otimes H}/2$。重复边在 $J^2$ 中乘了 $\langle P_x\rangle_B=0$。一跨边不能跨方格的两道镜面（否则两端同轨道而盒对镜不变），所以每个边轨道对 $J$ 给 $4\sum_\alpha Y_\alpha(i^\#)Y_\alpha(u^\#)$。它的系数全正，$J^2$ 也一样。近端 $P_x=-8Y_0(o_0)Y_d(o_0)$、远端两标记每项给上述 $-1$，故这个完整四点矩部仍非负。两种 $F$ 的负部均被交叉缩并的绝对费用压住，得 (2)。

对 $F=\mathrm{all}$，还能把正部逐面元同**原物理剪切本身**比较。在走廊内有
$$
 [V_{\rm all}(x;y,z)]_+\le (o/\beta_c)^2(\cosh\beta_c)^{-s}
                              \langle P_x\sigma_y\sigma_z\rangle_G.      \tag{2a}
$$
确实，取外图两份独立副本 $H_1,H_2$，上下磁端各放一份。交叉缩并之和正是 $\langle P_x\sigma_y^{(1)}\sigma_z^{(2)}J_{B,H_1}J_{B,H_2}\rangle$ 乘共同正因子。重复边因 $\langle P_x\rangle_B=0$ 消失。两个 $J$ 的同色展开系数非负，原走廊的两个外端字符符号再次与 $P_x$ 相消，故交叉缩并非负。对完整四点矩部，在原图逐项展开所有过界键，
$$
 \langle P_x\sigma_y\sigma_z\rangle_G=Q_B\sum_{k\ge0}
      \frac{\beta_c^k}{k!}\langle P_x\sigma_y\sigma_z J^k\rangle_{B\otimes H}.
$$
每一系数均由同一四字符正展开给出非负值。取 $k=2$，再乘 $(o/\beta_c)^2 Q_B$，恰为两出口公式的完整四点矩部。在真空高温图展开中可以让每条过界键皆偶并独立取其 $\cosh\beta_c$ 权，故 $Q_B\le(\cosh\beta_c)^{-s}$。合并即得 (2a)。尽管两个单列扇区可各有发散读数，它们及其余象限合回的正部，在整个走廊至多承担原非负通量的一个表面积指数小比例。

在[原非零接触记录的宏观切盘](two-exit-merger.md)，每枚面元上两个定号扇区各占至少 $c e^{-Cs}\delta_R$，这是该文 (2) 的逐面元下界。切盘的两号抵消于是有定量比值
$$
 \left|1-\frac{S_{\searrow}}{-S_{\nearrow}}\right|
                      \le C e^{C(L+1)^2}/R .                            \tag{3}
$$
例如对任意 $\eta>0$ 可取充分小 $b_\eta>0$，使 (3) 在预置 $2\le L\le b_\eta\sqrt{\log R}$ 为 $O(R^{-1+\eta})$，包括弱分支先前的 $L_R$（取足够小的系数）。对称号的整面各份可有红外发散，(3) 特指同一有限切盘。

取 $L=b\sqrt{\log R}$，$b>0$ 固定充分小。存在固定 $\tau>0$，使 $|x_2|\le R^\tau$ 上**两项相加再逐面元、逐源取绝对值**的全无限条带为 $o(1)$，由 (1) 的逐线界取 $\tau$ 即得，两种 $F$ 同时成立。另一方面，每条这样的线穿过中央切盘有 $\asymp R$ 枚面元。对 $F=\mathrm{opp}$ 单列每个扇区，保留原窗及各整条线，每条线的幅度至少 $c e^{-Cs}R\delta_R\gtrsim R^{1/6}$，最后缩小 $b$ 并用 $\chi_R\gtrsim R^{4/3}$。单列绝对尾沿一条线收敛，因为两条普通磁腿的包络为 $C/l^2$。若专取弱分支的 $L_R=b\sqrt{\log(1/\delta_R)}$，条带宽也可取 $\delta_R^{-1/2}$：每条线的幅度仍按同一计算发散，条带合并费用至多 $C\sqrt{\delta_R}$。

## 每个定号出口扇区的红外系数

固定合法的 $R,L$ 后，令切盘截断半径 $T\to\infty$。$A_c=\lim |v|_2G(v)>0$ 的正 Coulomb 分支上，记 $S_{\nearrow}(T),S_{\searrow}(T)$ 为上述两个真实扇区在 $|x|_\infty\le T$ 上的原 Ward 读数。有
$$
 \lim_{T\to\infty}\frac{-S_{\nearrow}(T)}{\log T}
 =\lim_{T\to\infty}\frac{S_{\searrow}(T)}{\log T}
 =4\pi\gamma o^2 A_c^2\Big(\sum_{y,z}\omega_{yz}\Big)
       \sum_{\{e,f\}\in\nearrow} w_{ef}h_L(u)h_L(v)>0.                 \tag{4}
$$
$h_L$ 是带 $Q_B$ 的[穿孔单磁腿比值](two-exit-merger.md)。这里用[原图任意固定近根的接通估计 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)，它的有限磁端版本在两个分支均一致于远端相对间距。对固定 $L$ 条件于所有跨边皆空的概率有严格正常数下界，条件律给原穿孔流。将面元移至原点，故即使 $y-z$ 固定、两窗一同移远，穿孔并合率也趋一。单源删边比值及普通有限平移比再给
$$
 Q_B^2\kappa_{4,H}(u,v,z,y)=-2 h_L(u) h_L(v)G(x)^2(1+o_{R,L}(1)),
 \quad |x|_\infty\to\infty .
$$
右侧 $x$ 取切面两个整数坐标在过原点的坐标平面上的嵌入；物理高度和层偏移因 $R,L$ 固定只差有限平移。两镜反射交换两扇区，$w$ 反号、$h_L$ 不变；至少一对角部出口有严格正的 $w$。对 $\sum_{|x|_\infty\le T}G(x)^2\sim 2\pi A_c^2\log T$ 求和得 (4)。

一般分支上，两扇区在整面能否分别绝对求和，当且仅当 $\sum_j\delta_{2^j}^2<\infty$。确实，上述等价仍以 $G(x)^2$ 表示。由 MMS 的轴向上下盖，平面磁平方和与 $\sum_j [2^jG(2^jq)]^2$ 同敛散。$\delta_{2^k}$ 下盖 $c\,2^kG(2^kq)$（在一范数至多 $2^k$ 的立方子盒上取质量）；由二倍壳上盖，它又至多为 $C\sum_{j\le k}2^{-2(k-j)}2^jG(2^jq)$ 加 $O(2^{-2k})$，其中可将轴距缩去固定二倍因子再重标 $j$。可和核的 $\ell^2$ 卷积界给判据。当平方和发散时，以 $\sum_{|x|_\infty\le T}G(x)^2$ 代替 $\log T$，(4) 的共同系数相应除以 $2\pi A_c^2$，即只保留一般分支也定义的 $2\gamma o^2(\sum\omega)\sum_{\nearrow}w_{ef}h_L(u)h_L(v)$。

因此正分支上从任意有限半径向外，两真扇区都有无穷质量，按同一面元取向差后一致服从 (1) 的可和尾。沿 $T\ge C_0R$、$e^{-cs}R\chi_R/T^2\to0$ 的尺度，这整个外区的绝对 Ward 费用为 $o(1)$。内盘的四点矩正部和其余出口仍须共同给出既定接触的阶一值。
