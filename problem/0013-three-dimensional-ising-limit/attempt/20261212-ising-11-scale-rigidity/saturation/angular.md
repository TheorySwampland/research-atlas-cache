# 径向探针下的角向集中与同价极值轨道

* **目标**　检验 [并源间距 (5)][compact] 中的支撑代价是否能由变分值差控制。模型同该稿，$X$ 为实际切线的正倍数，$Y=X(k\,\cdot)$，$k=2$ 或 $3$。
* **结论**　若 [硬钉序 (1)][order] 被违反，存在同一非负径向探针、同一开环带和一套旋转平均价格，具有正硬端变分值。每张正值原表几乎全部质量都集中在面积至多 $\exp(-c t^{-1/p})$ 的方向集上，见 (3)。先给定任意发散速度再选权，还可得到 (5)。同一价格下，非零极限源的旋转轨道在并源距离下有无穷 Hausdorff 维数。全域饱和荷和目标值沿这条轨道恒定。没有排除正极值，未证 C。
* **候选输入**　09 端 [硬钉序 (1)、(6)][order] 取 `1576e577`，[硬端见证][witness] 取 `792f2b43`，[双源包络 (2)][pair] 取 `d2eddd0d`，[分离探针 (1)][contact] 及 [慢增选权 (1)–(7)][tail] 取 `c4023256`，[总荷上盖 (4)][cut] 取 `70797b48`，[固定剂量 (6)][station] 和 [薄集二阶界 (9)][thin] 取 `d2eddd0d`。10 端 [完整压缩 (1)][cost] 取 `4069585b`。09 端 [整球删除 (1)–(5)][first] 本轮按 `e82b2111` 复核。另用 [运动曲线稿][orbit] 的版本和前提。新增证明只需紧化及点梯度的候选输入，不将完整的逐胞饱和等式推广到旋转平均价格。

## 旋转对称的试验

假设对分离的硬钉图样 $A$ 和非负光滑紧支探针有 $b_X(+A)[f]>b_Y(+A)[f]$。先用一枚小的非负径向光滑概率核卷积原探针。因为两表梯度在零和一之间，严格号保持。按核中心积分，至少有一个平移核仍给严格号。平移整个图样使该中心为原点，取作新的 $f$。核半径可先取小于原有间隙的四分之一。故可取有界开环带 $U=\{r_-<|x|<r_+\}$ 包住图样，$r_->0$ 且与 $f$ 的支撑正距。

取 [完整压缩 (1)][cost] 的价格和目标，源为 $U$ 内紧支非负有界体密度 $u$，$h=u/t$。在每层用一套二进格，先均匀平移，再独立于平移按 $SO(3)$ 上的归一 Haar 测度整体旋转，记平均为 $\mathbb E$。各层可共用一份旋转及平移以保留嵌套。置 $r_j=2^{-j},\ g_j=\sqrt{K_X(r_j)}$，$0<p<1/8$，
$$
 \begin{aligned}
 R_j(u)&=\mathbb E\sum_P Q_Y(u|_P),\qquad
 S(u)=\sum_{j\ge0} a_j g_j^3\mathbb E\sum_P u(P)^4,\\
 q_P(h)&=g_j Q_X(h|_P),\qquad
 \Lambda(h)=\sum_{j\in\mathbb Z}\frac1{g_j}\mathbb E\sum_P
   [\lambda_1 q_P(h)^5+\lambda_2\beta_j q_P(h)^3],\\
 \beta_j&=(1+j)^{-p}\ (j\ge0),\qquad \beta_j=0\ (j<0),\\
 A_X(h)&=b_X(h)[f]-\epsilon(Q_X(h)+m_X(h)[f])-\Lambda(h),\\
 G(u)&=-b_Y(u)[f]+\sum_{j\ge0}v_j R_j(u)-d|u|-\zeta S(u),\\
 J_t(u)&=A_X(u/t)+G(u),\qquad M_t=\sup_u J_t(u).
 \end{aligned} \tag{1}
$$
$u(P)$ 指原质量，$Q$ 是单腿磁荷，$b=DQ$，$m$ 是实场磁化。$\lambda_1,\lambda_2,\epsilon,d,\zeta>0$，$v_j\ge0$ 可和，$w=\sum v_j<d/2$，$a_j\uparrow\infty$ 依 [慢增选权][tail] 及 [联合选权 (3)][compact] 选取。$q^5$ 对应原胞函数中 $\eta(q)=5q^2$，只须在共同容量范围内使用。这里 $X,Y$ 的连续磁荷均具旋转协变，按 [单腿定义 (1)–(3)][charge]（版本 `176765b9`）变换源及远端即可，原格无需任意角的精确对称。

核对改动。两套任意定向、同尺度网格的一个胞相交数有共同上界，故 $T_j$、胞荷立方和及胞质量四次和在不同网格间双向可比，使用次可加和有限和幂上盖。平均的同胞概率核仍连续，且标记直径小于 $r_j/2$ 时有共同正下盖。$R_j$ 本身保留精确平均。于是 [双源包络 (2)][pair] 的固定有限层替换逐旋转、几乎每份平移成立，跨壁质量对固定有界密度消失，再由共同质量上盖积分。微替换的高阶胞费尾及慢增价的几何计数只用上述有界重叠和定倍球。趋零层权的尾仍由 $\sup_{j\ge N}\beta_j$ 乘无权望远镜上盖，先固定 $t$。原质量的慢增选权在这份平均下按同一可数族选择。试验窗有紧支，取微替换时可留在 $U$ 内。这些论证只用于有界体源阶段。

因此可先把严格硬差按 [见证稿][witness] 换成固定软质量和固定有限中间强度，再选各项费用充分小，依包络试这两份固定体源，得 $M_0=\lim_{t\downarrow0}M_t>0$。具体可先令 $Y$ 的软剂量在 $A$ 上逼近硬读数，再令 $X$ 剂量更大以保留严格号和包络比的严格余量。取层权前预留慢增价的两倍费用和 $w$ 的上限。$A_X$ 反单调给 $M_t\ge M_0$。在双源式试 $x=u/t,y=u$，原质量仅乘 $(1-c_*t^2)^{-1/2}$，线性和四次收费在正值附近共同有界，故 $M_t-M_0\le C t^2$。这允许直接应用 [紧化 (1)–(4)][compact]。

## 任何正值源的角向密度

写 $d\omega$ 为单位球面归一面积测度，$\rho_u$ 为 $u\,dx$ 由 $x\mapsto x/|x|$ 推前后的密度。以下只要求 (1) 给定价格且 $J_t(u)>0$，不要求接近上确界。存在 $m_0,m_1,C>0$ 使
$$
 m_0\le |u|\le m_1,\qquad
 T_J(h)\le C(1+J)^p .
 \tag{2}
$$
因 $J_t\le1-(d-w)|u|$ 有质量上盖。分离探针给 $\ell_Y(u)=-D(b_Y(u)[f])\le2m_Y(u)[f]\le C|u|$，沿射线积分得 $1-b_Y(u)[f]\le C|u|^2$，故有正质量下盖。$\Lambda(h)\le1$ 给加权立方和上盖，再用 [总荷 (4)][cut] 给 (2) 次项。

对每个 $0<\eta<1$ 有 $c_\eta>0$，使一切充分小 $t$ 和所有这样的源均满足
$$
 \boxed{\quad
 \int_{\{\rho_u\le \exp(c_\eta t^{-1/p})\}}\rho_u\,d\omega
                 \le\eta |u| .
 \quad} \tag{3}
$$
余下方向的面积至多 $m_1\exp(-c_\eta t^{-1/p})$。特别，充分小 $t$ 时在全部径向体源上的上确界恰为零。

令 $v$ 为 $u$ 在 $\rho_u\le H$ 的方向上的限制。外于固定内球的几何给 $v(B_r(z))\le C_U H r^2$。对每枚 $J$ 层胞 $P$，置 $a=(v/t)|_P$。由 [三次损失上盖][station] 及直径核的二进表示，
$$
 0\le |a|-Q_X(a)
 \le C\int \sum_{j\in\mathbb Z}g_j^2 a(B_{r_j}(z))^2\,da(z)
 \le C_U |a|(H/t)^2 2^{-2(2-\beta)J}.
$$
细于 $J$ 的部分用 $C_U H r_j^2/t$，粗端用 $C_U H r_J^2/t$ 和 $\sum_{j\le J}g_j^2\lesssim g_J^2$。$\beta<3/4$ 为滑动上幂。取 $H\ge1$，$J=\lceil C_1\log(2+H/t)\rceil$，$C_1$ 充分大，使末式至多 $|a|/2$。按单调性逐胞相加并用 (2)，
$$
                    |v|\le 2t T_J(h)\le C_2t[\log(2+H/t)]^p .
$$
令 $H=\exp(c_\eta t^{-1/p})$，先取 $c_\eta$ 小，再取 $t$ 充分小，即得 (3)。

## 固定同价极限及其轨道

每个 $t_n\downarrow0$ 下选取有密度上限、固定内缩紧支域的精确极大，逐次放宽得到 $M_{t_n}-J_{t_n}(u_n)\to0$。向下变分及 [整球删除 (1)–(5)][first] 给出 $b_Y(u_n)\ge d_0>0$ 于源上，以及 [运动曲线稿 (1)][orbit] 的共同弱球包络。对旋转平均的核验是以欧氏球替换方球，一枚宽 $r_j$ 的收费胞完整包含 $B_{r_j/4}(x)$ 且含于 $B_{4r_j}(x)$ 的平移概率至少 $1/8$，对每个旋转成立。因此删除 $B_{4r_j}$ 得 $\lambda_1 [g_jQ_X(h_n|_{B_{r_j/4}})]^5\le C g_j u_n(B_{4r_j})$，而 $S'$ 的原质量下盖给 $g_j u_n(B_{4r_j})\le C a_{j-b}^{-1/3}$，$b$ 固定充分大。联合选权给奖励尾和 $S$ 尾紧，再按活跃下盖从奖励尾得到三点尾紧，同 [紧化 (4)][compact]。因此沿子列有非零弱极限 $\mu$。

记 $A_{X,\mu}=\lim_{s\to\infty}A_X(s\mu)$。有
$$
                  M_0=A_{X,\mu}+G(\mu).
 \tag{4}
$$
确实 $A_X(su_n)\ge A_X(u_n/t_n)$ 在固定 $s$ 下最终成立，按 [有限剂量 (6)][station] 及共同尾紧先送 $n$ 再送 $s$，给出 $\ge M_0$ 的一侧。反向在 [双源式 (2)][pair] 试 $x=su_n,y=u_n$，原质量乘 $(1-c_*/s^2)^{-1/2}$，额外费用 $O(s^{-2})$，同次序取限即可。此步不要求 $\mu$ 的支撑留在开环带内。

取穿过原点的一根轴，使 $\mu$ 在轴外有正质量。记 $\mu_a$ 为转角 $a$ 的推前。对每个固定 $a$，旋转原列保留 (1) 的所有值和同一 $M_{t_n}$，由连续场的旋转协变及网格的 Haar 平均。故每个 $\mu_a$ 都是同一问题的极限控制，满足 (4)，且 $C_X(\mu_a)=C_X(\mu)$。由 [运动曲线 (2) 及末节][orbit]，在任意非退化角段上，其并源伪距离的零距离商具有无穷 Hausdorff 维数。于是存在不可数多个不同的测度零集族，因为相互绝对连续蕴涵并源距离为零，这一向只需 [并源稿 (1)][union] 的截断步骤。

这给出 [并源间距][compact] 用法的边界。即使同一正极值和同一个全域硬荷，加上同一真实分离探针，仍不能把不同定向的饱和源直接合并而不增加硬荷。[运动曲线 (6)][orbit] 表明，逐对合并的增量和可发散，而同一有限串全部源合并时的总增量有共同上盖。结论依赖硬钉序失败及上述可复用前提。原来只作平移平均的立方格价格没有这里的全部旋转对称性。

## 任意预定角向截断

再给任一在 $(0,1]$ 上局部有界、$t\downarrow0$ 时趋于无穷的函数 $H(t)\ge1$。可将 (1) 的 $\beta_j$ 换成另一份依 $H$ 的非增趋零权，仍保留正硬端见证、(2)–(4)，并有
$$
 \boxed{\qquad
    J_t(u)>0\quad\Longrightarrow\quad
    \int_{\{\rho_u\le H(t)\}}\rho_u\,d\omega\le C\sqrt t .
 \qquad} \tag{5}
$$
事实上先以 $H(t)$ 定义 (3) 证明中的 $J(t)$，它只需 $U,X$ 给出的常数。取 $\gamma>0$ 为 [总荷 (4)][cut] 的尾衰减指数。定义
$$
 b_j=\max\left((1+j)^{-p},\ \sup_{\{0<t\le1:\ J(t)\ge j\}}\sqrt t\right),
 \qquad
 \beta_j=\max_{0\le i\le j} 2^{-\gamma(j-i)/2}b_i \qquad(j\ge0).
$$
由局部有界性 $b_j\downarrow0$，从而 $\beta_j\downarrow0$ 且 $\beta_{j+1}\ge2^{-\gamma/2}\beta_j$。故 [总荷 (4)][cut] 的粗层和几何尾均由 $C/\beta_J$ 支付。仍有 $\beta_j\le1$，故支付中间见证时可先用无权上盖，固定真实输入的微替换只用 $\beta_j\to0$。原质量选权随后进行。以 $v$ 表 (3) 证明中按 $H(t)$ 限制的子源，$\beta_{J(t)}\ge\sqrt t$ 给 $|v|\le2t T_{J(t)}(h)\le C\sqrt t$。

## 有限剂量下的球覆盖

同一方法还能把结论直接放在三维源上。先固定 $\beta<b\le3$ 及上述 $H(t)$，在选层权以前用下面的 $J(t)$ 与 (5) 所用层号的较大者。则所有充分小 $t$ 和任一正值体源均有有限个球，使
$$
 \boxed{\qquad
 \sum_i r_i^b\le C_b/H(t),\qquad
 u\left(\mathbb R^3\setminus\bigcup_i B_{r_i}(x_i)\right)\le C_b\sqrt t .
 \qquad} \tag{6}
$$
本段的 $r_i$ 表覆盖半径。证明时取
$$
 E=\{x:\ u(B_r(x))\le H(t)r^b\quad\text{对全部 }0<r\le1\}.
$$
用有理半径即可判定，因体密度不给球壁质量。$v=u|_E$ 在任意中心满足 $v(B_r(z))\le 2^b H(t)r^b$（$r\le1/2$），只需另选球中的一个好点。故 (3) 证明的逐胞损失上盖中，指数 $2-\beta$ 可改为 $b-\beta$。取 $J(t)=\lceil C_b'\log(2+H(t)/t)\rceil$，$C_b'$ 充分大，给出 $u(E)\le C_b\sqrt t$。对 $E^c$ 每点选一枚违例球，抽不交子族使五倍放大覆盖 $E^c$。所取原球的 $b$ 次半径和至多 $|u|/H(t)$，五倍放大只增加固定倍。保留有限枚使再漏掉的质量至多 $\sqrt t$，即得 (6)。证明对 (2) 给定的总荷上盖与三次损失估计直接成立，也适用于原有的轴向网格价格。

这里的取价次序不可倒转。尚未从真实两表证明，存在一个先于 $\beta_j$ 的共同角向截断仍能保留正值。若能给出这项额外输入，(5) 与正质量下盖便冲突。没有据此撤回原来的 [统一重数][compact]，那里控制的是同一测度等价类内的不同价格数。

## 与平台后快降的选权次序

09 端 `e82b2111` 的 [联合选权 (1)–(6)][rate] 和 [任意幂精度 (1)–(2)][scale] 不要求相邻层缓降。前面为 (5) 显式构造的一份缓降权不保证已有快降段。若希望两种用途同时满足，改用下述**下包络**，并把最后选奖励和选 $\beta$ 合为一次。

先固定 $H,b$ 及证明 (5)、(6) 所需的较大 $J(t)$。它只依赖域、模型和给定要求。另按 09 端次序预定 $a_i^0$、$\eta$、统一弱球包络及原质量误差 $\omega_j$。在 [联合选权 (5) 前][rate] 取 $b_0(j)=\lfloor j/4\rfloor$，$\gamma_1>3/2$，$0<p<1/8$，把容许下包络扩大为
$$
 \beta_j^0=\max\left\{(1+j)^{-p},\ \omega_{b_0(j)}^{\gamma_1},
                 \ \sup_{\{0<t\le1:\ 2J(t)\ge j\}}\sqrt t\right\}.
 \tag{7}
$$
$\omega$ 可在一处截顶。该包络非增趋零，随后才按 09 的闭参数空间同时选 $W,\beta$，包括 $\beta_j\ge W_{b_0(j)}^{\gamma_1}$。总荷改用 $T_J\le C/\beta_{2J}$，证明是在 [切口 (4)][cut] 中对 $l\le2J$ 用 $\beta_{2J}$，对 $l>2J$ 用至少 $J$ 层的几何衰减及原有多项式上盖。于是 $\beta_{2J(t)}\ge\sqrt t$ 正好给 (5)、(6)。预留的二倍层号使这一步不依赖 $\beta_{J(t)}$ 到 $\beta_{2J(t)}$ 之间降得多快。

给定任意参数邻域和幂 $m$，选小常数 $d_*>0$，在 $j\le\lfloor 7N/4\rfloor$ 把 $\beta_j$ 提到至少 $d_*$，其它层及 $W$ 不动。先使 $d_*$ 小到修改留在邻域，再取 $N$ 足够大使修改前 $\beta_{\lfloor 7N/4\rfloor}<d_*$、$\beta_{2N}<d_*^m$，且 [快降 (1)][scale] 的两个门槛均小于 $d_*$。此改动仍保留 (7)。因此快降稠密开条件可照旧相交。没有预先指定快降所在的 $N$，也不允许取 $H$ 依赖最后得到的 $N,\beta,\mu$。尤其若 $1/a^0_{\lfloor N/2\rfloor}$ 也作为平台门槛，仍保留 [细脉冲 (5) 后][scale] 的慢增价障碍。

若还要求 [紧化 (4)][compact] 对整个质量价区间一致，在 [联合选权 (3)–(4)][rate] 的有界候选集上写 $e_j=R_{j+1}-R_j+(\zeta/\xi_0)S_j^0$，$E=\sum e_j$，$D_N=\sum_{j>N} e_j$。设 $\mathcal J$ 为旧联合目标。沿该稿稠密性证明先使 $W$ 有限支且留严格余量，再用 $W'_j=W_j+\lambda\mathbf1_{j\le N}$，$\beta'_j=\max(\beta_j,(W'_{b_0(j)})^{\gamma_1})$，则
$$
 \mathcal J'=\mathcal J+\lambda(E-D_N)
             -\lambda_2\sum_j(\beta'_j-\beta_j)E_j^X,\qquad
 0\le\beta'_j-\beta_j\le\lambda^{\gamma_1}.
$$
对固定 $\lambda$，$\sup[\mathcal J+\lambda(E-D_N)]$ 由 [Dini 步骤 (2)][compact] 一致升至 $\sup[\mathcal J+\lambda E]$。把试验的 $t$ 提至至少 $\lambda^\alpha$，$1/2<\alpha<\gamma_1-1$，不动 $E,D_N$，故新上确界的附加损失至多 $C(\lambda^{2\alpha}+\lambda^{\gamma_1-\alpha})=o(\lambda)$。先定小 $\lambda$ 再取 $N$，即可让 $D_N\ge\varepsilon$ 的候选一致低于新上确界至少 $\lambda\varepsilon/2$。这是开条件，因为全部候选和仅限 $D_N\ge\varepsilon$ 的上确界都可先把 $t$ 提至至少 $\tau$，统一只损 $C\tau^2$，所得上确界关于权有共同 Lipschitz 界 $C(1+\tau^{-1})$。再送 $\tau\downarrow0$ 即得所需连续性。

以上兼容的是价格选择。09 端 [精度 (2)][scale] 的体位置部分仍依赖其原来的域和胞费估计。本页未将它自动传入任意环带。10 端 `3a260367` 的 [支撑接触][support]、[换表代表][representative]、[逐点三次势][equilibrium] 沿用各自所引原始价格与前提，这里未用它们断言更换层权后已有相同结论。[同价插值][midpoint] 只用本页的平均价格和所列上盖。

[compact]: compact.md
[union]: union.md
[orbit]: orbit.md
[order]: ../../20261211-ising-c4-09/polar/order.md
[witness]: ../../20261211-ising-c4-09/polar/variation.md
[pair]: ../../20261211-ising-c4-09/packet/pair.md
[contact]: ../../20261211-ising-c4-09/polar/contact.md
[tail]: ../../20261211-ising-c4-09/polar/tail.md
[cut]: ../../20261211-ising-c4-09/exchange/cut.md
[station]: ../../20261211-ising-c4-09/diffuse/station.md
[thin]: ../../20261211-ising-c4-09/diffuse/thin.md
[cost]: ../../20261211-ising-c4-10-replica-coupling/tilt/compression.md
[first]: ../../20261211-ising-c4-09/diffuse/first.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[rate]: ../../20261211-ising-c4-09/diffuse/rate.md
[scale]: ../../20261211-ising-c4-09/entropy/scale.md
[support]: ../../20261211-ising-c4-10-replica-coupling/tilt/contact.md
[representative]: ../../20261211-ising-c4-10-replica-coupling/tilt/representative.md
[equilibrium]: ../../20261211-ising-c4-10-replica-coupling/tilt/equilibrium.md
[midpoint]: midpoint.md
