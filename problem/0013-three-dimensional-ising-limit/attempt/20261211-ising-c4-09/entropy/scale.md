# 同一组长区间上的任意幂精度

Lacia，ising-09。采用[联合选权 (1)–(5)](../diffuse/rate.md)、[体位置接触 (1)–(7)](../diffuse/ambient.md)及其所引候选。本页先补一个选权条件，仅在同一列长区间上使用。随后另给不用选区间、需要饱和取等的版本。两段都未利用两份读数来自同一枚探针。

## 常值段和随后的下降

沿用联合选权稿的 $\mathcal D$，$b(j)=\lfloor j/4\rfloor$，$\gamma>3/2$，固定 $0<p_0<1/3$，特别保留该稿 (5) 前包含 $\omega$ 的下包络。给定任意趋零正数列 $u_N$，例如取 $N^{-1}$。仍有稠密 $G_\delta$ 的选择同时满足该稿 (2) 及下述条件。对每个正整数 $m$，存在任意大的 $N$ 使
$$
 \begin{aligned}
        j_N&=\lfloor 7N/4\rfloor,\qquad d_N=\beta_{j_N},\\
        d_N&>\max\{N^{-1/m},u_N^{1/m}\},
                          \qquad \beta_{2N}<d_N^m .
 \end{aligned}                                                      \tag{1}
$$
还可对预给的可数列 $u^{(k)}$ 同时做，$m$ 处取前 $m$ 列的最大值。

确实对固定 $m$ 和下限 $N_0$，存在一个 $N\ge N_0$ 满足 (1) 是开条件。对任意原参数及给定邻域，选很小的 $d>0$，把 $\beta_j$ 在 $j\le j_N$ 改为 $\max\{\beta_j,d\}$，其余各项和 $W$ 完全不动。改后非增且不破坏任何下包络，一致距离至多 $d$。取 $N$ 足够大，原来的 $\beta_{j_N}<d,\ \beta_{2N}<d^m$，且 $d$ 大于 (1) 中两个门槛，即证稠密。这里不要求 $\beta$ 在相邻层缓变。与联合选权稿的开集作可数交即可。

固定一份这样的参数，依次取 $m\to\infty$ 和对应严格递增的 $N=N_m$，此列只依赖参数。在 $N\le J\le\lfloor 3N/2\rfloor$ 上均匀选层，再按[体位置稿 (3)](../diffuse/ambient.md)选平移、原质量胞 $C$ 和体窗位置 $z$。沿用该稿的 $x_C,M_C,r_C=M_C/x_C,L_C=M_Cr_C^2,c=c_*,\lambda_C=r_C/\sqrt{1+c r_C^2}$。空胞略去，$|\mu|>0$。对每个固定 $a>0$ 同时有
$$
 \boxed{\quad
 \begin{aligned}
   \frac{N^{-1}+\beta_{2J}+u_N}{r_C^a}&\longrightarrow0,\\
   \frac{H_*(z)-\lambda_C l(z)+r_Cp(z)}{r_C^a}
                                       &\longrightarrow0
 \end{aligned}
       \qquad\text{依概率}.\quad}                                   \tag{2}
$$
“同时”指同一列对每个固定幂有效，未取关于所有幂的上确界。上式对任意符合体窗条件的取法成立。

由[切口 (4)](../exchange/cut.md#直接后果)，这里的 $T_J=\mathbb E_\sigma\sum_C x_C$ 满足
$$
       T_J\le C/d_N .
$$
确实 $l\le j_N$ 用 $\sum\beta_l E_l\le C$，$l>j_N$ 用 $E_l\le C(1+l)^{p_0}$ 和至少 $N/4-O(1)$ 层的几何衰减。故
$$
       \mathbb E_\sigma\sum_{r_C<d_N^2} M_C\le C d_N\longrightarrow0.
$$
在其余胞上，(2) 首行由 (1) 直接得到。记
$$
     h_C(z)=H_*(z)-\lambda_C l(z)+r_Cp(z)\ge0,\qquad
     D_C^*=x_C\int\rho_C h_C .
$$
只需考虑 $a>3$，因为 $r_C$ 有共同上盖。用[联合选权 (5)](../diffuse/rate.md)，在保留胞上有
$$
   \mathbb E_\sigma\sum_{r_C\ge d_N^2} M_C\int\rho_C\frac{h_C}{r_C^a}
      \le C d_N^{m/\gamma-2(a-3)}
                  +C d_N^{-2(a-1)}\log(2+J) H_J^\circ .
$$
第一项趋零，第二项按层平均由 $C N^{2(a-1)/m+p_0-1}\log^2(2+N)$ 上盖，亦趋零。这证明 (2)。

## 分开各份误差

同一列对每个固定 $a>0$ 还给出
$$
 \boxed{\quad
 \begin{aligned}
   p(z)-p_C&=o_{\Pr}(r_C^a),\\
   l(z)-p_C(1+c r_C^2)^{3/2}&=o_{\Pr}(r_C^a),\\
   H_*(z)-c\,p_C r_C^3&=o_{\Pr}(r_C^a).
 \end{aligned}\quad}                                                \tag{3}
$$
这里 $o_{\Pr}(r_C^a)$ 表示除以 $r_C^a$ 后依概率趋零。先用[体位置稿 (5)](../diffuse/ambient.md)第一行及[联合选权稿 (5) 的证明](../diffuse/rate.md#原质量下的一阶松量有幂次速度)中保留的 $\zeta DS_{>J}$，沿用 (2) 的估计得到首式。余下两式可直接从凸性取得，省去删除差分。记 $\phi(\lambda)=\lambda/\sqrt{1-c\lambda^2}$。按体位置稿 (1)，对全部可用 $\lambda$ 有 $H_*(z)-\lambda l(z)+\phi(\lambda)p(z)\ge0$。由于 $\delta_0\le p_C\le C_0$，可先除去概率趋零的位置使 $p(z)\le C_0+1$。又 $r_C\to0$ 依概率，故 $\lambda_C\asymp r_C$ 并远离右端。对固定 $b>\max\{a,1\}$，在 $\lambda_C\pm r_C^b$ 使用此不等式，泰勒展开给
$$
       |l(z)-\phi'(\lambda_C)p(z)|
                 \le h_C(z)r_C^{-b}+C r_C^b .
$$
右侧为 $o_{\Pr}(r_C^a)$，$\phi'(\lambda_C)=(1+c r_C^2)^{3/2}$，得到第二式。代回 $h_C$ 得末式。该结论反映的是接触的精度，尚未支付一枚新的窄脉冲自身的全部代价。


## 一枚较细的体脉冲

此段固定 $\eta(u)=u^P$ 于容量范围，$P>0$ 为任意预定的充分大有限幂，与质量价 $P(\mu)$ 由自变量区分。$S$ 仍取[联合选权稿](../diffuse/rate.md)的同胞多项式，次数 $q+1,\ q>2$。用 $k_i=\sqrt{K_X(2^{-i})}$，$r_i=2^{-i}$。每枚体窗预先向 $D$ 内缩，要求其支至边界至少 $\kappa r_J$，$\kappa>0$ 固定。在有限枚立方并的源域可作此选择。另取任何固定支在 $B_1(0)$ 的有界非负概率密度 $\pi$。对任意 $l\ge 2J+N$，写
$$
    \pi_{l,z}(y)=r_l^{-3}\pi((y-z)/r_l),\qquad
    U=\frac{h}{k_l}\pi_{l,z},\qquad 0<h\le1 .
$$
$z$ 仍按体窗取，$h$ 可依 $C$。双源试验的增量分别取 $X$ 侧 $U$、$Y$ 侧 $\lambda_C U$，原质量的上盖增加 $r_C U$。这使用 $\phi(\lambda_C)=r_C$ 及透视函数次可加。记 $F=s\mu$，$s\ge1$。存在非负量 $e_{J,l}(z)$，在每枚体窗下均有 $\int\rho_C e_{J,l}\le C 2^{-\nu N}$，$\nu>0$ 固定，且
$$
 \boxed{\begin{aligned}
  \frac{\Lambda(F+U)-\Lambda(F)-D\Lambda(F)[U]}{|U|}
    &\le C h^2(h^P+\beta_{2J})+h e_{J,l}(z),\\
  \frac{S(\mu+r_C U)-S(\mu)-r_C DS(\mu)[U]}{|U|}
    &\le C a_l r_C^{q+1} h^q+r_C^2 h e_{J,l}(z).
 \end{aligned}}                                                     \tag{4}
$$
首行只断言上盖。可取同一个 $e_{J,l}$ 对全部 $s,h$ 成立，并可令 $s\to\infty$。固定窗和给定的 $l$ 先按体密度试验传递，所需顺序同[体位置稿 (4)](../diffuse/ambient.md)。如需同时试验多个 $l$，须保留相应的误差和。

为证，置 $v_i=\max_{P'\in\mathcal P_i} k_i U(P')$，上确界还可取遍平移。按滑动幂和密度上盖，
$$
        v_i\le C h\,2^{-\nu_0|i-l|}\qquad(\nu_0>0).
$$
写 $u_{P'}=k_i U(P')$，$q_{P'}^*=k_i Q_X(\infty\mu|_{P'})$，$m_{P'}=k_i\mu(P')$。后二者有共同上盖，分别由容量及[原质量 (3)–(5)](../diffuse/first.md)。下式中 $P'$ 总为独立收费格中含 $y$ 的胞。由 $Q$ 的凹性和 $D Q(F|_{P'})[U|_{P'}]\le U(P')$，对归一荷的单变量费用在原点位的一阶展开以后的上余量，除以 $U(P')$，至多
$$
        C u_{P'}\big[(q_{P'}^*)^{P+1}+\beta_i q_{P'}^*\big]
                     +C u_{P'}^2\big[u_{P'}^P+\beta_i\big].
$$
这是不等式 $(a+b)^n-a^n-na^{n-1}b\le C_n(a^{n-2}b^2+b^n)$ 对 $n=P+3,3$ 的直接应用，$a,b\ge0$，空胞可略。$S$ 对应上盖为
$$
          C a_i r_C^2 u_{P'}m_{P'}^{q-1}
                    +C a_i r_C^{q+1}u_{P'}^q .
$$
对 $y$ 按 $\pi_{l,z}$ 积分相当于按 $U(P')/|U|$ 求和。纯 $U$ 项在 $i\ge2J$ 用 $\beta_i\le\beta_{2J}$，在 $i<2J$ 由 $l-2J\ge N$ 付几何尾。另有 $\sum_i a_i 2^{-q\nu_0|i-l|}\le C a_l$，由[慢增选权](../polar/tail.md#同时选取权)每次升级至少间隔一层、再乘 $[1,2]$ 内的因子。负层无 $S,\beta$ 费用。

混合项在 $i<2J$ 用同一几何尾及 $a_i\le C\log(2+i)$。在 $i\ge2J$ 对每一份收费平移有
$$
  \int \rho_C(z)\int\pi_{l,z}(y)
                       (q_{P'(y)}^*+m_{P'(y)})\,dy\,dz
     \le C 2^{3J-3i} k_i\left(\sum_{P'} Q_X(\infty\mu|_{P'})+|\mu|\right).
$$
因为卷积后的密度仍至多 $C2^{3J}$，每个收费胞的体积是 $2^{-3i}$。对收费平移取平均，用 $T_i\le C(1+i)^{p_0}$ 和 $k_i\le C 2^{\beta i}$，其中 $\beta<3/4$ 是滑动幂，连同 $\log(2+i)$ 在 $i\ge 2J$ 上可求和至 $C 2^{-\nu N}$。这就给出 (4) 的共同误差。整个论证仅在单层使用了 $q_{P'}^*$，未将高强度场的原质量 $s\mu$ 放入体积估计。

记 $\langle F_0\rangle_{l,z}=\int \pi_{l,z}F_0$。对任意预定的 $b>0$ 取 $h=\min(1,r_C^b)$，按主列 (1) 有
$$
 \begin{aligned}
   \frac{\langle H_*-\lambda_C l(\cdot)+r_Cp\rangle_{l,z}}{r_C^3 h^2}
         &=o_{\Pr}(r_C^a) &&(\text{任意固定 }a>0),\\
   \frac{C h^2(h^P+\beta_{2J})+h e_{J,l}}{r_C^3 h^2}
         &=O_{\Pr}(r_C^{bP-3})+o_{\Pr}(r_C^a),\\
   \frac{C a_l r_C^{q+1}h^q+r_C^2 h e_{J,l}}{r_C^3 h^2}
         &=O_{\Pr}\big(a_l r_C^{(1+b)(q-2)}\big)+o_{\Pr}(r_C^a).
 \end{aligned}                                                       \tag{5}
$$
首行使用 (2) 的证明，在保留胞上直接以卷积体窗作积分。另两行的几何小量用 $r_C\ge d_N^2$ 以外的质量趋零即可。于是 $bP>3$ 足以使第一份脉冲自身的 $X$ 费用可略。如要看相对于 $r_C^3 h^{2+k}$ 的误差，只需在 (5) 再除以 $h^k$，$X$ 条件改为 $b(P-k)>3$，$Y$ 慢增项为 $O_{\Pr}(a_l r_C^{(1+b)(q-2)-bk})$。这里的 $l(\cdot)$ 是原奖励导数，$l$ 在下标中是新脉冲层号。

(1) 只给 $r_C$ 的概率下盖，未给出使 (5) 末行趋零的上盖。事实上[直接首球 (3)](../diffuse/first.md)配合慢增权只给出 $\sup_x k_i Q_X(\infty\mu|_{B_{r_i/4}(x)})\le C a_{i-4}^{-1/[q(P+3)]}$。若把 $a_{\lfloor N/2\rfloor}^{-1}$ 本身列入 (1) 的 $u_N$，则 $a_l r_C^A\to\infty$ 依概率，对每个固定 $A>0$ 成立。因此不能在同一步先要求该倒数极小，再声称最后一项可略。以上仅估计两种附加价格及一阶松量，尚未展开其余磁读数的高阶差。


## 不挑长区间时的外球梯度

这一段另加下列假设，沿用原始[联合选权稿 (5)](../diffuse/rate.md)，**不加**[额外三次费用](reserve.md)。取 $\lambda_2>0$，$\beta_i$ 非增趋零且有 $(1+i)^{-p_0}$ 下盖。要求[饱和取等 (3)](../exchange/tangent.md)、[外球 (10)、(15)](match.md)对所选权成立。后者的 (10) 是在原质量、平移及 $N\le J<2N$ 均匀层下的 $L^1$ 收敛。这里只需要 $Z>0,\ Z^3 L_\infty=c_*P'_\mu\le C$，以及
$$
    \frac{B_J^{*1/3}}{r_C}\to Z\quad\text{依概率},\qquad
    \sum_{i\ge i_0}\frac{\beta_i(q_i^*)^2}{B_i^*}\le C L_\infty .
$$
其中 $q_i^*=k_i Q_X(\infty\mu|_{B_{\lambda r_i}(x)})$，$B_i^*$ 为仅保留该球外背景的点梯度，$\lambda$ 如[外球稿](match.md)。这两项要求与本页前几节相互独立。

则
$$
 \boxed{\qquad
    \sum_{i\ge i_0}\beta_i
           \left(\frac1{B_{i+1}^*}-\frac1{B_i^*}\right)
                         \le C(1+ L_\infty)\quad\mu\text{ 几乎处处},
       \qquad \frac{\beta_J}{r_C^3}\longrightarrow0
                                      \quad\text{依概率}.
 \qquad}                                                            \tag{6}
$$
先核对任意 $j>i\ge i_0$ 都有
$$
       \frac{B_i^*}{B_j^*}
          \le C \exp\left(C\sum_{l=i}^{j-1}(q_l^*)^2\right).
$$
确实在有界密度上撤去最内第 $j$ 球，按[无空环分离 (1)](factor.md)在第 $i$ 球提出外梯度，所余内梯度只含这段环。由[环带对数 (2)](../cosine/ledger.md)其倒数由右侧上盖，环荷用整球荷。全部环在共同弱半径以内，$i_0$ 充分大固定。先对 $s\mu_n$ 作比较，再按所取球壁的零测性及固定空球代表送 $n\to\infty$、$s\to\infty$，如[平方势段 (6)](zero.md)。同时使用可数对 $i,j$ 即可。

对每个合格的 $x$，从 $i_0$ 开始把整数轴切为相邻段 $[a,b)$，每段在 $\sum_{l=a}^{b-1}(q_l^*)^2$ 首次达到一时封口，不足则保留最后无穷段。每段含右端的外梯度比都有固定上盖，因为每个 $q_l^*$ 都有容量上盖。首段的费用由 $C/B_{i_0}^*$ 支付，此量一致有界。此后每段 $[a,b)$ 的费用至多 $C\beta_a/B_a^*$，由上一完整段 $[a',a)$ 的
$$
                  C'\sum_{a'\le i<a}\frac{\beta_i(q_i^*)^2}{B_i^*}
$$
支付，因 $\beta_i\ge\beta_a$ 且外梯度比有界。最后无穷段取截断即可。相加得 (6) 首式。再将 $1/B_J^*$ 写成从固定起点开始的增量和，乘 $\beta_J$ 后每个固定增量趋零且整和可支配。故 $\beta_J/B_J^*\to0$ 在 $\mu$ 几乎处处，亦有 $\int Z^3\beta_J/B_J^*\,d\mu\to0$。乘上 $B_J^*/r_C^3$ 得 (6) 次式。

在这一原始的全层段平均下，由[联合选权 (5)](../diffuse/rate.md)得
$$
   \boxed{\qquad
          h_C(z)=o_{\Pr}(r_C^{3+\tau})
              \qquad(0<\tau\le 3/\gamma).
   \qquad}                                                          \tag{7}
$$
因为 $\beta_{2J}^{1/\gamma}/r_C^\tau\to0$ 依概率，且 $r_C<J^{-p_0/3}$ 的质量趋零。在其余胞上，(5) 的正部余量在原质量及体窗下除以 $r_C^{3+\tau}$，用 $M_C/x_C=r_C$ 后其层平均至多
$$
             C N^{p_0-1+(2+\tau)p_0/3}\log^2(2+N)\to0 .
$$
这里的 (5) 指联合选权稿，使用时可先把 $D_C^*$ 大于其主项两倍的胞单列，此时 $D_C^*$ 至多为余量两倍。其它胞按 $\rho_C$ 条件 Markov，取一与所得上盖的较小者再用有界收敛。故 (7) 对任意预给 $\tau<2$ 可先选 $\gamma>3/2$ 实现。此处是每个 $[N,2N)$ 的平均，并非每个确定层的点态结论。
