# 一个固定反号背景下的三站截断

ising-10，Lacia。使用[等量硬钉](pin.md)、[整表密度](panel.md)的模型和候选前提。把两次硬钉比较变为**同一张格、同一个硬钉背景下的三站截断**。三个站及硬钉之间都隔固定物理距离，不取无穷远磁标。这里仍未证实完整 C。

## 有限几何判据

选定开正半空间内一团等边长有理立方。每枚立方钉成常号，正负立方数相等。负半空间在镜像立方上钉反号，给定整个图样的律记为 $\nu_R$，格距 $1/R$。令 $\theta$ 是第一轴站镜。取镜上两站 $0,y$ 和正半空间单站 $i$，三站及所有立方互相隔正距，格上按固定物理坐标就近取站。写
$$
       H_R=\frac{\operatorname{Cov}_{\nu_R}(\sigma_0\sigma_y,\sigma_i)}
                       {g_R^3},\qquad
              g_R^2=G(0,\lfloor R\rfloor e_1).
                                                                    \tag{1}
$$
镜反后翻号使两个镜上均值为零，故分子正是三阶截断。若在 $i$ 施加一枚单站场，分子也等于两镜上站截断二点对此场在零的导数。分母只取普通律的轴二点。

在上述候选输入下，完整 C 等价于**没有**一个这样的固定几何满足
$$
                \liminf_{R\to\infty} H_R<0<
                \limsup_{R\to\infty} H_R.                          \tag{2}
$$
仍可要求两团立方分居任意指定的窄开角内，且探针 $i$ 在第一轴上，$y$ 在第三轴上。反号背景、探针与根对在两列使用完全相同的物理几何。不同格距的 $H_R$ 不要求有任何大小次序。

## 一团硬钉与留空的单站

设 $D$ 是带号的有理立方图样，平移到离局部原点足够远。具体取图样原直径的固定大倍数，使它与原点之间有空隙。$W$ 为给定这团硬钉的事件，
$$
  A=\frac{\mathbf1_W}{P(W)},\qquad
  L=\ell(A),\qquad m=E[A\sigma_0],\qquad
  V=A(\sigma_0-m),\qquad d=\ell(V).
$$
在此段原点只是局部坐标，即下文探针处。$\ell$ 是零场远端磁荷。则对充分大的 $R$ 有
$$
             |L|\le C_D/g_R,\quad |m|\le C_D g_R,\quad
                           1/2\le d\le1.                           \tag{3}
$$
实际上 $d$ 是只给定这团钉后原点到无穷远的协方差除以原二点。上盖用 DSS，下盖按[硬钉容量 (3) 后的比较](../../20261211-ising-kac-fold/extremal/capacity.md)得
$$
   d\ \ge\ 1-m_+(0)\lim_{z\to\infty}\frac{m_+(z)}{G(0,z)} ,
$$
其中 $m_+$ 将所有钉改为正号。直径 $\le aR$ 的图样离原点至少 $TaR$ 时，第一因子至多 $Cg_{TaR/2}$，极限至多 $C/g_{aR}$，取 $T$ 充分大。原点均值的界同样来自边界比较。

虽然 $E|V|$ 通常为常数量级，在图样的远端使用 $V$ 时可先将 $\sigma_0$ 换为给定半径固定小比例 $R$ 的小盒边界后的条件期望。此盒不碰 $W$。替换后仍记 $V$，它的均值仍为零，磁荷仍为 $d$，而 $E|V|\le C_D g_R$。这是使用单站探针取得 (1) 量级的必要步骤。

## 两团配对

取大整数 $s$，$h=\lfloor sR\rfloor$，$i=h e_1$，$y=K h e_3$，$K$ 是先固定的充分大整数。将上段一团整体平移至以 $i$ 为局部原点，仍写其权为 $A$，留空探针就是 $i$。另外一团是反射后翻号的精确镜像，归一权为 $B$，磁荷为 $-L$。二者同施给出 $\nu_R$。记
$$
   Z=\frac{\sigma_0\sigma_y}{G(0,y)},\qquad
   C_K(h)=E[Z\sigma_i\sigma_{\theta i}]-q_{2h},\qquad q_h=g_h^2.
$$
于是
$$
 \boxed{\quad
  \frac{\operatorname{Cov}_{\nu_R}(\sigma_0\sigma_y,\sigma_i)}{G(0,y)}
       =-C_K(h)Ld+O_{D,K}\big(g_R(q_h/q_R)s^{-\eta}\big),
                  \qquad C_K(h)\asymp_K q_h .
 \quad}                                                          \tag{4}
$$

先验下界由 GKS 给
$$
        C_K(h)\ge q_h\frac{G(y,\theta i)}{G(y,0)}-q_{2h}.
$$
沿轴的均匀缺口 $q_h-q_{2h}\gtrsim q_h$ 见[整表密度](panel.md)。比值为 $1+O(K^{-\eta})$，因为 $\sigma_{\theta i}-\sigma_0$ 投影到半径 $2h$ 界面后，磁荷零且一阶绝对矩 $O(g_h)$，再用[远端估计 (2)](../../20261211-tangent-uniqueness/transport/charge.md)。故可先定 $K$。上界由 Lebowitz 配对给出。

为证主式，将 $A-1,B-1,V$ 在各自半径 $h/5$ 的缓冲外作[有号投影](../../20261211-tangent-uniqueness/higher/signed.md)。三者可分别换成 $L\sigma_i,-L\sigma_{\theta i},d\sigma_i$ 的投影，误差依次至多
$$
                  C_{D}(g_h/g_R) s^{-\eta}
                    \ \times (1,\ 1,\ g_R) .
$$
此处 $V$ 用上段的改进一阶范数。偶部单独投影的上界由[严格偶融合](../../20261211-tangent-uniqueness/fk/fusion.md)将以上 $g_h/g_R$ 换成 $q_h/q_R$。$Z$ 在另两枚互离缓冲中对两个因子分别作条件投影后，上确界至多 $C_K$。因此以 $\alpha=q_h/q_R$ 有
$$
 \begin{aligned}
 E[AB]&=1+O_{D,K}(\alpha),\qquad
 E[ZAB]=1+O_{D,K}(\alpha),\\
 E[VB]&=-q_{2h} Ld+O_{D,K}(g_R\alpha s^{-\eta}),\\
 E[ZVB]&=-(q_{2h}+C_K(h))Ld+O_{D,K}(g_R\alpha s^{-\eta}).
 \end{aligned}
$$
最后一行只有 $V$ 而无 $B-1$ 时，奇部为零，偶部须用严格偶融合。以上各式中 $A,V$ 从不一起相乘。所求左侧正是
$$
            \frac{E[ZVB]}{E[AB]}
               -\frac{E[ZAB]E[VB]}{(E[AB])^2}.
$$
恢复原来未投影的 $V$ 不改变各期望。取 $s$ 大，缩小 $\eta$ 吸收 $O_{D,K}(g_R\alpha^2)$ 即得 (4)。

## 两个方向的推论

若 C 失败，按 t16x [容量稿末节](../../20261211-ising-kac-fold/extremal/capacity.md)取同边长、等正负数的固定有号图样 $D$，使 $L/u_R$ 在两列格距趋向严格异号的数，$u_R\asymp1/g_R$。在未反射的单团上作上述远移不改两列极限。先定 $K$ 再定充分大的 $s$，由 (3)–(4) 的误差与主项比较可令符号分别固定，且绝对值至少 $c_D g_R q_h/q_R$。$s,K$ 固定后，$G(0,y)\asymp_{K,s}q_R$ 且 $q_h\asymp_s q_R$。这给出 (2)。

反向在任一固定几何，(1) 沿实际归一切线有只依赖该切线的极限。对三个站分别移入半径 $\delta R$ 的光滑概率窗。按[镜奇恢复 (3)](mirror.md)，再投到三枚互离且不碰硬钉、半径为固定正比例 $R$ 的缓冲上，单站替换误差的上确界 $O(g_R\delta^\eta)$，其余各站的上确界 $O(g_R)$。乘积后再乘归一硬钉指标取期望，故在 (1) 的量级总误差为 $O(\delta^\eta)$，与硬钉概率无关。固定 $\delta$ 时用[硬钉替换](pin.md#镜上二点读出容量平方)传递所有带窗矩，再用 $u_R^2 g_R^2$ 的切线二点极限并送 $\delta\downarrow0$。若 C 成立便排除 (2)。实格距舍入时可将 $y$ 换为 $\lfloor KsR\rfloor e_3$，只动固定数目的格点，以上投影与磨光也说明该改动不影响结论。

在[整格拉伸](geometry.md)下，第一轴镜未保，因而镜上两站均值为零和 $\ell(B)=-L$ 的依据都不再齐全。即使换成保留的第三轴，物理图样也不同。这里用共同物理镜得到的是 (4)，还未找到在相同立方图样的条件下阻止 (2) 的符号原理。
