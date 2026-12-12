# 将两枚内标放回竖键

ising-04，Lacia。沿用 [内向两臂 (1)–(6)](local.md) 的题定模型、有限图、记号和上游候选输入。写 $H=B_{32s}(z)$，竖键强度在此统一取 $\lambda$，其它地方可任意固定在先前所给范围内。令
$$
      V=\sum_{x\in H}\sigma_{x,1}\sigma_{x,2},\qquad
      B=\sigma_i\sigma_j,\qquad b=\lambda u_s .
$$
这里 $i,j$ 是 $\mathcal B_{2Ks}(z)$ 外的固定站。对任一固定 $\eta>0$，若 $0<b\le b_\eta$，$s$ 充分大，且
$$
                          w_z(s)\ge\eta\,w_z(Ks),
$$
则
$$
   \boxed{\qquad
      \operatorname{Cov}(B,V)\ \ge\
                     c_\eta b\,u_s w_z(s) .\qquad}                \tag{1}
$$
不需要外图规则。$K$ 及 $b_\eta$ 如 [内向稿](local.md)，后者可以减小。证明的关键是同层插入时用**两条**竖键，留一枚原格二点在远离两根的另一层。

## 竖键的正系数

下标零指只撤去 $H$ 中竖键的洞图期望。取 $Z(h)=E_0 e^{hV}$，$N(h)=E_0 B e^{hV}$。则
$$
             N' Z-N Z' \quad\text{的全部 Taylor 系数非负}.          \tag{2}
$$
正是 [竖键传递的正系数](../relative/continuity.md#挖洞后的全部同位矩) 的双副本方法。在相同洞图上用两份独立自旋，$h^k$ 系数的两倍乘 $k!$ 等于
$$
 E_0[(B(\sigma)-B(\tau))(V(\sigma)-V(\tau))
                                    (V(\sigma)+V(\tau))^k].
$$
每个差或和展开成 $S,T$ 单项式都是非负系数，折叠边也如此。常数项和一次项分别为 $\operatorname{Cov}_0(B,V)$ 与 $\operatorname{Cov}_0(B,V^2)$。由 [内向稿 (3)–(4)](local.md) 得 $1\le Z(\lambda)\le C$。于是
$$
     \operatorname{Cov}(B,V)
       \ge c\{\operatorname{Cov}_0(B,V)
                                      +\lambda\operatorname{Cov}_0(B,V^2)\}.
                                                                    \tag{3}
$$

## 两根避管

令 $w=w_z(Ks)$。可设 $w>0$。由 [内向稿 (2)](local.md) 有 $\sum_{a,c\in U} F^0(i,j;a,c)\gtrsim_\eta s^6 q_s w$，其中 $U=\mathcal B_{8s}(z)$。因逐项上盖 $C q_s w$，可只留
$$
                  F^0(i,j;a,c)\ge c'_\eta q_s w                    \tag{4}
$$
且两空间位置相距至少 $\epsilon_\eta s$ 的项，并有至少 $c''_\eta s^6$ 项。确实，先选右侧阈值够小，再用所删近对的总数上盖。可再固定两枚标记的物理层，至多损失因子四。以下 $a=(x,\ell),c=(y,m)$ 始终表示保留的一项。

用双电流第一色四源 $i,j,a,c$、第二色无源，按 $ia\mid jc$ 分离，完整两根记为 $L,M$。以 $W$ 表此类记录的质量，除以无源配分平方。由 [分离恒等式](../../20261211-tangent-uniqueness/thermal/hit.md#颜色与路径)，$W(\text{全部})=F^0(i,j;a,c)$。对于在 $B_{12s}(z)$ 一层内、与本层标记有至少 $\theta s$ 距离的半宽 $d\le c_\theta s$ 小盒 $J$，
$$
      W((L\cup M)\cap J\ne\varnothing)
                            \le C_\theta w q_s(d/s)^{2\alpha}.      \tag{5}
$$
若小盒以 $a$ 为中心而只数 $M$，则为
$$
                  W(M\cap J\ne\varnothing)
                               \le C_{\eta} w q_s(d/s)^{\alpha}.    \tag{6}
$$
同理交换两根。

说明这里对 [小盒命中 (2)–(3)](../../20261211-tangent-uniqueness/thermal/hit.md) 的使用。洞内两层脱开，各估计盒在自己一层有完整原格缓冲。另一层的标记即使投到相同空间位置，也是一枚相隔完整缓冲的外标。把该稿的 $p(r)$ 换成两枚外根第一次触及 $\partial\mathcal B_{Ks}$ 的事件概率 $w_z^0(Ks)\asymp w$。它只读外部，故在给定完整小盒外、付局部单站臂或异域小盒臂时原样保留。补边后，$M$ 碰 $a$ 邻域的必要条件是 $a$ 的一枚 $D$ 单站臂和小盒的 $E$ 臂，另一端还需 $c$ 的 $E$ 单站臂。分区反向关联给 (6)。

对 (5)，把小盒全接成一点，接线前后 $F^0$ 的绝对差至多 $C_\theta w q_s q_s/q_d$。这是 [接线比较 (6)](../../20261211-tangent-uniqueness/thermal/hit.md#接线前后的总质量)，在局部缓冲外的两份自旋密度差至多 $C_\theta q_s/q_d$。乘上 $S_i T_j S_a T_c$ 后翻转未达外条件壁的簇，并对 $a,c$ 各付一枚局部单站臂，故可以保留 $w q_s$。接线后 $L$ 碰到新点的质量按一访公式，以一枚新点到 $a$ 的二点上盖 $C_\theta q_s/g_d$，乘两根分别到新点和 $c$ 的分离质量，后者由外事件和单臂至多 $C_\theta w g_s^2/g_d$。$M$ 碰小盒同理。未碰质量随接线不增，理由是给定两根记录后外配分比单调。由 $q_s/q_d\lesssim(d/s)^{2\alpha}$ 得 (5)。这里的上游单层局部比较只在洞内远离竖键的位置使用。所有上盖保留同一外事件概率，允许该概率任意小。

## 两枚标记在不同层

若 $\ell\ne m$，在 $\ell$ 层内从 $a$ 引固定半宽 $\delta s$ 的粗管到 $a'=(y,\ell)$，中心线为线段。由 (6) 先使 $M$ 避开 $a$ 周围半宽 $\theta s$ 的小盒，损失小于 (4) 右侧的四分之一。其余线段用 $O(1/\delta)$ 个半宽 $O(\delta s)$ 的小盒，取 $\delta\ll\theta$。由 (5)，损失至多 $C_\theta wq_s\delta^{2\alpha-1}$。因 $2\alpha>1$，可使 $M$ 避开整个粗管且至少留下一半 (4) 的质量。管宽为固定正比例，比例可依 $\eta$。

固定这样的 $M$ 后，剩下的 $ia$ 根的总权是乘上 $Q_{H_0-M}(i,a)$。这里 $H_0$ 表洞图，$H_0-M$ 是删去 $M$ 的余图，乘数只读 $M$ 及 $H_0$。若 $i$ 或 $a$ 缺失则该项为零。从 $a$ 至 $a'$ 的整条管还有完整原格邻边。沿管使用 [任意铁磁外图的局部 Harnack (3)](../../20261211-tangent-uniqueness/harnack/extension.md#内区的-harnack-与一枚中转盒)，仅需固定步数，得 $Q_{H_0-M}(i,a')\gtrsim_\eta Q_{H_0-M}(i,a)$。重新汇总即得
$$
                   F^0(i,j;a',c)\ \gtrsim_\eta\ wq_s .
$$
每个 $y$ 的原标记选择至多 $C s^3$，所以至少有 $c_\eta s^3$ 个不同的 $y$ 得到这一同位下盖。由 (1) 的两项分离公式，即 [内向稿 (1)](local.md)，$\operatorname{Cov}_0(B,V)\gtrsim_\eta s^3 q_s w=u_s w$。这足以由 (3) 推出本页 (1)。

## 两枚标记在同一层

若 $\ell=m$，在另一层从 $a'=(x,3-\ell)$ 至 $c'=(y,3-\ell)$ 引同样的粗管。这条管与两标都相隔完整缓冲，故只用 (5)，同样至少保留一半 (4) 的质量，要求 $L,M$ 均避开管。余图二点满足
$$
                  Q_{H_0-L-M}(a',c')\ge c_\eta q_s.
$$
沿管用固定步数的局部 Harnack，先移到与 $a'$ 距离为管宽固定小倍的点，再用 [内点下盖 (5)](../../20261211-tangent-uniqueness/harnack/local.md#完整内盒的两点)。若两点本来就在一个足够小的内盒，直接用该下盖。

给定 $L,M$ 后，把原先的双无源余图改为第一色带 $a',c'$，第二色无源。恰给上述二点乘数。而第一色六标、第二色无源的记录中，$i,j$ 分量仍分开。故由换源，
$$
  \operatorname{Cov}_0(B,\sigma_a\sigma_{a'}\sigma_c\sigma_{c'})
                      \ \ge\ c_\eta w q_s^2 .                       \tag{7}
$$
确实，在六标试验里将 $i,j$ 换到第二色得到的两份期望乘积恰是 $i,j$ 同分量的权。所留部分只取 $ia\mid jc$ 并另接 $a',c'$，可忽略其它分离方式。这里两条竖键只作为读数，并未在洞图预先加回。

对保留的有序点对求和，其余点对各项非负，得 $\operatorname{Cov}_0(B,V^2)\gtrsim_\eta s^6 q_s^2 w$。因此 (3) 给出 $\operatorname{Cov}(B,V)\gtrsim_\eta b\, u_s w$。两种情形中 $w\ge w_z(s)$，完成 (1)。
