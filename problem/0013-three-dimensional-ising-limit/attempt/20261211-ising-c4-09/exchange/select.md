# 只替换自选的一部分胞

Lacia，ising-09。采用 10 端[压缩 (1)–(6)][cost]、[重叠摊开 (1)–(7)][overlap]、[祖先费用 (2)、(4)–(10)][ancestor]、[真探针 (1)、(6)][probe]及本端[同格切口 (1)–(4)](cut.md)的候选输入。以下单独证明压缩时保留任意未选部分的费用，供[摊开后的变分](slope.md)使用。要求控制误差对选胞规则的上盖，不能只用全层量的平均式。候选，未独立核验长链。

## 设置

实际磁切线 $X$ 及 $Y=X(k\,\cdot)$，$k=2,3$ 之一，$f$ 是与源域 $D$ 分离的非负光滑紧支体概率窗。全部几何与参数取[压缩 (1)][cost]，其中非负试验源 $u$ 是 $D$ 内有界紧支密度，$\mu=u\,dz$，$h=u/t$，$t>0$ 小，$g_j^2=K_j=K_X(r_j)$，$r_j=2^{-j}$。记
$$
 \begin{split}
   A(h)&=b_X(h)[f]-\epsilon(Q_X(h)+m_X(h)[f])-\Lambda(h),\\
   B(u)&=-b_Y(u)[f]+\sum_{i\ge0}v_i R_i(u),\qquad
   P(u)=(\delta+w_\infty)|u|+\zeta S(u),\\
   S(u)&=\sum_{i\ge0}a_i g_i^q\,
                  \mathbb E_\tau\sum_{P_i\in\mathcal P_i^\tau}\mu(P_i)^{q+1},
              \qquad q\ge3\ \text{固定整数}.
 \end{split}
$$
$\epsilon,\delta,\zeta>0$。$A_{\le J}$ 表仅将 $\Lambda$ 的两种胞费截在 $i\le J$，$A$ 的其余项不变。$v_i\ge0,\ \sum v_i=w_\infty,\ W_J=\sum_{i>J}v_i$。$R_i$ 为 $Y$ 的平移平均分盒磁荷和。这组代价不加 $\Psi$ 及平方奖励。取 $1\le a_i\le C\log(2+i)$ 非减、趋于无穷，相邻比有界。选权时可在[可数对角](../polar/tail.md#同时选取权)中将第 $l$ 次加一推至 $i\ge 2^l$，再乘联合紧化所用的 $[1,2]$ 内非减因子。

取有以下共同上盖与下盖的输入族，足够细球的 $X$ 归一荷一致小到可用上引各稿。
$$
   |\mu|\le C,\qquad b_Y(u)\ge d_0>0\quad(\mu\text{ 几乎处处}),\qquad
   \sup_z\sum_{i\ge0}a_i [g_i \mu(B_{r_i}(z))]^q\le C.             \tag{1}
$$
末项对[压缩 (1)][cost]的有密度上限极大列成立。沿任意子源向下删除，$DB$ 有统一上盖，$-DA\ge0$，故 $S'_u\le C$ 在 $\mu$ 几乎处处。平移核在直径小于半胞时有正下盖，给该处 (1) 末项。对任意中心若前 $n$ 层最细有质量的球为第 $j$ 层，在此球取好点，所有 $i\le j$ 的对应球扩大两倍即由这同一好点控制，最后令 $n$ 增大。

在第 $J$ 层取均匀随机平移 $\sigma$，胞记为 $C$，置
$$
       x_C=Q_X(h_C),\qquad y_C=Q_Y(u_C),\qquad
             M_C=\mu(C),\qquad d_C=M_C-y_C .
$$
忽略空胞。$d_0 M_C\le y_C\le M_C\le C_0 x_C$，前者由 GHS，末项用[同支撑的容量比较](../tail/charge.md#随机分组)及 $t\le1$。每胞配任意概率体密度 $\rho_C$，支于胞心的 $A_0 r_J$ 球及 $D$ 内，紧支，上盖 $A_0r_J^{-3}$，$A_0$ 固定。允许相邻密度重叠，选择关于 $\sigma$ 可测。可取 10 端的收缩卷积。以 $x'=\sum x_C\rho_C,\ m'=\sum M_C\rho_C$ 表全摊开的两个背景。

为避免与其它记号混淆，以 $E_j=g_j^2\mathbb E_\tau\sum_{P_j}Q_X(h_{P_j})^3$ 记 $X$ 能量，$T_j$ 为相应的磁荷和。$\tau$ 是费用所用的独立平移。对充分小固定 $\gamma>0$ 写
$$
                 H_J=2^{-\gamma J}+\sum_{l\ge0}2^{-\gamma|l-J|} E_l .
$$

## 一次选择的三条界

存在非负误差 $e_J(\sigma)$，使
$$
                  \mathbb E_\sigma e_J\le C\log(2+J)\,H_J.         \tag{2}
$$
可把任何有限组下列费用同时放在 $e_J$ 内，常数不依输入总峰值、$t$ 和选择方法。具体地，对任意胞编号子集 $I$，使用
$$
 \begin{aligned}
    \widehat h&=\sum_{C\notin I}h_C+\sum_{C\in I}(1+\alpha_C)x_C\rho_C,\qquad
    \widehat x=x'+\sum_{C\in I}\alpha_C x_C\rho_C,\\
    \widehat u&=\sum_{C\notin I}u_C+\sum_{C\in I}y_C\rho_C,\qquad
    m_I=\sum_{C\notin I}u_C+\sum_{C\in I}M_C\rho_C .
 \end{aligned}
$$
$\alpha_C$ 可为与输入、平移及位置有关的任意实可测函数，$|\alpha_C|\le1/2$。有
$$
 \boxed{\begin{aligned}
     A(\widehat h)-A(h)
          &\ge A_{\le J}(\widehat x)-A_{\le J}(x')-e_J ,\\
     B(\widehat u)-B(u)&\ge -W_J\sum_{C\in I}d_C-e_J ,\\
     P(m_I)-P(u)&\le e_J,\qquad
       \int |P'(m_I)-P'(m')|m'\le e_J,\qquad
                \|P'(m')\|_\infty+\|P'(m_I)\|_\infty\le C .
 \end{aligned}}                                                    \tag{3}
$$
这里 $P'$ 是额外正源的导数密度。关键是第二行中 $d_C$ 只在 $I$ 上相加，第一行的右边却在**同一张** $x'$ 上变化。以下各式不要求正剂量的跨表增量有序。

## 逐个编号的替换

先说明[重叠稿][overlap]的证明如何给出统一于选择的粗层误差。对 $X$ 考虑两种配置。每份编号的输入或为 $h_C$，或为 $\theta_C x_C\rho_C$，$1/2\le\theta_C\le3/2$ 可随位置变。变化的编号只在 $h_C$ 与 $x_C\rho_C$ 间互换，任意其余编号保持其输入。则 $Q_X,m_X[f],b_X[f]$ 及 $\Lambda_{\le J}$ 的绝对变化之和有一份共同上盖，其 $\sigma$ 期望至多 $C H_J$。

确实按固定次序逐胞换，每个编号至多换一次。取支配表 $h+2x'$。给[祖先稿 (5)][ancestor]和[重叠稿 (6)][overlap]中的小盒荷以该表的局部上盖。相对于 $h+x'$ 只多固定倍，因为 $Q_X(2z)\le2Q_X(z)$。重叠稿 (5) 的混合损失上盖可直接取 $v_*=2\sum x_C\rho_C$ 在有关邻胞求和，其后用的密度上盖只改变常数。切口损失一项始终用原表 $h$，不以可变的 $\theta_C$ 替代被切开的胞。远层的上盖 $A_l(C),J_C$ 仍用原表的球荷乘固定大常数。因实际更换的编号始终保持独算荷到三次精度，单胞主项仍抵消。故[真探针 (6) 后][probe]和重叠稿 (5)–(6) 的逐胞绝对费用均由与 $\theta,I$ 无关的原费用乘固定常数支付。

对祖先费用，多出的外背景衰减只用到[重叠稿 (4)][overlap]的下盖。每份当前输入至少为对应标准配置的一半，故该下盖仍成立，由凹性只损失二倍。因而[祖先稿 (9)][ancestor]中的指数可取同一项减小固定常数，依旧只读原表球荷、切面距离和编号。对粗层的整枚替换用该稿 (10)，被切开的胞用靠壁概率，上盖可同时对所有 $\theta,I$ 取定。应用此结论一次比较 $\widehat h,\widehat x$，另一次比较 $h,x'$，即得 (3) 首行的粗层部分。

对 $Y$ 无需可变的额外输入。按同一证明只更换 $I$，所用的 $Y$ 各球独算荷不超过 $X$ 对应量的固定倍。[重叠稿 (7)][overlap]的整枚编号与实际位置之差仍只用切分损失、靠壁指示和上述支配表球荷。具体地，原胞整分两种价格的差用原表的固定倍大盒切口，新胞用 $|y_C\rho_C|-Q_Y(y_C\rho_C)\le C K_J y_C^3$。两者可同时相加做上盖，混合项把其它编号全按支配表估计。因此对 $i\le J$，$R_i$ 变化的绝对值可在所有 $I$ 上取共同上盖，其 $\sigma$ 期望至多 $C H_J$。各层乘 $v_i$ 后可和，未在 $i$ 的上确界内取期望。由真探针的同一部分替换还得到 $b_Y[f]$ 的绝对费用。

## 含至少一枚摊开输入的细层

对 $i\ge J$ 设 $P$ 为宽 $r_i$ 的费用胞，$u^*$ 是固定倍支配表 $h+2x'$。下式对各套平移一致，$K_i$ 与 $Y$ 核只差有界倍。
$$
       K_i\sum_P Q_X(u^*|_{P^*})^2 m'(P^*)
          \le C\,2^{-2(i-J)}(K_i/K_J)^{1/3}
                  E_J^{1/3}\widehat E_i^{2/3},
    \qquad \widehat E_i=E_i+2^{-(6-2\beta)(i-J)}E_J .              \tag{4}
$$
$P^*$ 为固定倍同心放大。将 $m'$ 换为 $x'$ 同样成立。事实上 $M_C\le C x_C$，$x'(P^*)\le C 2^{-3(i-J)}\sum_{C\text{ 邻近 }P}x_C$，每胞 $C$ 只邻近至多 $C'2^{3(i-J)}$ 个 $P$。故 $K_i\sum_P x'(P^*)^3\le C2^{-6(i-J)}(K_i/K_J)E_J$。支配表的荷立方和乘 $K_i$ 由 $C\widehat E_i$ 上盖。Hölder 即得 (4)。右边按 $i\ge J$ 求和至多 $C H_J$，也允许多乘 $(1+i-J)$，取 $\gamma$ 充分小即可。若平方项换成 $(\mu+m')(P^*)^2$，由 $d_0$ 活跃与 $Y$ 容量比较仍有同式。

$X$ 的第 $i>J$ 层费用在 $\widehat h$ 处至多为原费用加 $C K_i\sum_P Q_X(u^*|_P)^2 x'(P)$。只须先加回全部被去掉的旧源，再用胞价格函数的导数上盖和磁荷增量不超过质量。用 (4) 即完成 (3) 首行。

在 $Y$ 侧，令 $\nu$ 为保持原状的部分。第 $i>J$ 层旧荷至多为 $R_i(\nu)+\sum_{C\in I} M_C$。新荷由 $R_i(\nu)$ 起加上 $\sum_{C\in I} y_C$，损失至多
$$
     C\int m'(dz)\sum_{l\ge i-3} K_l
                      (\mu+m')(B_{r_l}(z))^2 .
$$
确实沿新加入的正源积分 $1-b$，对每个费用胞用[同根 (3)](../cosine/ledger.md)，各环磁荷不超过球质量，半径不超过胞宽固定倍。按 (4) 求和，至多 $C H_J$，与 $i$ 无关。因而细层按 $v_i$ 求和给出 (3) 的第二行。

## 原质量的慢增价

(1) 末项对 $\mu+m'$ 仍成立，常数可改。对 $i\le J$，每个新点只从 $C r_J$ 内搬来，按扩大固定倍的球即可。对 $i>J$，新部分在任一相应球内质量至多 $C2^{-3(i-J)}\mu(B_{C r_J})$，按滑动幂求和即可。这给出 (3) 最后两项的统一上盖，包括 $P'$ 在没有源的位置。$m_I$ 的质量等于 $|u|$。

第 $i>J$ 层在 $m_I$ 上增加的 $S$，以及 $\int m'|S_i'(m_I)-S_i'(m')|$，都至多
$$
        C a_i K_i\sum_P (\mu+m')(P^*)^2 m'(P^*).
$$
这里 $S_i$ 含 $a_i$，把 $q+1$ 个槽中至少一枚取自摊开部分，其余用支配量，$q-2$ 个无量纲因子有统一上盖。由 (4) 得细层费用 $O(\log(2+J)H_J)$。

第 $i\le J$ 层平移平均核为
$$
        \prod_{a=1}^3
          \left(1-\frac{\max_b z_b^a-\min_b z_b^a}{r_i}\right)_+ .
$$
每槽移至多 $C r_J$，故核差至多 $C 2^{i-J}$ 乘原标记最大距离不超过 $C' r_i$ 的指示。$m_I,\mu,m'$ 之间均有质量完全保持的这种移动。对导数的首槽保持同一位置，再在其它槽用移动耦合，故绝对值可在首槽积分前取得。两项费用同受 $C a_i2^{i-J} E_i$ 上盖，按层相加得 (2)。这也说明只为消去慢增项时无需把所有胞使用同一个卷积。

[cost]: ../../20261211-ising-c4-10-replica-coupling/tilt/compression.md
[overlap]: ../../20261211-ising-c4-10-replica-coupling/tilt/overlap.md
[ancestor]: ../../20261211-ising-c4-10-replica-coupling/tilt/ancestor.md
[probe]: ../../20261211-ising-c4-10-replica-coupling/tilt/true-probe.md
