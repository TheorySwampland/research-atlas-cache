# 半空间磁响应的对数在固定宽度上有双侧概率界

## 1　保留一部分内圈的条件定理

题定原格，零面律 $\pi$。采用[单站式 (7)、(14)](solverange.md)、[逐图样分段和幂重权混合 (1)–(3)][mix]、[标记稿 (5)–(6)][mark]、[实场赔率 (3)][post]及其候选输入。本稿不假定 C 或有非固定遍历概率。全篇用自然对数，半径按二幂。置
$$
 \begin{split}
 X_s&=\sigma_{(0,0,s)}/g_s,\qquad o=(0,0,1),\qquad
 b(r,R)=\Gamma_\eta(X_r,X_R),\\
 C_j&=2^{3j/2}\Gamma_\eta(\sigma_o,X_{2^j}),\qquad L_j=\log C_j,
 \qquad w_j=W_{2^j}\asymp C_j .
 \end{split}
$$
$\Gamma_\eta$ 是给定零面后上半空间的协方差，$W$ 是单站稿的半壁振幅。$C_j$ 只在本组文稿表示这枚随机变量。指数 $j$ 从 1 开始。小档可按固定常数比较。

对大 $J$，在半径 $2^{J/4}$ 至 $2^{J/2}$ 中选定一列互离的完整面环，记 $\mathcal E$ 为这些环以外的全部面记录。每环的对数宽度为固定常数，环数 $n\asymp J$。下文说明怎样选取。对 $j\ge J$，令
$$
 P_q(d\eta\mid\mathcal E)=
   \frac{e^{q L_j}\pi(d\eta\mid\mathcal E)}
        {E_\pi[e^{q L_j}\mid\mathcal E]},\qquad m_q=E_{P_q} L_j.
$$
下列常数对几乎所有外表、所有 $j\ge J$ 一致。对 $1\le q\le3$，
$$
 \boxed{\quad cJ\le\operatorname{Var}_{P_q}L_j\le CJ,\qquad
     \sup_t P_q(|L_j-t|\le 1)\le C/\sqrt J .\quad}                  \tag{1}
$$
还有固定 $H<\infty$，对每个固定 $D<\infty$，$J$ 充分大时
$$
       |t-m_2|\le D\sqrt J
       \quad\Longrightarrow\quad
       P_2(|L_j-t|\le H)\ge c_D/\sqrt J .                           \tag{2}
$$
这里即使给定环间每一站也成立。无需对 $L_j$ 假定连续分布。证明会给出一条控制方差方向的热浴不等式。

## 2　同一环可以造成两种分离的增量

从[中段分解][mix]得 $b(a,d)\asymp b(a,c)b(c,d)$，要求两段各留充分大的固定倍率。改变中间一个固定倍率的环只改变全程振幅一个固定倍数。对 $r\ll R$ 还可把
$$
               V=(R/r)^{3/2} b(r,R)
$$
用只读 $r\le |z|_\infty\le R$ 的 $V_0$ 双向比较，常数不依赖 $R/r$。具体地，在两端内移固定大倍数作半壁分隔，中间段以两侧壁的有序振幅作传递，端部的固定倍率因子一致上下有界。也可从[标记稿的分段式][mark]先在 $Ar$ 再在 $R/A$ 切断，把两端替换为任意填表。为明确替换的理由，改变 $r$ 以内时，在 $Ar$ 的半壁分成两振幅，向外的一侧不变，向内的一侧与 $b(r,Ar)$ 可比，后者有固定正下界和有限上界。改 $R$ 以外同理。故可取两侧都填正的值。

加上两端各固定宽度的保护环构成一块 $I$。只要离根与 $2^j$ 足够远，固定块外表 $\zeta$ 后有
$$
          L_j=h(\zeta)+\log V_0+O(1).                              \tag{3}
$$
在块外侧再各隔固定倍作上述分解即可，两外段用各自外边的壁振幅，剩余保护段只付固定倍数。关键是 (3) 的误差与核心宽度 $\ell=\log_2(R/r)$ 无关。由[单站稿 (7) 的证明](solverange.md)，
$$
                 E_\pi V^2\asymp1,\qquad E_\pi V\le C2^{-\gamma\ell}.
$$
逐图样又有 $2^{-C\ell}\lesssim V\lesssim 2^{C\ell}$。故 $V_0$ 超过某个固定正数的概率至少为 $c_\ell>0$，低于 $2^{-\gamma\ell/2}$ 的概率至少为 $1/2$，只要 $\ell$ 充分大。固定这样的 $\ell$，使这两组在 (3) 中的 $L_j$ 值相距至少四。核心给定块外后的概率仍有统一正下界。事实上用[实场赔率][post]先改内表后改外表，核心和两次改动之间各有未给出的保护环。权 $e^{qL_j}$ 在块内的比值有固定上下界，所以换为 $P_q$ 仍成立。得到
$$
   \operatorname{osc}_I L_j\le B,\qquad
   \operatorname{Var}_I L_j\ge b>0 .                               \tag{4}
$$
这里下标 $I$ 表给定其余所有站，振幅是最大减最小。$b,B$ 允许依赖已经固定的块宽。

## 3　稀疏热浴和上界

把这些块等距排入指定范围，间隔为足够大固定数目的对数单位。给定 $\mathcal E$ 后是有限正概率系统。记 $P_i$ 为在第 $i$ 块的条件平均，$\delta_i$ 为该块振幅的全局上确界。两块 $i,k$ 的条件影响满足
$$
 \sup_{\eta,\eta'\text{ 只差块 }k}
       \|P_i(\eta,\cdot)_i-P_i(\eta',\cdot)_i\|_{\rm TV}
       \le a_{ik},\qquad
 \delta_k^{\rm mix}\delta_i^{\rm mix} L_j\le a_{ik},                 \tag{5}
$$
第二式表示两块四表交叉差的绝对值上确界。可取对称 $a_{ik}=C2^{-c d(i,k)}$，$d$ 为两环间隔的对数长度，$a_{ii}=0$ 且第二式只对异块。第一式由固定中段后的[实场赔率][post]和[重权四表比 (2)][mix]相乘、归一而得，第二式直接用后者。对无限外表可先取有限柱，使用相同界再取条件极限。选择块距使行、列和均小于 $1/2$。

设 $T_t=\exp[-t\sum_i(1-P_i)]$。同步更新一块时，两个初态只差块 $k$，更新 $k$ 后可完全相同，更新 $i\ne k$ 可使新增差异的概率至多 $a_{ik}$。由小时间迭代
$$
            \max_i\delta_i T_t L_j\le B e^{-t/2}.
$$
这也证明收敛到常数。简记 $L=L_j$，期望、协方差在 $P_q$ 下计算。积分求导得任意实 $f$ 的界
$$
 |\operatorname{Cov}(L,f)|
   =\left|\int_0^\infty\sum_i E\,\operatorname{Cov}_i(T_tL,f)\,dt\right|
   \le 2B\sum_i E\operatorname{osc}_i f .                           \tag{6}
$$
右端振幅保留其余块为随机。取 $f=L$ 给方差上界。

置 $S=\sum_i (L-P_i L)$。每项有界、中心化。由 (5)，$k\ne i$ 时
$\delta_k(L-P_iL)\le (1+B)a_{ik}$，把 $L-P_iL$ 写成同块两份的差再改变条件律即可。因此两项协方差至多 $B(1+B)a_{ik}$，先条件到其中一块的外表。于是
$$
       E S^2\le Cn,\qquad E LS=\sum_i E\operatorname{Var}_i L\ge bn .
$$
这给方差下界。对给定 $t$ 取 $f(x)$ 为以 $t$ 为中心、半宽 $B+2$ 内斜率一、两侧恒定的非减函数，中心值零。每块 $\operatorname{Cov}_i(L,f(L))$ 均非负。若该块有任何一份给出 $|L-t|\le1$，则该条件协方差至少为 $b$，因为全块处于线性段。故
$$
    bn\,P_q(|L-t|\le1)\le E[S f(L)]\le C\sqrt n .
$$
这证明 (1)。

## 4　反向估计

先取 $t=m_q$。将 (1) 的小区间上盖覆盖长度 $\delta\sqrt J$ 的区间，取固定小 $\delta$，知 $E|L-m_q|\gtrsim\sqrt J$。于是
$$
  \tfrac12 E|L-m_q|
     =\operatorname{Cov}(L,1_{L\ge m_q})
     \le 2Bn\,P_q(|L-m_q|\le B)
$$
由 (6)，因为改变一块至多移动 $B$。这证明中心处的下界。现用 $\partial_q m_q=\operatorname{Var}_{P_q}L$。根据 (1)，对 (2) 所需的每个 $t$ 可在 $|q-2|\le C_D/\sqrt J$ 中取 $m_q=t$。在 $|L-t|\le B$ 上，两律的对数密度比由
$$
   \log(dP_q/dP_2)=(q-2)(L-t)+\int_2^q(t-m_s)\,ds
$$
一致有界。由此得 (2)，可取 $H=B+1$。证明只用正实数重权。

## 5　未给定外表时的中心

置 $\nu$ 为[单站稿 (14)](solverange.md)的无限平方重权，$\mathcal F_i$ 读半径 $2^i$ 以内，令 $\mu_j=E_\nu\log w_j$。则
$$
 \begin{split}
  &c(j-i)-C\le\mu_j-\mu_i\le C(j-i)+C\quad(j\ge i),\\
  &E_\nu(\log w_j-\mu_j)^2\le Cj,\qquad
     E_\pi[C_j^2(L_j-\mu_j)^2]\le Cj.                              \tag{7}
 \end{split}
$$
事实上对 $\gamma'>0$ 充分小有
$$
 E_\nu[w_i/w_j\mid\mathcal F_i]
     \le C E_\pi[w_j/w_i\mid\mathcal F_i]\le C e^{-\gamma'(j-i)}    \tag{8}
$$
由 (14) 和该稿 (7)，故 Jensen 给正向下斜率。上界由相邻倍率比较。为证方差上界，把前 $j$ 圈依次揭开。给定前 $i$ 圈，$\log w_j$ 可写成 $\log w_i$ 加后段的对数振幅加有界误差，这是[中段分解][mix]在 $2^i$ 切开的结果，后段只读外表。再跳过 $h$ 圈，后段可换成只读 $2^{i+h}$ 以外的对数振幅，误差 $O(1+h)$。单用一次跳跃会付出对数损失。具体地，记 $R_k$ 为半径 $2^k$ 壁向 $2^j$ 端的对数振幅，含确定的幂归一。取 $R_j=0$，距端固定档可设零。相邻两项的差一致有界，$R_k$ 只读 $\mathcal F_k$ 外侧，边界若需并入则减一圈。用
$R_i=\sum_{k=i}^{j-1}(R_k-R_{k+1})$ 及[相对混合 (1)][mix]在 $\nu$ 下的版本（先对柱取极限），知
$\|E_\nu[R_i\mid\mathcal F_i]-E_\nu R_i\|_\infty\le C$。于是揭开 $\log w_j$ 的每个 Doob 鞅差一致有界，正交求和给第一份方差。第二份由 $C_j\asymp w_j$、$w_j^2\pi|_{\mathcal F_j}\asymp\nu|_{\mathcal F_j}$ 得到。

[mix]: ../../20261211-ising-c4-03-even-channel/mixing.md
[mark]: ../../20261211-ising-c4-03-even-channel/mark.md
[post]: ../../20261211-tangent-uniqueness/box/posterior.md
