# 实时间奇磁窗的一次响应

## 1　归一和结论

沿用[穿孔平方重权](nulltrace.md)的切线、输入和候选状态，以下估计本身不需要荷。写 $\pi$ 为真面律，$q(s)=g(s)^2$ 为真空两点，$H$ 为正时间生成元。取两个面心 $y_1=0,y_2=e_1$，$D_s^i$ 为以 $y_i$ 为中心半宽 $s$ 的零面方片。令
$$
  r\downarrow0,\qquad K=\log(1/r),\qquad
     u_i=D_{4rK}^i,\qquad a=32rK,\qquad B\ge100 .
$$
$u_i$ 也表示片内记录。取[清洁磁窗][mark] $Y_{s,i}$，中心 $(y_i,s/2)$、半宽 $s/16$ 的光滑概率窗除以 $g(s)$，可取水平与竖直的乘积型。**共用** $Y_B=Y_{B,1}$，写
$$
  m_B(\xi)=E[Y_B\mid\xi],\qquad
  b_i(\xi)=\Gamma_\xi(Y_{a,i},Y_B),\qquad
  \pi_i=\frac{b_i\pi}{E_\pi b_i},\qquad
  \pi_{12}=\frac{b_1b_2\pi}{E_\pi b_1b_2}.
$$
令 $X_{r,i}$ 为 $D_r^i$ 中光滑面概率窗除以 $g(r)$。记 $C_{r,i}=\mathrm{clip}_{[-K^4,K^4]}(X_{r,i})$，$M$ 为乘法算子，取
$$
 A_i=\frac1{2\mathrm i}\int_{-K}^K t e^{-t^2}
      e^{\mathrm i rtH} M_{C_{r,i}} e^{-\mathrm i rtH}\,dt .
$$
这是实反对称算子，范数至多 $C K^4$。实性用零面复共轭及 $t\mapsto-t$。由真空局域性它紧支在 $u_i$ 内。在固定 $u_i$ 外全部记录 $e$ 后，记其在 $\mu_e=\pi(du_i\mid e)$ 纤维的表示为 $A_{i,e}$，置
$$
    d_i(e)=\langle1,A_{i,e}m_B\rangle_{\mu_e},
            \qquad z_i(\xi)=\frac{d_i(e)}{b_i(\xi)} .
$$
内积取第二槽线性。反对称性使 $m_B$ 可逐纤维减常数。

存在统一 $\delta>0$，各处可缩小，对小 $r$ 和任意以上 $B$，
$$
 \begin{split}
    &\|z_i\|_\infty\le C K^4,\qquad
    \|z_i-E[z_i\mid D_{\sqrt r}^i]\|_\infty\le C r^\delta ,\\
    &-\overline z_i:=-E_{\pi_i}z_i\asymp
       \frac r a\frac{g(a)}{g(r)}\gtrsim K^{-2},\\
    & E_{\pi_{12}}[z_1z_2 F]
            =\overline z_1\,\overline z_2\, E_{\pi_{12}}F
                           +O(r^\delta) E_{\pi_{12}}|F| .            \tag{1}
 \end{split}
$$
这里 $F$ 是两片 $D_{r^{1/3}}^i$ 之外的任意有界有号读数。特别
$$
  E_\pi[d_1d_2]\gtrsim K^{-4} E_\pi[b_1 b_2],\qquad
  E_\pi[b_1 b_2]\asymp \frac{a^2}{g(a)^2} B^{-3}                  \tag{2}
$$
在 $q(1)=1$ 的单位下。两次取平均用的均是**一次**协方差重权。无需假定 $d_i$ 在每张面上同号。

## 2　真空测出单槽的符号

$E_\pi d_i=\langle1,A_i m_B\rangle$。把 $Y_B$ 的水平归一窗记为 $Z_B$，包含 $1/g(B)$，竖直概率密度记为 $\psi_B(s)$。于是 $m_B=\int\psi_B(s)e^{-sH}Z_B\,ds$，从而
$$
 E_\pi d_i=-\tfrac12\int_{-K}^K t e^{-t^2}\int\psi_B(s)
      \langle C_{r,i},\sin(rtH)e^{-sH}Z_B\rangle\,ds\,dt .        \tag{3}
$$
即使用极大的 $B$ 也要保持误差相对于同一个磁臂小。对 $s\in\operatorname{supp}\psi_B$ 有
$$
 \begin{aligned}
 \|e^{-sH/4}X_{r,i}\|_2&\le Cg(B)/g(r),\\
 \|e^{-sH/4}(X_{r,i}-C_{r,i})\|_2
                         &\le C e^{-cK^8}g(B)/g(r),\qquad
 \|Z_B\|_2\le C.
 \end{aligned}                                                     \tag{4}
$$
第一式由反射二点，末式由面内可积。中式用[无场相对混合 (2),(4)][bare]和全尺度磁臂比较，把小窗与距它 $s/4$ 的整面分开，中心化小窗 $T$ 在该远面的预测上确界至多 $C(g(B)/g(r))E|T|$。此处 $T=X_{r,i}-C_{r,i}$ 为奇，面方差统一有界，由 Wick 上盖得所示尾估计。相对混合先作用于有界柱，再由单调类与截断给上述预测。

用 (4) 与谱定理，在 (3) 内先将 $C_{r,i}$ 换回 $X_{r,i}$，再将正弦换成 $rtH$。两步总误差至多
$$
  C\frac{g(B)}{g(r)}
       \left(e^{-cK^8}\frac r B+\left(\frac r B\right)^3\right),
$$
因为在 $3s/4$ 的热核上分别用 $|\sin x|\le|x|$ 和 $|\sin x-x|\le C|x|^3$。对主项有
$$
       \langle X_{r,i},H e^{-sH}Z_B\rangle
                         \asymp \frac{g(B)}{B g(r)}>0 .
$$
事实上 $q$ 由反射谱表示单调凸，$-q'(d)\asymp q(d)/d$。上盖用 $d/2$ 处割线，下盖用固定大倍数 $Ld$ 处割线并取 $q(Ld)\le q(d)/2$，均由[真面稿第 3 节](vertex.md)的两幂界。旋转不变把竖直负导数化为 $-q'(d)s/d$，这里所有点对的 $s,d$ 均与 $B$ 可比，包括第二个水平中心。因此
$$
   -E_\pi d_i\asymp \frac r B\frac{g(B)}{g(r)},\qquad
      E_\pi b_i\asymp \frac a B\frac{g(B)}{g(a)} .                \tag{5}
$$
第二个比较直接用整面分隔给
$E_\pi b_i=E[(Y_{a,i}-\theta Y_{a,i})Y_B]$，再对近端高度积分上述导数。两式相除得 (1) 中行，用 $g(a)/g(r)\gtrsim (r/a)^\beta$ 及 $\beta<3/4$ 即得所列略弱下盖。

## 3　内端局部化

以下把 $i$ 固定，$s=\sqrt r$。令 $\xi=(u_0,e)$，$\xi^u=(u,e)$。先对面内条件独立的第二份 $u$ 证明
$$
   \Delta_B(\xi,u)=\frac{m_B(\xi^u)-m_B(\xi)}{b_i(\xi)}
       = f_s(\xi|_{D_s^i},u)+O(r^\delta),\qquad |f_s|\le C         \tag{6}
$$
为本质一致界。这只用[穿孔稿第 2、3.2 节](nulltrace.md)的单侧公式，不含平面似然半差。

具体在格上把 $u_0$ 改为 $u$，在半径 $2\cdot4rK$ 的正半壁上留下按固定壁值归一的权 $P_u$，由[实场赔率][post]它在两个正常数之间，仅读该壁、其内底面和 $u$。则分子为 $\Gamma_\xi(P_u,Y_B)/E_\xi P_u$。由[有号分解][ann]与[振幅比较 (3)][mix]，除以 $b_i$ 后有界，并可把两处 $Y_B$ 同换成 $Y_{t,i}$，误差 $O((a/t)^\eta)$，其中 $a\ll t\ll s$。外窗先投到半径 $M t$ 正半壁减常数，振幅至多 $C\Gamma_\xi(Y_{t,i},Y_B)$，故这里除去共同小振幅后仍有该余幂。$Y_B$ 对第二中心的偏移至多 $B/100$，所需清洁 Harnack 与分段均在固定余量内。换后所得正是
$$
 \frac{m_{t,i}(\xi^u)-m_{t,i}(\xi)}
      {\Gamma_\xi(Y_{a,i},Y_{t,i})} .
$$
在分子分母中把所用整面预测改为只给 $D_s^i$ 的预测，绝对误差分别至多 $C(t/s)^\lambda$。这是因为把两窗先投到各自清洁盒壁即为一致有界读数，再由实场赔率比较 $D_s^i$ 外各图样，乘积预测同理。分母下盖 $c(a/t)^D$，取 $t=a(s/a)^\gamma$ 且 $\gamma>0$ 充分小，所得比值的误差为 $O(r^\delta)$。这给出 (6) 的 $f_s$，分母在改动后仍保留下盖的一半。

这些不等式先固定 $r,t,s,B$ 再过格距极限。[片迹 (2)][patch]给上述面片、整面预测的强收敛，磁窗乘积先以矩界截断。为传两份内表上的界，可先给 $D_s^i\setminus u_i$ 取两份条件独立内表和一份独立余外表。由[真面稿 (5)](vertex.md)该参照律与保持完整外表的两份抽样有双向常数比较，两份单边预测从而仍强收敛。参照律的柱收敛由片迹对给环带后的条件期望直接得到，闭不等式遂传至极限，再换回完整外表条件律。

把 $m_B$ 在纤维中减去 $m_B(\xi)$，即得
$$
 z_i(\xi)=\langle1,A_{i,e}\Delta_B(\xi,\cdot)\rangle_{\mu_e}.
$$
由 (6) 可将最后一槽换成 $f_s$，代价 $O(K^4 r^\delta)$。令 $\nu$ 为只给 $D_s^i\setminus u_i$ 的内表律，$p=d\mu_e/d\nu$。由[真面稿 (5)–(6)](vertex.md)，$\sqrt p=1+O((4rK/s)^{1+\rho})$，乘 $\sqrt p$ 共轭后算子仅依赖该环带。因此可在 $\nu$ 中把两个 $\sqrt p$ 都换为一，代价 $O(K^4(4rK/s)^{1+\rho})$。这给出只读 $D_s^i$ 的近似，缩小 $\delta$ 并取条件平均即得 (1) 首行。

## 4　另一盘的协方差可当作远权

记 $v=r^{1/3}$。由[真面重权混合 (1)][mix]取 $k=1$，
$$
 |\operatorname{Cov}_{\pi_i}(U,V)|
       \le C(s/v)^\eta E_{\pi_i}|U|\ E_{\pi_i}|V| ,                \tag{7}
$$
$U$ 读 $D_s^i$，$V$ 读 $D_v^i$ 外全表。清洁正平均沿用[穿孔稿第 2 节](nulltrace.md)的四表比证明，$k=1$ 在同一结论内，远窗水平移动至多 $B/100$ 保留清洁和分段余量。

对 $j\ne i$，仍须处理 $b_j$ 对 $D_v^i$ 中记录的依赖。实际有
$$
 b_j=(1+O(v^\lambda))\ E_\pi[b_j\mid (D_v^i)^c] .                \tag{8}
$$
在格上取以 $y_j$ 为心、半径 $1/8$ 和 $4$ 的两张正半壁，在各自内侧和外侧得到 $Y_{a,j}$ 与 $Y_B$ 的预测 $f,g_*$。它们不受 $D_v^i$ 内改变影响，$b_j$ 是这两个预测在联合壁表下的协方差。由[分段及振幅比较 (3)][mix]及固定倍率清洁 Harnack，
$$
              b_j\asymp\operatorname{osc} f\ \operatorname{osc}g_* .
$$
确实先在两壁间取半径一的中转正窗，左右两段各给一端振幅，固定倍率的跨壁段只有常数代价。改变 $D_v^i$ 内记录对联合壁表的总变差至多 $C v^\lambda$，因两壁离该片均有固定正距离，应用[实场赔率 (3)][post]。分别减常数后，协方差改变至多 $C v^\lambda\operatorname{osc}f\operatorname{osc}g_*$，给出相对误差。过极限可对同一外表取条件独立两份内表，用[片迹 (2)][patch]及整面预测强收敛，或先用任意有限外截断的条件表再耗尽。由此得 (8)。

现将 $z_1,z_2$ 换成首行近似。对每个 $i$，先把 $b_j$ 按 (8) 换成远权，再对 $z_i$ 和剩下包括该远权的因子用 (7)，最后将远权还原。相对误差始终乘 $E_\pi[b_1 b_2|F|]$ 和至多 $C K^8$，与 $B$ 无关。依次抽出 $\overline z_1,\overline z_2$，缩小余幂即得 (1) 末行。

最后按[标记稿 (5)–(6)][mark]说明 (2) 的绝对标定。在格上以各自半径 $1/8$ 的内壁和**共同**以 $0$ 为心半径 $4$ 的外壁同样分段，得 $b_i\asymp U_i V$，$U_i$ 为各内端振幅，$V$ 为共同外端振幅。它们分别只依赖两个小片和共同大片外的记录。按上段，$U_i$ 与 $\Gamma_\xi(Y_{a,i},Y_{1,i})$ 可比，$V$ 与 $\Gamma_\xi(Y_{1,1},Y_B)$ 可比。固定比相对赔率分开这三块边际，故 $E b_1 b_2\asymp E U_1\,E U_2\,E V^2$。由 (5) 的镜差及[标记稿 (9)][mark]的二次标定，前两因子各与 $a/g(a)$ 可比，末因子与 $B^{-3}$ 可比。此处只须把协方差及其矩传入实际切线，无需半壁振幅本身有连续极限。

[mark]: ../../20261211-ising-c4-03-even-channel/mark.md
[mix]: ../../20261211-ising-c4-03-even-channel/mixing.md
[ann]: ../../20261211-ising-c4-03-even-channel/annealed.md
[post]: ../../20261211-tangent-uniqueness/box/posterior.md
[patch]: ../../20261211-tangent-uniqueness/fk/subplane.md
[bare]: ../../20261211-tangent-uniqueness/fk/mixing.md

