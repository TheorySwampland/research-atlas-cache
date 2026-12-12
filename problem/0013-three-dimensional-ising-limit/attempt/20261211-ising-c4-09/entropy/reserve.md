# 用原质量三次费用吸收分组误差

Lacia，ising-09。采用[联合选权 (1)–(5)](../diffuse/rate.md)、[直接首球 (1)–(5)](../diffuse/first.md)、[原质量计费 (1)](../packet/transfer.md)、[体位置接触 (1)、(5)、(7)](../diffuse/ambient.md)、[任意幂区间 (1)–(5)](scale.md)及其上游的候选输入。这里对原质量另加一笔趋零层权的**三次**费用。在体位置接触的上界中，于计算梯度前保留删除这笔费用的节省。因此可以把 $W$ 和 $\beta$ 的速度同时选到足够快，允许一枚新脉冲在三次精度下付清三种额外价格。未得到五次精度。

## 选权次序

沿用[联合选权稿](../diffuse/rate.md)的 $\epsilon,\delta,\zeta,\lambda_1,\lambda_2,\xi_0,a_j^0,q$，$q>2$ 为整数，固定 $\eta(v)=v^{P_0}$ 于容量范围，$P_0$ 为任一充分大的有限数。$k_i=\sqrt{K_X(2^{-i})}$。另取小的固定 $\kappa>0$，$\theta_i\in(0,1]$ 非增趋零。在原质量 $u$ 上以
$$
  \begin{aligned}
    \mathcal M_i(u)&= k_i^2\mathbb E_\tau
                \sum_{P'\in\mathcal P_i^\tau} u(P')^3,\qquad
    \Theta(u)=\kappa\sum_{i\ge0}\theta_i\mathcal M_i(u),\\
    P(u)&=\delta_0|u|+\zeta S(u)+\Theta(u),\qquad
                               \delta_0=\delta+\xi_0
  \end{aligned}                                                     \tag{1}
$$
为共同代价。$u$ 可表密度或相应测度，$P'$ 在胞下标处表收费胞。下述次序可取定全部权。

* $a_i^0$ 先按[慢增选权](../polar/tail.md#同时选取权)取到 $1\le a_i^0\le C\log(2+i)$。$\kappa$ 可以按一份固定有界正见证的 $\sum\mathcal M_i$ 先取小。之后无论 $\theta$ 如何选，在该有界密度上额外费用均由这笔预算支付。
* 对每个满足[直接首球 (1)](../diffuse/first.md)的有上限极大点，该稿 (2)–(5) 照用，因为新增项对所有删减有利。即使完全丢去 $\Theta$ 和 $\lambda_2$ 的节省，仍有统一的 $d_0>0$ 使 $b_Y\ge d_0$ 在源上成立，且可取共同的趋零细球包络，仅用 $a_i^0,\eta,\lambda_1,\zeta$ 和先固定的上游常数。所以可在选择 $\theta,W,\beta$ 前固定[原质量稿 (1)](../packet/transfer.md)所用的 $\omega_i\downarrow0$。只用其 $\zeta$ 截断参数取到小于 $d_0$ 的版本，该参数与此处的收费系数无关。
* 取 $\omega_i/\theta_i\to0$，例如 $\theta_i=\min\{1,\sqrt{\omega_i}+(1+i)^{-1}\}$。其后作[联合选权稿 (1)–(2)](../diffuse/rate.md)的选择，取 $b(j)=\lfloor j/4\rfloor,\ \gamma>3/2,\ \beta_j^0=(1+j)^{-p_0},\ 0<p_0<1/3$。特别地 $\beta^0$ 无须再包含 $\omega^{\gamma}$。$a_j=(2-W_j/\xi_0)a_j^0$，$v_j$ 仍以 $\xi_0-W_j$ 的增量给出。

核对第一步使用[双源式 (2)](../packet/pair.md)时的附加费用。该稿的有限次分区微替换，在[慢增稿](../polar/tail.md#先作无权替换)的无权计算中取 $q=2$，则一次强度 $\eta_0$ 的误差至多 $C\eta_0^2|u|$，反复 $n$ 次用 $\eta_0=\sqrt{L/n}$，无权总三次费用有共同的有限上盖。平移同胞费用不超过相应球费用。对每一固定输入和固定有限替换方案，按原稿的逐次极限及对角次序选列，无权上盖只须依赖该方案。固定层用原质量的弱收敛及连续同胞核，尾部乘 $\sup_{i\ge j}\theta_i\to0$。故 $\Theta$ 收敛到原质量的费用。可在每个固定模板先完成这一步，再送模板误差到零，不要求不同模板的无权总费用上盖相同。硬端 $O(t^2)$ 包络用三次齐次性。联合选权稿 (3) 的 $F^0$ 加入 $-\Theta$，共同候选集也可预先要求 $\Theta$ 有大常数上盖。截高 $t$ 时这一坐标的贡献完全不动，开稠密论证逐字适用。

对选定参数的有上限极大列，由 $b_Y\ge d_0$ 和[合并望远镜](../audit/compact.md)，$\sum\mathcal M_i$ 的尾仍按分盒奖励的紧性分别控制。因而固定极限测度 $\mu$ 上的有界乘子、删胞与体窗方向中，$\Theta$ 及所用导数由三点能量传递。固定层用平移同胞核连续，极化尾由共同的三点能量尾上盖即可。特别[任意删除 (1)](../diffuse/delete.md)及[体位置稿 (1)](../diffuse/ambient.md)对新 $P$ 成立。两式的证明只要双源包络与上述传递，固定源上的 $A_\mu=M_0-G(\mu)$ 可按[直接首球稿末节](../diffuse/first.md#后续证明分别要用的正则性)从两个方向的值比较取得。固定胞和截断 $X$ 价格的传递不受影响。下文仍取该选列与极限存在、$|\mu|>0$ 等共同前件。

## 删胞时保留整笔细层差额

按[体位置稿](../diffuse/ambient.md)取 $M_C,x_C,y_C,r_C,L_C,\widehat y_C,\lambda_C,H_*,l,p,p_C$，其中 $p=DP(\mu)$ 使用 (1)。令 $\nu_C=\mu|_C$，$\Delta_C F=F(\mu)-F(\mu-\nu_C)$，$P_{\le J}$ 含线性项及两种同胞费用的 $i\le J$ 部分，$P_{>J}=P-P_{\le J}$。置
$$
       h_C(z)=H_*(z)-\lambda_C l(z)+r_Cp(z)\ge0,\qquad
       D_C^*=x_C\int\rho_C h_C .
$$
空胞略去。用[删除系数稿](../diffuse/loss.md)的 $m=\lceil B\log_2(J+2)\rceil$ 和 $H_J^\circ$。对充分大的 $J$，
$$
 \boxed{\qquad
   \mathbb E_\sigma\sum_C
    \left(D_C^*+\tfrac12\Delta_C P_{>J}
                     -C W_{J-2m} L_C\right)_+
          \le C\log(2+J)H_J^\circ .
 \qquad}                                                           \tag{2}
$$

具体地，记 $e_C\ge0$ 为可反复加大固定倍及有限次相加的误差，$\mathbb E_\sigma\sum_C e_C\le C\log(2+J)H_J^\circ$。有
$$
       M_C\int\rho_C p(z)\,dz
                         \le\Delta_C P_{\le J}+e_C.                \tag{3}
$$
对 $i\le J$，把导数的首槽从 $\nu_C$ 移到 $M_C\rho_C$，其余不动，[移动同胞核](../exchange/select.md#原质量的慢增价)付 $C\log(2+J)H_J^\circ$。原位置的导数减去删除差额用[同胞二阶 (4)](../diffuse/loss.md)支付。两处均允许三次项直接取 $q=2$，所需的 $q-2$ 个额外质量因子为零个，且权有界。对 $i>J$ 只在体位置使用[至少一枚摊开槽 (4)](../exchange/select.md#含至少一枚摊开输入的细层)。这就证明 (3)，没有把原位置的细层导数加回右边。

写 $W=W_{J-2m}$，$b_C^0$ 取[体位置稿 (5)](../diffuse/ambient.md)所用的粗奖励系数。该式第二行、该稿 (7) 和[删除系数 (7)](../diffuse/loss.md)的积分给出
$$
 \begin{aligned}
    M_C\int\rho_C|l-b_C^0-W|&\le e_C,\qquad 0\le b_C^0\le C,\\
    x_C\int\rho_C H_*&\le \Delta_C L-\Delta_C P+e_C,\\
    \Delta_C L&\le b_C^0 y_C+W M_C+e_C .
 \end{aligned}
$$
第二行仅需 $V_C^{\le J}\le V_C\le \Delta_C L-\Delta_C P$ 和独删导数上盖，未使用删除损失已识别系数的结论。由 $x_C\lambda_C=\widehat y_C$ 和 (3)，
$$
       D_C^*+\Delta_C P_{>J}
          \le C (y_C-\widehat y_C)_+ + C W L_C + e_C .             \tag{4}
$$

对右边第一项使用[原质量比较 (1)](../packet/transfer.md)的逐胞、逐层版。每个 $J$ 层胞的固定格后代在同层与任一收费格相交数有共同上盖。故由立方和的固定倍比较，固定 $J$ 先在原列上估计，随后由三点能量尾紧和几乎处处的胞壁零测传递，
$$
   (y_C-\widehat y_C)_+
       \le C\sum_{i\ge J}\omega_i\mathcal M_i(\nu_C)
       \le e_C+C\sup_{i>J}\frac{\omega_i}{\kappa\theta_i}
                                         \Delta_C\Theta_{>J}.
$$
最后一步中 $i=J$ 的项用 $M_C\le C x_C$ 和 $E_J$ 支付。其余用三次项非负极化 $\mathcal M_i(\nu_C)\le\Delta_C\mathcal M_i$。由于 $\kappa>0$ 已固定，充分大 $J$ 时把 (4) 第一项吸收入左侧的一半细费，便得 (2)。这一步不需要知道 $\omega_i$ 的数值速度。


## 两个小量的共同区间

记 $L_N=\log(2+N)$。在本页的联合参数上对每个正整数 $m_0$ 加入存在任意大 $N$ 满足
$$
       d_N=\beta_{\lfloor7N/4\rfloor}>N^{-1/m_0},\qquad
       \beta_{2N}<\min\{d_N,L_N^{-1}\}^{m_0}.                     \tag{5}
$$
这是可数个开稠密条件。确实对给定邻域，先把 $W$ 的尾截成零，保持原 $\beta$。取充分小的 $d>0$，把 $\beta$ 在 $j\le\lfloor7N/4\rfloor$ 提至 $\max\{\beta_j,d\}$，在其后直接置为 $\beta_j^0$。取 $N$ 足够大，后一段有 $W_{b(j)}=0$，原 $\beta$ 亦小于 $d$，改变后一致距离可保持任意小，全部条件成立。这里用到了 $(1+2N)^{-p_0}=o(L_N^{-m_0})$。作可数交，固定一份所得的参数及对应 $m_0\to\infty$ 的递增 $N$ 列。

在[区间稿 (2)](scale.md)的同一抽样 $N\le J\le\lfloor3N/2\rfloor$ 上，以 $s_C=\min\{r_C,L_N^{-1}\}$ 表两量中较小者。则对每个固定 $a>0$，
$$
 \boxed{\quad
       N^{-1}+\beta_{2J}+W_{J-2m}
              +h_C(z)+\Delta_C P_{>J}/M_C
                     =o_{\Pr}(s_C^a).
 \quad}                                                             \tag{6}
$$
确实 $r_C\ge d_N^2$ 以外的原质量至多 $C d_N$，同区间稿。保留胞上 $s_C^{-1}\le\max\{d_N^{-2},L_N\}$，$W_{J-2m}\le\beta_{2J}^{1/\gamma}$。用 (2) 和 $r_C$ 的共同上盖，按原质量积分 (6) 的最后两项除以 $s_C^a$，至多
$$
      C \max\{d_N^{-2},L_N\}^{a}
           \left(\beta_{2N}^{1/\gamma}
                          +N^{p_0-1}L_N^2\right)
                  \longrightarrow0
$$
于层、平移平均下。其余项由 (5) 直接得到。$r_C\to0$ 依概率仍成立，因为 $M_C-\widehat y_C\ge c_1L_C$，而 $M_C-y_C$ 的总和趋零及 (4) 后的原质量比较控制其差。

也有[区间稿 (3)](scale.md)中三份误差均为 $o_{\Pr}(s_C^a)$。其 $p-p_C$ 一项按 (3) 的移动证明取首槽绝对误差后，在原位置再加入 $DP_{>J}(\mu)[\nu_C]\le(q+1)\Delta_C P_{>J}$ 即可。其余两项在 $\lambda_C\pm s_C^b$ 作双向割线，$b>\max\{1,a\}$。所有这些断言仍只对同一列、每个固定幂及给定体窗族成立。

## 三次精度下可付的脉冲

在[区间稿 (4)](scale.md)的脉冲上取 $2J+N\le l\le C_0N$，$C_0\ge4$ 固定。用 $V=\pi_{l,z}$，$U=hV/k_l$。令 $\mathscr R_X$ 为该稿 (4) 首行左边，$\mathscr R_P$ 为
$$
      \mathscr R_P=
        \frac{P(\mu+r_C U)-P(\mu)-r_C DP(\mu)[U]}{|U|}.
$$
则对 $0<h\le1$，
$$
 \begin{aligned}
     (\mathscr R_X)_++\mathscr R_P
       &\le C h^2(h^{P_0}+\beta_{2J})
             +C a_l r_C^{q+1} h^q
             +C\theta_{2J}r_C^3 h^2+h e_{J,l}(z),\\
     \int \rho_C e_{J,l}&\le C2^{-\nu N}.
 \end{aligned}                                                      \tag{7}
$$
只需在区间稿 (4) 的 $S$ 证明中另取一次 $q=2$，权换成 $\kappa\theta_i$。纯项在 $i\ge2J$ 用 $\theta_i\le\theta_{2J}$，其余按几何尾付费。此处 $\mathscr R_X$ 可先取 $F=s\mu$，再送 $s\to\infty$，上盖对 $s$ 一致。

取任意固定
$$
         bP_0>3,\qquad d(q-2)>1,\qquad
           h=\min\{1,r_C^b\}L_N^{-d}.
$$
则在 (6) 的联合抽样下，
$$
 \boxed{\qquad
    \frac{ \int V(y)h_C(y)\,dy+(\mathscr R_X)_++\mathscr R_P}
                        {r_C^3 h^2}
                   \longrightarrow0\qquad\text{依概率}.
 \qquad}                                                            \tag{8}
$$
首项用 (6) 的保留胞积分证明，将体窗换成卷积后的体窗即可。因 $h\ge s_C^{b+d}$，相同证明允许任意固定次幂的 $h^{-1}$。$\beta_{2J}$ 和几何尾也可如此。剩余三项除以 $r_C^3 h^2$ 后分别至多
$$
      C r_C^{bP_0-3} L_N^{-dP_0},\qquad
      C r_C^{(1+b)(q-2)}L_N^{1-d(q-2)},\qquad C\theta_{2J} .
$$
均趋零。这里允许 $l$ 依 $J,C$ 预先指定，脉冲窗与体窗的支撑条件同区间稿，尚未在按 $z$ 取的所有 $l$ 上取上确界。

在双源包络中，(8) 仅说明三份附加代价和一阶松量对 $|U|r_C^3h^2$ 之比趋零。没有估计两份分离探针实际增量的差，亦未得到 $|U|r_C^3h^4$ 精度。后者若仍靠 (7) 需要额外处理 $\theta_{2J}/h^2$。


## 细奖励只向被切开的三标计费

对已固定的非负奖励权 $\sum_i v_i=\xi_0$，写
$$
     w_l^\sharp=\sum_{i\ge0}v_i\min\{1,2^{i-l}\},\qquad
     w_l^\sharp\longrightarrow0 .
$$
沿用 (1) 的价格，以下不要求 (5)。对任意 $K\ge J$，设同一份常数 $A_0$ 充分大，且
$$
             \kappa\theta_l\ge A_0 w_l^\sharp
                                  \quad (J<l\le K).
$$
则 (2) 右端不动，左端可改为
$$
       \mathbb E_\sigma\sum_C
       \left(D_C^*+\tfrac12\Delta_C P_{>J}
                       - C w_K^\sharp L_C\right)_+ .                \tag{9}
$$
这里保留从 $i=K$ 切向更细层的几何尾。下列两种取法都成立。

* 只在 $J<l\le K$ 有所述下盖时，(9) 用 $C w_K^\sharp$。
* 若 $J<l\le K+B$ 有所述下盖，$B\ge0$ 为整数，则 (9) 可用 $C(W_K+2^{-B}w_K^\sharp)$。若下盖对全部 $l>J$ 成立，(9) 中可不留 $L_C$ 项。

证明如下。对任意支在第 $J$ 层胞 $C$ 中、三点能量有限的 $\nu$，有
$$
    0\le R_i(\nu)-Q_Y(\nu)
       \le C\sum_{l\ge J}\min\{1,2^{i-l}\}\mathcal M_l(\nu).
                                                                    \tag{10}
$$
固定第 $i$ 层平移，逐枚加入该层各份。合并两正源 $u,v$ 的损失至多 $P_Y(u+v)-P_Y(u)-P_Y(v)$，其中 $P_Y$ 为磁荷三次项。确实沿 $s u+t v$ 积分 $-D^2 Q_Y[u,v]\le6P_Y(su+tv,u,v)$，如[删除二阶界 (3)](../diffuse/delete.md)。望远镜后只余不全同胞的三标。三标的直径 $D\in(r_{l+1},r_l]$ 时，其被切开概率至多 $C\min\{1,2^{i-l}\}$，核至多 $C k_l^2$。固定层邻胞覆盖和立方和给 (10)。按固定剂量传递或直接在三点有限的测度上作上述积分均可。

在 (4) 的证明中保留 $i>J-2m$ 的细奖励。由 GHS，$\Delta_C R_i\le R_i(\nu_C)$，故这些项合计至多
$$
       W y_C+C\sum_{l\ge J} w_l^\sharp\mathcal M_l(\nu_C).
$$
代回时第一项和 $-\widehat y_C W$ 合并，故 (4) 中的 $C W L_C$ 可换成上述求和项。$l=J$ 仍由 $E_J$ 支付。对 $J<l\le K+B$ 的项用原 (1) 细价吸收，$\omega_l/\theta_l\to0$ 与 $A_0$ 足够大保证仍能保留一半细价。$l>K+B$ 时，$w_l^\sharp\le W_K+2^{-B}w_K^\sharp$。再用
$$
       \sum_{l\ge J}\mathcal M_l(\nu_C)
                   \le C(M_C-y_C),\qquad
       M_C-y_C\le M_C-\widehat y_C+(\widehat y_C-y_C)_+ .
$$
第一式由[合并望远镜 (4)](../audit/compact.md)和活跃下盖，求和的起始层可用 $|\nu_C|-Q_Y(\nu_C)$ 上盖。为了去掉第二式最后一项，要在 (4) 的证明中保留 $-(b_C^0+W)(\widehat y_C-y_C)_+$。按[体位置稿 (5)](../diffuse/ambient.md)末行，$M_C p_C\le (b_C^0+W)M_C+e_C+CW d_C$，而 $p_C\ge\delta_0$，$d_C\le M_C$，$W\to0$。因此在 $b_C^0+W<\delta_0/2$ 的胞上 $M_C\le C e_C$，其余胞用保留的负项吸收，因 $w_K^\sharp\to0$。最后 $M_C-\widehat y_C\le C L_C$，得两种版本。若所有细层都有下盖则直接吸收全部求和项，无需本段末尾的比较。

此处仅对已固定参数读 (9)。把 $\theta$ 强制成覆盖全部 $w^\sharp$ 的函数会改变[联合选权 (3)](../diffuse/rate.md)中关于 $W$ 的仿射依赖，不能直接沿用原开稠密扰动。
