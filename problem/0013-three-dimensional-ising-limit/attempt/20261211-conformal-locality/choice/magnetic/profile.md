# 有界非均匀减键的局部首项与轮廓识别

用[整缝稿的带磁标解析界 (4)](../seam/trace.md)和[两侧幂 (2)](interval.md)。全格零场自由态的二点记为 $G$。对整张接缝上每条垂直键 $e_i$，$i\in\mathbb Z^2$，用强度

$$
         J_i=\beta_c-w_i/\mathcal D_R,\qquad
         0\le w_i\le B,\qquad \mathcal D_R=R^2p_R .
$$

记所得二点 $G_w$。取 $r$ 充分大，$r/R$ 充分小。令 $x,y$ 离某个接缝中心 $o$ 的距离至多 $C_0 r$，相互间距至少 $c_0 r$。两点可在镜面两侧的任一侧，也可直接在接缝上。以下常数可依赖 $B,C_0,c_0$。有 $\zeta>0$，使

$$
   \boxed{\begin{aligned}
    G(x,y)-G_w(x,y)
       &=q_r\frac{\mathcal D_r}{\mathcal D_R}
                         \left[L_{x,y;r}(w)+O((r/R)^\zeta)\right],\\
    L_{x,y;r}(w)
       &=\frac{1}{q_r\mathcal D_r}
           \sum_i w_i\,\operatorname{Cov}_0(\sigma_x\sigma_y,\varepsilon_{e_i}).
   \end{aligned}}                                                   \tag{1}
$$

这里全平面求和为普通绝对收敛和，$L$ 的各项系数非负，且

$$
            c\le L_{x,y;r}(1)\le C,\qquad
       L_{x,y;r}({\bf1}_{|i-o|_\infty\ge M r})\le C M^{-\zeta}
                                      \quad(M\ge1).                 \tag{2}
$$

误差相对于显示的磁与热单位，不对 $L(w)$ 很小的输入声称相对于 $L(w)$ 的误差。

## 两道截片相减

对 $s\ge C_1r$，以同一中心截取半宽 $s,2s$ 的接缝方片，仅在片内改为 $\beta_c-z w_i/\mathcal D_s$，其它键完整。记两张截片图的二点相减后除以 $q_r$ 为 $H_s(z)$，小片减大片。由[带磁标级数证明](../seam/trace.md)，有与 $r,s,R,w$ 无关的 $d>0$ 使

$$
   \sup_{|z|\le 4d}|H_s(z)|\le C,\qquad
   0\le H_s(z)\le C q_s/q_r\qquad(0\le z\le 2d).                   \tag{3}
$$

前式中 $z$ 为复数，分母在小圆盘无零点，两片用同一 $\mathcal D_s$。后式仅对实数，$C_1$ 足够大时两图有共同的固定比例 $s$ 内区。以该内区自由图和全正外壁夹住，差由 GHS 至多为两个正边界磁化之积；键至多临界，故为 $O(q_s)$。此步也适用于大图不截片。

对任意小固定 $\epsilon>0$，两阶导数遂有

$$
      |H_s'(z)|+|H_s''(z)|\le C_\epsilon (q_s/q_r)^{1-\epsilon}
                                      \quad(0\le z\le d).          \tag{4}
$$

为证取固定 $N>2/\epsilon$。在 $z$ 的右方以 $N$ 个等距节点（含 $z$）求导 $j=1,2$，节点步长 $\ell=c_{N,d}(q_s/q_r)^{1/N}$，保持节点落在 $[0,2d]$。用次数 $N-1$ 的插值权，(3) 的实轴界给 $C_{N,d}\ell^{-j}q_s/q_r$；Taylor 余项由复盘界给 $C_{N,d}\ell^{N-j}$。这证明 (4)，包括单侧端点零。首片 $s_0=\lceil C_1r\rceil$ 本身同样有普通的一、二阶导数界。

## 在线性尺度内求和

记 $b=2-2\alpha<1$，取 $\epsilon$ 充分小使 $a=2\alpha(1-\epsilon)>b$。用 (4) 和[两侧幂](interval.md)得

$$
        \frac{\mathcal D_s}{\mathcal D_r}
           (|H_s'(z)|+|H_s''(z)|)
                        \le C (r/s)^{a-b}.                         \tag{5}
$$

每个环的 $H_s'(0)$ 正是该环全格协方差加权和除以 $q_r\mathcal D_s$。按二幂求和给 (2) 的上界与尾界。下界取一片距 $x,y$ 都可比于 $r$ 的固定比例方片，用[热臂分离 (1)](../../../20261211-tangent-uniqueness/thermal/separation.md)逐键给 $c q_r p_r$，共有可比于 $r^2$ 枚键。

取小固定 $\lambda>0$，由 $\mathcal D_s/\mathcal D_R\le C(s/R)^\eta$，当 $s\le\lambda R$ 时 $z_s=\mathcal D_s/\mathcal D_R\le d$。逐环代入 $z_s$ 并扣去一次项，剩余除以 $\mathcal D_r/\mathcal D_R$ 后由 (5) 上盖为

$$
        C\,(r/s)^{a-b}(s/R)^\eta .
$$

首片也有相同量级的余项。取 $s=s_0,2s_0,\ldots$ 至最后一枚截片半宽 $L\asymp\lambda R$，上述误差和为 $O((r/R)^\zeta)$，可取任意 $0<\zeta<\min(a-b,\eta)$。其余一次项按 (2) 的尾界处理；未截片与末片的实际二点差除以 $q_r$ 后至多 $C q_L/q_r$，再除 $\mathcal D_r/\mathcal D_R$ 至多 $C_\lambda (r/R)^{2\alpha-b}$。这给出 (1)。

## 同一全格切线上的空间轮廓

取有界非负的两个轮廓 $b_1,b_2$，$w_i^j=b_j(i/R)$。若两者在某一共同连续点 $z$ 有不同取值，则对每个足够小的固定 $\nu>0$，可以在 $z$ 附近高度及水平间距均可比于 $r=\lfloor\nu R\rfloor$ 的两枚磁窗上读出严格差，方向由 $b_1(z)-b_2(z)$ 确定。这里并不要求两轮廓全局有序。确实，由 (2) 先取 $M$ 大使 $M r$ 之外差权费用小于主项的四分之一。再取 $\nu$ 小使 $M r$ 内的两份权均近似各自的点值，并使 (1) 的余项足够小。于是 $G_{w^2}-G_{w^1}$ 在小窗间至少有 $c q_r\mathcal D_r/\mathcal D_R$ 的同向差。两窗各取物理积分一且支在相应位置的非负平滑密度，按原全格磁单位读数即可。

因此[有限热强度的整面极限](../seam/entire.md)在**同一原磁切线及同一热单位**下，确定非负有界局部 Riemann 可积减键轮廓的几乎处处取值。反过来，几乎处处相等的两份此类轮廓给同一极限，由该稿有限片系数的 Riemann 积分及大截片比较即得。若用其 $\lambda_R$ 作热单位，(1) 中的 $w$ 要乘 $p_R\lambda_R\asymp1$，同一单位比对两图同时出现，不影响上述识别。

若两份经典轮廓又处处有序且在连续点有严格差，用[有序热接触](contact.md)及[接缝图样](join.md)即可把一处窗差传到任意固定分离的体点对、每枚内键及一对精确镜像。(1) 还给出[有限整面严格序](interval.md)的另一种证明。此处并未让 $B$ 随 $R$ 发散，或在不同零场切线之间对消 $L_{x,y;r}$。
