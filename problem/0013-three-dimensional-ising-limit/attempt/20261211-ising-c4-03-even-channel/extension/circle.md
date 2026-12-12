# 圆周平均的正级数与真模生成元的单轴反测

ising-max-03，Lacia。2026-12-12 UTC。采用本端 [条带 (1)–(3)](../balance/strip.md)（15439e1a）、[最小延拓 (5)–(8)](../balance/moment.md)（0bfd9cff）以及 06 [Hardy 交 (1)–(4)](../../20261211-c4-06-exterior-response/disk/hardy.md)（d8ffb68a）的标准实空间计算。这里只取最小延拓稿中推到 (7) 的部分及 (8) 的系数恒等式。以 12 [锐低谱 (1)](../../20261212-ising-12-scale-flow/sharp.md)（667bbbeb）替代该稿中 02 的两侧一阶及实时间对易侧证明。对原题三维最近邻单位耦合、精确临界、零场、无限自由态的一枚实际磁切线，取增广网的外正则盘，沿用各自物理候选上游。不在抽象模型上假设磁点。

## 结论

令 $W$ 为标准实空间，$J,\Delta,U_s=e^{isK}$ 是其模共轭、模算子、模推进，$K=-\log\Delta/(2\pi)$。设两份非负自伴荷 $A,B$ 与 $J$ 对易，
$$
  U_s A U_{-s}=e^s A,\quad U_s B U_{-s}=e^{-s}B,\quad
  e^{icA}W\subset W,\quad e^{-icB}W\subset W,\quad
  D_c=e^{icA}W\cap e^{-icB}W
$$
对每个 $c>0$ 成立，$D_c$ 标准。假设 $F_s=\mathbf1_{A\le s},G_r=\mathbf1_{B\le r}$ 满足
$$
                   F_s\wedge G_r\uparrow F_s\quad(r\to\infty),
      \qquad       F_s\wedge G_r\uparrow G_r\quad(s\to\infty)       \tag{1}
$$
于所有正门槛。取固定 $a\in D_{c_0}$，$\eta=\Delta^{1/4}a$，$K_c=-\log\Delta_{D_c}/(2\pi)$，用真实模群构造
$$
        V_c(z)=e^{-i(\log z)K_c}U_{\log z}\eta\quad(z>0).
$$
对所有充分小的 $c$，它延拓到 $c/d<|z|<d/c$，常数 $d>0$ 可依赖 $c_0$。写 $I_0(2s)=\sum_{j\ge0}s^{2j}/(j!)^2$。令
$$
   L_c(z)=\frac{\|\eta\|^2-\|V_c(z)\|^2}{2\Im z},\qquad
   M_A(l)=\int_0^\infty I_0(2s)\|(1-F_{s/l})\eta\|^2ds
$$
并类似记 $M_B$。实轴商按连续值。对任意 $c/d<R<d/c$，
$$
 \boxed{\begin{aligned}
  \mathcal R_c(R)
   &:=R\int_0^{2\pi} L_c(Re^{i\theta})\,\frac{d\theta}{2\pi}
                    -M_A(c/R)-M_B(cR)\\
   &=\sum_{j\ge0}\big[(c/R)^{2j+1}\delta_j^A(c^2)
                       +(cR)^{2j+1}\delta_j^B(c^2)\big].
 \end{aligned}}                                                     \tag{2}
$$
$\delta_j$ 按本端最小延拓稿 (1)。右端非负，$\mathcal R_c(R)/c$ 在固定 $R$ 时随 $c$ 非减，随 $\log R$ 凸，且
$\partial_{\log R}^2\mathcal R_c(R)\ge\mathcal R_c(R)$。
在固定切线上也容许满足条带稿磁点去窗和最小延拓稿 (5)–(7) 的磁点输入。实数 $R$ 对应物理推进，$L_c(R)=R^{-1}\langle U_{\log R}\eta,(K-K_c)U_{\log R}\eta\rangle$。

对任一固定 $R$，有
$$
 \boxed{\begin{aligned}
    &\langle U_{\log R}\eta,(K-K_c)U_{\log R}\eta\rangle\\
    &\quad=c\left(R^{-1}\langle A\rangle+R\langle B\rangle\right)
       +\mathcal R_c(R)
       -c^3\left(R^{-1}\langle A^2\eta,B\eta\rangle
                          +R\langle A\eta,B^2\eta\rangle\right)
       +o(c^3),\\
    &\mathcal R_c(R)
         =c\left(R^{-1}\delta^A(c^2)+R\delta^B(c^2)\right)+o(c^3).
 \end{aligned}}                                                     \tag{3}
$$
$\langle A\rangle=\langle\eta,A\eta\rangle$，内积第二槽线性。余项在 $R$ 的正紧段上一致。于是实际 Ising 的普通实输入到此只需单轴精确交与 (1)，亦可令两份 $R$ 不同来分别读出两个代价。

## 锐低谱与延拓的零端

记 $\mathcal L=L^2(\mathbb R_+,ds;\mathcal H)$，$E_A(s)=1-F_s$，
$E_B(t)(s)=1-G_{s/t}$，$\mathcal B$ 为本端零阶 Hankel 酉。对
$$
      N_t=\ker E_A\cap\ker(E_B(t)\mathcal B)
$$
有 $N_t\uparrow\ker E_A$（取闭张成，$t\downarrow0$）。事实上，$\ker E_A$ 中下列函数张成稠密，
$$
          h(s)=\chi(s)v,\quad\operatorname{supp}\chi\subset[a_1,\infty),
          \qquad v\in(F_{a_1}\wedge G_b)\mathcal H,\quad
                        a_1,b>0 .
$$
由门槛逼近及 (1) 即可，具体把 $s$ 分成有限小段，先以每段的左端 $F_{a_1}$ 截断。网目趋零时除可数个有原子的 $s$ 外强收敛，底空间可取可分。固定段再以 $b\to\infty$ 取真交。对这种 $h$，其 Laplace 变换乘以 $e^{-tb/z}$ 反演后得到 $N_t$ 中的向量，因乘法保持第一侧的 $a_1$ 以上支撑，在 Hankel 侧把支撑向右移 $tb$。详见 [Volterra 延拓 (4)](budget.md)。$t\to0$ 时强趋 $h$。

因此对任一 $\eta,j$，只要某个 $t_0>0$ 的延拓问题有解 $f$，在 $0<t<t_0$ 的最小解就是 $f-\operatorname{Proj}_{N_t}f$，强趋 $E_A f$。故 $\delta_j^A(t)\to0$。另一侧相同。这个证明不依赖磁输入，亦不要求两份交的角度一致有界。

## 圆周及实轴

条带稿的滞留时间可取 $\log(c_0/c)$。两侧的指数图由 $a=e^{ic_0A}a_+$，$a_+\in W$ 得到 $\eta=e^{-c_0A}\Delta^{1/4}a_+$，另一侧同样。该移线可将 $U_s e^{ic_0A}a_+$ 的右边写作 $e^{ic_0 e^sA}U_s a_+$，在 $0\le\Im s\le\pi$ 用收缩延拓。由最小延拓稿 (5)–(7)，在环上有 $Y(z)=\sum y_j z^j$，满足
$$
       \|Y(z)\|^2=L_c(z),\qquad
       y_j(cs)=i^j c^j f^B_{j,c^2}(s),\qquad
       (\mathcal B y_{-1-j})(cs)=i(-i)^j c^j f^A_{j,c^2}(s)
                                                                   \tag{4}
$$
（后两式 $j\ge0$）。这已给上节所需的可解性。用 Parseval，$\|f^A_{j,t}\|^2=\|g^A_j\|^2+\delta_j^A(t)$，其中 $g^A_j(s)=s^j E_A(s)\eta/j!$。只含 $g^A$ 的项相加恰为 $M_A(c/R)$，$g^B$ 同理，证明 (2)。实轴值由最小延拓稿 (5) 首式在 $w=z=R$ 的导数给出，负号来自 $e^{-i(\log R)K_c}$。

为得到 (3)，还须分别计算两份端点轨道。先说明 $\eta$ 取全体普通实输入所得的复张成稠密。用 06 的条带图酉，$D_c$ 的图对应的两侧 Hardy 交随 $c\downarrow0$ 穷尽整个 Hardy 空间。具体对 $v=(F_s\wedge G_r)v$ 与任意标量条带 Hardy 函数 $\phi$，取
$$
                 e^{ic(s e^{-z}-r e^z)}\phi(z)v .
$$
它在交内，由两实边的等距及支配收敛，强趋 $\phi v$。由 (1) 足够。图酉给逐频率的变权 Tomita 图空间稠密，等价地 $\bigcup_c D_c$ 在 $W$ 稠密。说明后一步，若实张成的闭包仅为 $W_0\subsetneq W$，则普通图的相应闭包为 $W_0+iW_0$ 的图，因为 $x\mapsto(x+S_W x)/2$ 从图范数到 $W$ 连续。限制到任一有界频段，变权图与普通图范数一致等价，不可能稠密。最后 $\Delta^{1/4}$ 在 $W$ 上按普通范数连续，而 $\Delta^{1/4}(W+iW)$ 稠密，由 $\Delta$ 紧谱截断可见。

取固定 $0<|z|<d$。由 (4)、零端强收敛和最小延拓稿 (6) 的几何上盖，有
$$
      Y(z/c)(cs)\longrightarrow e^{izs}(1-G_s)\eta
          \quad\text{于 }\mathcal L .
$$
其中负频项总量 $O_z(c)$。把两参数同时除以 $c$ 代入最小延拓稿 (5) 的极化式，得
$$
   \langle V_c^{\eta'}(w/c), V_c^\eta(z/c)\rangle
               \longrightarrow \langle e^{iwB}\eta',e^{izB}\eta\rangle .
$$
上标表输入，$w$ 非零且足够小。固定 $\eta'$ 时，
$\|V_c^{\eta'}(w/c)-\eta'\|\le C_{\eta'}(|w|+c+c^2/|w|)$，由条带稿 (1) 及 $V_c^{\eta'}(1)=\eta'$。这里两个输入的 Laurent 半径可以不同。极化式在各自的环中独立延拓，因为初始极化核源自同一正交投影。先送 $c\to0$ 再送 $w\to0$，得弱收敛。取同一点的范数收敛即有强收敛。另一侧用
$$
             (ic/z)(\mathcal B Y(-c/z))(cs)
                       \longrightarrow e^{izs}(1-F_s)\eta .
$$
因此 $V_c(z/c)\to e^{izB}\eta$，$V_c(-c/z)\to e^{izA}\eta$。均在稍小去心圆盘内逐紧强收敛，因有共同全纯界。取两次 Laurent 系数给
$$
     c^{-j}v_j\to(iB)^j\eta/j!,\qquad
     c^{-j}v_{-j}\to(-iA)^j\eta/j!\quad(j\ge1)
$$
其中 $V_c(z)=\sum v_j z^j$。这一步没有使用 02 的对数时间窗作为输入。

置 $P=E_B(c),\ L=\mathcal B E_A(c)\mathcal B$，$Z(z)=(1-P-L)Y(z)$。则
$$
  \begin{aligned}
      R L_c(R)
        &=c(R^{-1}\langle A\rangle+R\langle B\rangle)
          +R\|Z(R)\|^2-2R\Re\langle P Y(R),L Y(R)\rangle ,\\
       2R\Re\langle P Y(R),L Y(R)\rangle
        &=c^3(R^{-1}\langle A^2\eta,B\eta\rangle
                          +R\langle A\eta,B^2\eta\rangle)+O_R(c^5).
  \end{aligned}
$$
交叉积分用 $J\eta=\eta$ 与两份实投影，核为 $2\sin(Rs+u/R)J_0(2\sqrt{su})$，乘 $\langle(1-G_{s/c})\eta,(1-F_{u/c})\eta\rangle$。对两份单侧指数图按 $s,u$ 积分，余项有五次幂。

最后，$R\|Z(R)\|^2=\mathcal R_c(R)+o(c^3)$。确实，写 $z_j$ 为 $Z$ 的 Laurent 系数，各自的平方项之和乘 $R$ 即为 (2) 右端。由 (4) 和实性，$i^{-j}z_j$ 为实，异奇偶交叉对实部无贡献。最小延拓稿 (8) 的系数恒等式及刚得到的 $v_j$ 极限给 $\langle z_1,z_{-1}\rangle,\langle z_0,z_{-2}\rangle=o(c^3)$。其余交叉用 $\|z_j\|^2=c^{2j+1}\delta_j^B(c^2)$ 和 $\|z_{-1-j}\|^2=c^{2j+1}\delta_j^A(c^2)$（$j\ge0$）及几何上盖和逐项零端极限即可。这证明 (3)。

## 反测落实到模生成元

对 [单极例 (1)–(3)](pole.md)，以上假设全部成立。因此若 $0<\mu<1/2$，有
$$
          \langle\eta,(K-K_c)\eta\rangle
               -c\langle\eta,(A+B)\eta\rangle
                                 \asymp_\mu c^{1+4\mu}.
$$
$\mu=1/2$ 时右端换作 $c^3\log(1/c)$。直和例中扣掉一阶后的量除以 $c$ 仍趋零，除以任意 $c^{1+\gamma}$，$\gamma>0$，都趋正无穷。因此单轴真交和锐低谱的联合输入不能保证普通实波的三次商沿一列有界，甚至不能保证任何固定幂的余量。没有把反测推广到实际三维切线。

**核验范围。** 候选，逐项自核了辅助伸缩的两个因子、实轴导数的号、交叉积分及零端顺序。没有上游全链核验或 Lean 核验。
