# 逐层反解磁荷坐标与等荷消息的收缩

**ising-05，Lacia，候选条件证明。** 使用[分离树 (4)–(7)](canopy.md)及其上游。另用 t13s [三标远端 (1)](../../20261211-tangent-uniqueness/rigidity/vertex.md)、[相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)和 t13t [删图正系数 (2)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)。始终在一份有限深树和已选的足够细原格上工作。$C$ 为父节点，$D$ 遍历儿子。为避免混淆，节点配分商以下写成 $R$，$o,e$ 是[分离树 (5)](canopy.md)的壁上读数。$\lesssim$ 常数允许依赖 $L,\sigma$，不依赖深度、格距或节点质量。

## 两种源和共同坐标

选一枚足够小的常数 $\delta>0$，在整棵树上相同。令
$$
       \mathcal S=\{t:0<|t|<\delta,\ |\arg t|<\omega\},
                    \qquad \omega=\pi/12 .
$$
每个节点将有两族源，均只在其下的末盒支撑。

* 实际源 $u_C(t)$ 只用 $0\le t<\delta$，它在各坐标非负且非减，支配于该部实际末盒表之和。
* 参照源 $u_C^*(t)$ 在 $\mathcal S$ 内全纯，在实区间非负且逐坐标非减。对 $\Im t>0$，每个非零坐标均有正虚部，下半扇形取共轭。每份固定有限树还有零点附近的解析芽，半径不要求统一。

两者均满足**精确等荷**
$$
                         q(u_C(t))=m_C t,\qquad
                         q(u_C^*(t))=m_C t .                      \tag{1}
$$
对实 $t$ 均在首根前。给子节点同一参数 $s$ 时，合并后定义
$$
      x_C(s)=q\Big(\sum_D u_D(s)\Big)/m_C,\qquad
        u_C(t)=\sum_D u_D(\phi_C(t)),\qquad \phi_C=x_C^{-1} .
                                                                    \tag{2}
$$
参照族用同样定义，另加星号。两种反解分别在自身的族内进行，不将某一族的剂量直接用于另一族。

末盒 $D$ 的实际源是在[分离树 (4)](canopy.md)中将 $v_D$ 乘 $[0,1]$ 内的实数，使 (1) 成立。$q$ 在非负首根前有非负混合 Taylor 系数，且一次型为原格总质量除 $U$，故沿射线严格递增。该正系数可由虚磁化的删图公式送远，沿任一固定非负方向的级数由配分无零传到首根前。对任意非叶，只要儿子已构成，实际合并仍是整表的子窗，并且
$$
                         x_C(0)=0,\qquad x_C'(s)\ge1
                                     \quad(0\le s<\delta) .
$$
确实减掉各儿子的纯项后只余非负的交叉项，各儿子源逐坐标非减。因此实际族的 (2) 始终可做，$0\le\phi_C(t)\le t$。每份固定表的实反解光滑。没有用实际反解的复延拓。

## 参照族的末盒

在每个末盒 $D$ 的 $x_D$ 周围半宽 $\rho r_k$ 球上均匀放原格总质量 $U m_D$ 为 $f_D$。取 $\rho$ 比[分离树](canopy.md)中的 $h$ 充分小。记 $V=\sigma(f_D)$。零场二点求和及 Wick 给 $\|V\|_p\le C_\rho\sqrt p\,b_D$，$p\ge2$。给 $S_D$ 任意图样后同一矩界仍成立，用[相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)。故在一个固定复圆盘上
$$
        q(s f_D)/m_D=s+O(b_D^2 |s|^3),\qquad
                    M(s f_D)=1+O(b_D^2 |s|^2).
$$
前一式用 $l$ 的局部一次范数上盖 $C/g_D$ 作用于正弦的余项。两式的一次导数余项在稍小圆盘内相应减一次幂，用绝对矩展开即可。故参照末盒可取 $u_D^*(t)=s(t)f_D$，其中 $s(t)$ 由第一式反解为 $t+O(b_D^2 |t|^3)$，且 $s'(t)=1+O(b_D^2 |t|^2)$。在充分小的统一圆盘内 $\Re s'>0$，自实轴作竖直积分，得所需的虚部符号。

## 参照族的一致估计

本节直到两族比较前略去星号，只写参照族。对 $t\in\mathcal S$，有
$$
 \begin{aligned}
     o_C(t)&=t B_C+R_C^o(t),&
             &\|B_C\|_\infty\le C_1 b_C,\quad
                  l(B_C)=m_C,\quad l(R_C^o)=0,\\
     e_C(t)&=t^2 H_C+R_C^e(t),&
             &\|H_C\|_\infty\le C_2 b_C^2,\\
   \|\partial_t^j R_C^o(t)\|_\infty
          &\le C_3 b_C |t|^{3-j},&
   \|\partial_t^j R_C^e(t)\|_\infty
          &\le C_4 b_C^2 |t|^{4-j}
                           \qquad(j=0,1).
 \end{aligned}                                                      \tag{3}
$$
所有项均在零场中心化。$B_C,H_C$ 是各自最低次数的系数。每次反解都用奇函数，故 $o,e$ 的参数奇偶与自旋翻号奇偶一致。末盒由上一节的矩界、配分下盖和反解直接成立。

对给子节点同一 $s$ 后、**尚未**反解的父壁两项记 $\widetilde o_C(s),\widetilde e_C(s)$。假设儿子满足 (3)。用[分离树 (5)](canopy.md)，设 $\mathcal P=\mathcal P_C$，有
$$
 \begin{aligned}
     \widetilde o_C &=\sum_D\mathcal P o_D+\mathcal R_o ,\\
     \widetilde e_C &=\sum_D\mathcal P e_D
             -(\mathcal P-E)\sum_{D<D'} o_D o_{D'}+\mathcal R_e .
 \end{aligned}                                                      \tag{4}
$$
对 $j=0,1$，当 $C_3\delta^2,C_4\delta^2\le1$ 且 $\delta$ 充分小时，
$$
 \begin{aligned}
    \|\partial_s^j\mathcal R_o\|_\infty&\lesssim_{C_1,C_2}
                                  a_C b_C^3 |s|^{3-j},\\
    \|\partial_s^j\mathcal R_e\|_\infty&\lesssim_{C_1,C_2}
                                  a_C b_C^4 |s|^{4-j}.
 \end{aligned}                                                      \tag{5}
$$
每个 $o_D$ 计一次、$e_D$ 计两次。因为 $b_D\le C_L p_D b_C$，多项式中含两个不同儿子的项在取范数后可提取
$$
                   \sum_{D\ne D'}p_Dp_{D'}
                     =1-\sum p_D^2\le a_C .
$$
其它质量因子均至多一，项数有固定上盖。归一分母 $R$ 减一只含这种项，且从二次起，故 $|R-1|\lesssim_{C_1,C_2} a_C b_C^2 |s|^2$，可令 $|R|\ge1/2$。展开 $(1+(R-1))^{-1}$ 或直接作带余项的除法，奇部线性项和偶部二次项如 (4)，其余项得 (5)。对乘积和商求一次导数只降 $|s|$ 的一次幂。

因此
$$
 \begin{aligned}
       B_C&=\sum_D\mathcal P B_D ,\\
       H_C&=\sum_D\mathcal P H_D
                        -(\mathcal P-E)\sum_{D<D'} B_D B_{D'} .
 \end{aligned}
$$
反解导数为一、二阶导数为零，不改变此式。由[分离树 (6)](canopy.md)，两项分别除以 $b_C,b_C^2$ 后有 $C_\sigma+\theta C_1$ 和 $\theta C_2+C_L C_1^2$ 上盖。因 $\theta<1/32$，先取 $C_1$、再取 $C_2$ 足够大，两个系数界均可封闭。

## 合并的精确三次项

有 $d_C=a_C b_C^2$，且
$$
 \begin{aligned}
      x_C(s)&=s+c_C s^3+E_C(s),\qquad c_* d_C\le c_C\le C_*d_C,\\
      |\partial_s^j E_C(s)|
              &\le C_{1,2,3,4} d_C |s|^{5-j}\qquad(j=0,1).
 \end{aligned}                                                      \tag{6}
$$
首式的线性项来自各儿子的精确磁荷。对 (4) 第一行用 $l/m_C$ 时，只有 $\mathcal R_o$ 仍待处理。其三次项只使用 $B_D,H_D$。在本来为三次的各交叉项中用 (3) 替换，误差多 $|s|^2$。次数至少五的其余项仍保留 $a_C$，用 $b_C\le1$ 及 $l/m_C$ 的上盖 $C/b_C$ 即得余项。这里 $c_*,C_*$ 不依赖 $C_3,C_4$。

为证下盖，对当前**有限**子树在零点展开各儿子源，
$$
           u_D(s)=s f_D^{(1)}+s^3 f_D^{(3)}+O_D(s^5).
$$
$f_D^{(1)}$ 是其下所有末盒 $f$ 的和。内层反解可能带来很大的 $f_D^{(3)}$，但在 $q(\sum u_D)-\sum q(u_D)$ 中它们的线性贡献完全抵消。故 $m_C c_C$ 恰为以各 $f_D^{(1)}$ 为输入的原格三次系数中、除去三个槽同属一儿子的部分。由[三标远端 (1)](../../20261211-tangent-uniqueness/rigidity/vertex.md)及[重合点说明](../../20261211-ising-c4-09/limit.md#反向与比值)，三次核有直径二点的正下盖。这里所有直径至多 $2N r_{|C|}$，三份总剂量各有 $U$，$q$ 再除以 $U$，故下盖为
$$
           c\,g_C^2\left(m_C^3-\sum_Dm_D^3\right)=c\,m_C d_C .
$$
从而 (6) 成立。只有一个儿子时精确有 $x_C(s)=s$。

## 在扇形内部反解

对 (6) 先把 $\delta$ 取到使 $C_{1,2,3,4}\delta^2$ 充分小。则 $|x_C'-1|\le C d_C |s|^2\le1/4$，且
$$
          \Re(x_C(s)/s)\ge1+c d_C |s|^2,\qquad
          \Re\frac{s x_C'(s)}{x_C(s)}\ge1+c d_C |s|^2 .
                                                                    \tag{7}
$$
因为 $|\arg s|<\pi/12$，二次项的实部有统一正下盖。扇形为凸域，故 $x_C$ 单叶，且在闭扇形上连续、双向 Lipschitz。对 $s=r e^{i\theta'}$，$\arg x_C(s)$ 从正实轴出发对 $\theta'$ 的导数是 (7) 第二式左端。因此正上边界映到角度至少 $\omega$ 处，负下边界同理。外圆弧像的模至少 $\delta$。连续延拓到边界只用内部导数的一致界。故像包含 $\mathcal S$，可沿实轴从零附近出发再沿扇形内任一路径作反解，边界像不进入其中。反解 $\phi_C$ 保持上、下半扇形，满足
$$
    |\phi_C(t)|\le |t|,\qquad
    |\partial_t^j(\phi_C(t)-t)|\le C d_C |t|^{3-j}\quad(j=0,1).
                                                                    \tag{8}
$$
在真实正轴上还有
$$
  \boxed{\quad
    c d_C\le \phi_C(t)^{-2}-t^{-2}\le C d_C,\qquad
        0<\frac{t\phi_C'(t)}{\phi_C(t)}
                    \le\frac{1}{1+c d_C t^2} .
  \quad}                                                            \tag{9}
$$
所用 $C,c$ 只依赖两项三次系数界和固定几何，选 $\delta$ 后不随 $C_3,C_4$ 增长。下端的 $s$ 与 $t$ 可比。

## 封闭复估计

将 (4) 中的 $s$ 取为 $\phi_C(t)$。奇余项 $\sum_D\mathcal P R_D^o(s)$ 都有零磁荷，由[分离树 (6)](canopy.md)分别取得 $\theta(g_C/g_D)$。偶余项 $\sum_D\mathcal P R_D^e(s)$ 同样取得 $\theta(g_C/g_D)^2$。一次导数另乘 $|\phi_C'|\le2$。在 (3) 的目标单位下，分别至多付 $2\theta C_3$、$2\theta C_4$。奇部另付 (5) 和 $(s-t) B_C$，由 (8) 得固定 $C_{1,2}$。偶部另付 (5)、$(s^2-t^2)H_C$ 和二次乘积中 $o_D o_{D'}-s^2 B_D B_{D'}$，至多固定 $C_{1,2,3}$。因此可依次取 $C_3,C_4$，最后取够小的 $\delta$ 达成以上所有要求。末盒的各上盖同时计入选常数。这证明 (3)–(9) 的整树归纳，特别每个参照节点在 $\mathcal S$ 有非零配分。对实区间有从零开始的逐坐标非减路径，故其上的各节点都在首根前。也可用下述理由核对这一点。

对正表从零沿逐坐标非减连续路径，若该路径上一处由首根前走出，则按 $F$ 的连续性必有一点 $F=1$，即其配分为零。$F$ 的连续性对固定有限支撑来自 Lee–Yang 零点和紧开收敛，或首根凸性及单调性。路径上的各点均是固定格上有限站表。

## 两族实值消息逐层接近

对实际族和参照族，在**同一个** $0<t<\delta$ 比较，记
$$
  Y_C=\sup_t\frac{\|o_C(t)-o_C^*(t)\|_\infty}{b_C t},
   \qquad
  Z_C=\sup_t\frac{\|e_C(t)-e_C^*(t)\|_\infty}{b_C^2 t^2}.
$$
已由[分离树 (7)](canopy.md)和 (3) 有共同有限上盖，包括末盒。此处末盒的两种源不需要接近，实际源的原总质量甚至可很小。

令 $Y,Z$ 为儿子两项各自的最大值。对于 (4)，先在同一实 $s$ 相减。奇部线性差有精确零磁荷，偶部线性差中心化，分别由[分离树 (6)](canopy.md)的投影给 $\theta$。交叉乘积及分母的差逐因子展开，奇交叉至少三次，偶部二次差只需 $Y$。故
$$
 \begin{aligned}
   \|\widetilde o_C-\widetilde o_C^*\|_\infty
          &\le\theta b_C s Y+C_L b_C^3 s^3(Y+Z),\\
   \|\widetilde e_C-\widetilde e_C^*\|_\infty
          &\le\theta b_C^2 s^2 Z+C_L b_C^2 s^2 Y
                                        +C_L b_C^4 s^4(Y+Z),\\
   |x_C(s)-x_C^*(s)|&\le C_L b_C^2 s^3(Y+Z).
 \end{aligned}                                                      \tag{10}
$$
第三式对奇交叉取 $l/m_C$，线性差已完全消去。两族在同一输入 $s$ 时，分母与一的差均为 $O_L(b_C^2s^2)$，实际合并未求逆时也如此。由于 $x_C'\ge1$ 且两族反解均不超过 $t$，两反解之差至多 $C_L b_C^2t^3(Y+Z)$。在参照侧以 (3)、(8) 比较两次输入即可，或在已校准的参照曲线上用一次导数。取 $\delta$ 的上盖略缩以作此比较时，直接在**未校准**的 (4) 上用 (3)，便无需将参数移出扇形。因此
$$
       Y_C\le\theta Y+C_L\delta^2(Y+Z),\qquad
       Z_C\le\theta Z+C_LY+C_L\delta^2(Y+Z).
$$
先固定充分小 $\lambda>0$，再把 $\delta$ 固定得充分小，得到
$$
       \boxed{\quad
           \max(Y_C,\lambda Z_C)
                   \le\tfrac12\max_{D}\max(Y_D,\lambda Z_D).
       \quad}                                                       \tag{11}
$$
每次相减比较的都是同一父磁荷，也就是 (1)。这一步避开了在非零磁荷方向累积整条链的放大。下一步见[根处导数](canopy-pick.md)。
