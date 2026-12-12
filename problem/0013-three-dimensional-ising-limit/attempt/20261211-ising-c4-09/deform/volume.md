# 真实伸缩下低阶零点熵的体积项

沿用[全阶熵稿](entropy.md)的原格、窗 $v$、$p_n,S_q,H_q$、热方向 $b$ 及候选输入。另用 t13s [全尺度行和与滑动幂](../../20261211-tangent-uniqueness/REFERENCE.md#基础估计)。本页的方差单位按固定质量的磁窗书写，专为微分真实格距。设
$$
   \bar v_j(R)=\int_{[0,1)^3}v((j+z)/R)\,dz,\qquad
   Y_R=R^{-3}\sum_j\bar v_j(R)\sigma_j,\qquad
   V_R=E Y_R^2,\qquad
   L_R=-\tfrac12\mathcal D\log V_R,\qquad \mathcal D=R\partial_R .
$$
$\bar v_j$ 是格胞平均。$Y_R$ 与热方向稿的磁窗只差一个整体正倍数，$p_n$ 与 $b$ 都不变。$\mathcal D$ 在原格上真实改变 $R$，$\partial_b$ 固定 $R$ 只动短键，两者都包含方差单位变化。

## 结论

设 $1/2<\alpha\le\beta<3/4$ 是滑动磁幂两端。对每个固定
$$
                   \frac12<q<q_-=\frac{3}{2(3-\alpha)}
$$
存在 $C_q(v)>0$ 和 $\delta>0$，对全部充分大的正实宽度有
$$
 \boxed{\begin{aligned}
    S_q&=C_q(v)\,\frac{R^3}{(R^3\sqrt{V_R})^{2q}}
                                     (1+O(R^{-\delta})),\\
    (1-q)\mathcal D H_q &=3-6q+2qL_R+O(R^{-\delta}),\\
    -(1-q)\partial_b H_q &=2q+O(R^{-\delta}).
 \end{aligned}}                                                     \tag{1}
$$
这里 $0<c_v\le L_R\le C_v$。因而存在 $\eta_v>0$，对每个固定 $q\in(1/2,1/2+\eta_v)$ 和一切充分大的实宽度，$\mathcal D H_q$ 严格为正且有正下盖，$\partial_b H_q$ 严格为负。对整个 $q\in(1/2,q_-)$，若 $S\ge R$ 均充分大，还得到
$$
        (1-q)(H_q(S)-H_q(R))
                    \ge (3-6q+2q\alpha)\log(S/R)-C_{q,v} .         \tag{2}
$$
最后一句用 $V_R\asymp g_R^2$ 及滑动磁幂即可。特别是此段熵趋向无穷。该真实伸缩定号尚未延及具有有限极限的熵。

## 固定质量窗的速度下盖

记 $G(n)=E\sigma_0\sigma_n$。沿任意坐标轴，$G$ 关于该坐标的绝对值非增。以 $n_i\ge0$ 为例，取交换 $n$ 与 $n+e_i$ 的键镜面。先在镜像自由盒中把每对自旋写成对称和与反对称差，各除以二。给定每对中哪种读数非零，两个区域各为零场铁磁图，跨镜面的键只依赖该区域选择。故 $G(n)-G(n+e_i)$ 是两枚反对称读数二点的两倍，非负。送自由盒至全格即得。

由此及行和，
$$
                    G(n)\asymp g_{1+|n|_\infty}^2 .                \tag{3}
$$
上盖由轴上单调性。为核对下盖，在 $Q_r$ 内 $\sum G\gtrsim r^3g_r^2$。各薄层 $|n_i|\le\epsilon r$ 的并对总和的贡献至多 $C(\epsilon+r^{-1})r^3g_r^2$。确实固定一坐标后，另两坐标用上盖与 $g_l^2/g_r^2\lesssim(r/l)^{2\beta}$ 求和，$2\beta<2$。故对固定小 $\epsilon$，在各坐标绝对值都大于 $\epsilon r$ 的地方有一点 $G\gtrsim g_r^2$。用逐坐标单调回推，得到 $Q_{\epsilon r}$ 的下盖，常数倍换算即为 (3)。

置 $\Phi(x)=\int v(y+x)v(y)\,dy$，它非负且在原点附近有正下盖。按格胞 Riemann 和，有
$$
   -\mathcal D V_R=R^{-3}\sum_n G(n)
           (3+x\cdot\nabla)\Phi(x)\big|_{x=n/R}+O_v(g_R^2/R).
$$
直接求导磁窗，$-\mathcal D Y_R$ 用同样格胞积分作用于 $3v+x\cdot\nabla v$，再在方差的两腿分别替换，分部积分即得。误差由紧支与行和控制。把散度逐轴换为
$(n_i+1/2)\Phi(n/R)-(n_i-1/2)\Phi((n-e_i)/R)$ 的和，误差仍同阶。格上分部给
$$
   -\mathcal D V_R=R^{-3}\sum_{n,i}(n_i+1/2)\Phi(n/R)
                    [G(n)-G(n+e_i)]+O_v(g_R^2/R).                  \tag{4}
$$
各项非负。取 $i=1$，只留 $dR\le n_1\le aR$、其余两坐标绝对值至多 $dR$，其中 $a$ 在 $\Phi$ 的正区内，$0<d\ll a$。固定两横坐标，前因子下盖为 $c_v dR$，余差望远镜求和后由 (3) 和滑动幂下盖为 $c g_{dR}^2$，只需先选充分小的固定 $d/a$。故 $-\mathcal D V_R\gtrsim_v g_R^2$。上盖由光滑窗换入与行和直接得出。结合 $V_R\asymp g_R^2$，即得 $L_R$ 的两界。

## 固定微观剂量

记
$$
 \mathcal P_R(H)=R^{-3}\log E e^{H\sum_j\bar v_j(R)\sigma_j},
 \qquad I_R=\int_0^\infty\mathcal P_R(H) H^{-1-2q}\,dH .
$$
令 $\pi(h)$ 为齐次场 $h$ 的单位体积对数配分差，以零场为基准。按[熵稿 (5)](entropy.md)，换元 $H=(2x/V_R)^{1/2}R^{-3}$ 有
$$
            S_q=\frac{2^{q+1}}{A_q}
                     \frac{R^3}{(R^3\sqrt{V_R})^{2q}} I_R .        \tag{5}
$$
置 $\gamma=3/(3-\alpha)=2q_->1$。在 $0<H\le1$ 有
$$
              m(H)\le C H^{\gamma-1},\qquad
        0\le\mathcal P_R(H)\le C_v H^\gamma .                      \tag{6}
$$
第一式来自小剂量下 $H\asymp 1/(s^3 g_s)$、$m(H)\asymp g_s$ 和 $g_s\lesssim s^{-\alpha}$。第二式对场积分，磁化用全格齐次 $H\|v\|_\infty$ 的 FKG 上盖。$H\ge1$ 时 $\mathcal P_R(H)\le H\int v$。

有如下定量体积逼近，
$$
     \left|\mathcal P_R(H)-\int_{\mathbb R^3}\pi(Hv(x))\,dx\right|
                          \le C_v R^{-1/2}(1+H).                  \tag{7}
$$
在包含支撑的固定倍 $R$ 盒切出边长 $l=\lfloor\sqrt R\rfloor$ 的格方块，可将外盒增至方块的整并。删去穿块边及外壁边，每条边对对数配分差的影响至多 $2\beta_c$，总体费用除以 $R^3$ 后 $O(1/l)$。该论证先在任意更大自由盒成立，再取无限体积极限。块内改成中心的常场，费用至多 $O_v(H l/R)$。齐次边长 $l$ 方块的单位体积对数配分差与 $\pi$ 相差 $O(1/l)$，将任意大立方体切成这些小块，余条带体积相对量趋零，按同一删边界可证极限存在及此速率。$\pi$ 的 Lipschitz 常数至多一，再作一次 Riemann 和即得 (7)。

由 (6)、(7)，
$$
       I_R=I_\infty+O(R^{-\delta_0}),\qquad
       I_\infty=
        \left(\int v^{2q}\right)\int_0^\infty\pi(h)h^{-1-2q}\,dh
                       \in(0,\infty) .                            \tag{8}
$$
具体用 $H=R^{-a}$ 切分，低段代入 (6) 及其极限版给 $O(R^{-a(\gamma-2q)})$，高段用 (7) 给 $O(R^{-1/2+2qa})$，固定小 $a>0$ 即可。正性由 GKS 及独立站齐次压强下盖 $\pi(h)\ge\log\cosh h$。由 (5) 已得 (1) 第一式。

## 两种导数

由 (8) 本身不能直接对 $R$ 求导。取 $|\tau|\le1$，固定基准 $R$，写
$$
      J_R(\tau)=e^{3\tau} I_{R e^\tau}
           =R^{-3}\int_0^\infty \log E
                  e^{H\sum_j\bar v_j(R e^\tau)\sigma_j}
                                           H^{-1-2q}\,dH .
$$
每个实强度下，$\tau$ 导数等于对源求导后取场中均值。再求一阶，除源的二阶项外另有方差非负。各阶至二阶的源系数导数皆为 $O_v(H)$ 且至多在 $C_v R^3$ 枚站非零。由 FKG 和 (6)，第一阶导数绝对值及第二阶导数负部在乘入 $R^{-3}$ 后都由
$$
                 C_v\min(H,H^\gamma)
$$
控制。右侧可按 $H^{-1-2q}\,dH$ 积分。因此 $J_R$ 可微，且 $J_R(\tau)+C\tau^2$ 凸，常数与 $R$ 无关。由 (8)，$J_R(\tau)$ 在本段与 $I_\infty e^{3\tau}$ 的一致误差为 $O(R^{-\delta_0})$。在零点取步长 $R^{-\delta_0/2}$ 的左右差商，凸性夹逼给
$$
     J_R'(0)=3I_\infty+O(R^{-\delta_0/2}),\qquad
                \mathcal D I_R=O(R^{-\delta_0/2}).                 \tag{9}
$$
这样 (5) 的真实伸缩导数就是 (1) 第二式。

对热导数，在固定 $H$ 处取[热方向 (8)](thermal.md)，用 GKS 和 $b_j\ge0$，得到
$$
  0\le\partial_b\mathcal P_R(H)
       \le\min\{C_v\min(H,H^\gamma),\,2R^{-3}\sum_j b_j\}.
$$
第一项来自磁化和，第二项来自键值有界。按热方向稿的 $b_j$ 上盖，$\sum b_j\lesssim R^D$，其中 $D<2$。对 $I_R$ 可在固定 $R$ 下把热导数放到积分内，理由同熵稿 (5)，零处为 $O_R(H^2)$。再次在 $R^{-a}$ 分段，得
$$
      \partial_b I_R
           =O(R^{-a(\gamma-2q)}+R^{D-3+2qa})=O(R^{-\delta_1})
$$
对充分小的 $a,\delta_1>0$ 成立。结合 $\partial_b V_R=2V_R$，(5) 的热导数给 (1) 第三式。可取 $\delta=\min(\delta_0/2,\delta_1)$。最后由 (4) 所得 $L_R\ge c_v$，选 $\eta_v$ 使 $3-6q+2q c_v>0$ 并位于 $q_-$ 以下，完成定号。

## 适用边界

(1) 从固定原格的正实剂量求出，与[全阶熵稿 (2)](entropy.md)中固定格宽先令 $q\downarrow1/2$ 的顺序不同。这里无需对未定标的点二点选取纯幂。若删去 $I_R$ 的体积项，(8) 的相对误差一般不够恢复磁切线的有限读数。在 $q>q_-$ 时直接沿用 (8) 的低剂量积分上盖也会失效。
