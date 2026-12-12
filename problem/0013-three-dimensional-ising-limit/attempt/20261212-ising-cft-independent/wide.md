# 小距离磁对作为热读数

取格距离 $a=|i-j|_\infty\ge1$，中心 $o$ 为中点就近取整，$e$ 自 $o$ 出发。写
$$
      \ell=L(\sigma_i\sigma_j)\asymp q_a/p_a,\qquad
      F=\frac{\sigma_i\sigma_j-G_0(i,j)}{\ell},\qquad
      T=A_e-q_1 .
$$
$\ell$ 的量级由[热荷 (4)](../20261211-tangent-uniqueness/thermal/charge.md)。采用[点型稿](point.md)的有界温、磁表，$C a\le l\le R$。圆点表示在实际宿主中居中。有某个 $\zeta>0$ 使
$$
 \boxed{\quad
    \|E[F^\circ\mid\mathcal O_l]\|_\infty\le C p_l,\qquad
    \|E[F^\circ-T^\circ\mid\mathcal O_l]\|_\infty
                           \le C p_l (a/l)^\zeta .
                  \quad}
 \tag{1}
$$
此外，若半径 $l$ 内无磁场，$f$ 为起点距中心 $b$ 的格键，$C_0 a\le b\le l/C_0$，则
$$
      \operatorname{osc}_l(F^\circ A_f^\circ)\le C p_b p_l .
 \tag{2}
$$
不要求温度为临界。用普通格点近对是为了保持真正的二点系数。这里不将 $E|F|$ 错估为 $C p_a$。

## 两点先共同投影

无场内盒中，给出两枚半径 $c a$ 互离小盒的共同外部，$\sigma_i\sigma_j$ 的条件均值绝对值至多 $C q_a$。小 $a$ 用常数。故 $F$ 先投到半径 $2a$ 后是上确界 $C p_a$ 的偶函数，用[偶混合 (1)](even.md)得 (1) 首式。$F^\circ$ 和 $A_f^\circ$ 分别在半径 $c b$ 盒投影后至多 $C p_b$，乘积再用偶混合给 (2)。

令 $f$ 在中心 $C_0a$ 内，$u$ 为它到最近一枚磁点的距离，至少按一计。对 $F^\circ A_f^\circ$ 及其后续偶投影，有
$$
   \|E[F^\circ A_f^\circ\mid\mathcal O_{C_1 a}]\|_\infty
                   \le C g_a g_u p_u/\ell,\qquad
   \operatorname{osc}_l(F^\circ A_f^\circ)
                   \le C (g_a g_u p_u/\ell)\,p_l/p_a .
 \tag{3}
$$
$C_1$ 充分大，第二式在 $l\ge C_2 a$ 时使用。以距最近磁点的 $u$ 取两小盒，另一磁点取半径 $c a$，用[单键振荡](variation.md)和磁点上盖。$u$ 有界时近两点直接给常数，另一点仍有 $g_a$。这证明首式，再用偶混合。若居中以外圈某一固定图样为准，上盖同样成立。

## 撤去局部磁场与温变

在半径 $b\ge C_2 a$ 的条件盒内撤掉实场，对 $F$ 的误差至多 $C p_b\omega_b$，其中 $\omega_b=b^3g_b/(R^3g_R)$。按[补场 (2)](strip.md)从外向内逐二幂加入。$j\gg a$ 的壳先用无场投影付 $C p_j$，壳差付 $C\omega_j$。在两磁点的共同 $O(a)$ 盒内，不能把最内的差直接用 $F$ 的无条件一阶矩支付。可将外层指数固定为已经加入的实背景，再在这一内盒作磁插值。若活动磁点离最近一枚磁点为 $u\le C a$（至少一格），三个自旋的乘积期望及相应分项至多 $C g_u^2 g_a$，同样分三个小盒。求和再除以 $\ell$ 给 $C p_a\omega_a\le C' p_b\omega_b$。由此并得带场时的 (1) 首式。

在撤场盒内再把内半盒热键移回临界。此项的**振荡**至多
$$
                   C p_b \frac{b^3p_b}{R^3 p_R}.
 \tag{4}
$$
确实导数为 $\operatorname{Cov}(F,A_f)$。比较两种外壁，可先按其中一种选择居中，差由 (2) 或 (3) 加上两枚均值的振荡之积控制，后者至多 $C p_b^2$。距中心 $v\gg a$ 的二幂壳因此付 $C v^3 p_v p_b$，而近端合计不超过
$$
       C \sum_{u\le C_0 a} u^3
             \frac{g_a g_u p_u}{\ell}\frac{p_b}{p_a}
                     \le C' a^3 p_a p_b .
$$
$j^3g_jp_j$ 在二幂求和中由最大尺度控制。乘上热剂量即为 (4)。对 $T$ 有相同振荡界，见[点型稿](point.md#两次回到临界)。

取 $b\asymp\sqrt{al}$。改场的绝对误差至多 $C p_l (b/l)^{3-\beta-d}$，温变的振荡是外壁上的偶函数振荡，故向 $l$ 投影后由[含场偶振荡](strip.md)再乘 $C p_l/p_b$。在恢复到临界的内半盒中，用[热秩一 (1)](../20261211-tangent-uniqueness/thermal/rank.md)。先将 $F-T$ 在 $C a$ 共同壳投影，上确界 $C p_a$，热荷为零，临界均值也为零。于是至 $b$ 盒取条件均值后所得偶函数至多 $C p_b (a/b)^{\zeta_0}$，再投至 $l$ 只付 $C p_l(a/b)^{\zeta_0}$。实际宿主居中去掉所有常数，得 (1)。$b$ 不足以容纳固定比例盒时，用 (1) 首式增大常数即可。

## 同尺度两枚热键的积分

在距两磁点 $C_*a$ 的完整无场盒中，任意更远的实际宿主允许含场。以下 $f,g$ 的起点都在 $C_0'a$ 以内，$C_*$ 在 $C_0'$ 之后固定充分大。则
$$
             \sum_{f,g}
              |\langle F;A_f;A_g\rangle|
                                  \le C a^6 p_a^3 .
 \tag{5}
$$
三阶写为
$$
   \ell^{-1} E\{\sigma_i\sigma_j
          [A_f^\circ A_g^\circ-E(A_f^\circ A_g^\circ)]\}.
$$
按[四个标签的配对界 (3)–(5)](pair.md)，在尺度 $a$、单位分别为 $g_a^{-1}$ 与 $p_a^{-1}$ 时，括号内保留完整热对收缩。使用该上盖只需零场内盒的投影表。单、双热标用[本地热投影](replace.md#结论)。热磁标的乘积先在近距 $u$ 付 $C p_u g_u$，再因奇性在外圈 $v$ 取得 $C g_v/g_u$，由[内区赔率](local.md#补充用途)。磁磁只须 $C q_u$。全部投影的小盒半径截至 $a$ 的固定小倍即可。$C_*$ 取到能容纳这些盒，居中和收缩常数一律在实际宿主上。第三近距离的有根森林证明遂可用。

这里 $i,j$ **固定**且相距 $a$，四标界的积分只对其余两标作。含一枚磁标的两点树可指定磁标为根，因组内第三近尺度可比，跨组代价也可对任一端作根。若同树两磁标，则先父后子。这样在[逆序计数 (5)](pair.md)中可把两枚磁标最先排列，它们至先前标的距离因子均为一。反序积分 $f,g$ 仍各有常数上盖，给 $C a^6 q_a p_a^2/\ell$，即 (5)。对重合键保留括号，未分开两份可能很大的积分。
