# 越过 $5/2$ 的波延拓误差

在[波延拓](wave.md) 的同一映射上，分别比较被测列及其十六个超荷像。利用[低能超荷误差](weak.md)，在高频用一次时间分部积分，避开对快核误差本身的空间求导。

## 命题

采用[局部二分条件](extension.md#局部命题)，$R\ge(CN)^C,\ R^{-1}\le b\le1$，令 $\nu=1/32$。允许的乘子预算为
\[
  |a|\le1,\qquad \|Da\|\le b,\qquad
   \|D^2a\|_{\rm op}\le b^2,\qquad \|D^3a\|_{\rm op}\le H b^3,
              \qquad H\ge1 . \tag{1}
\]
支撑要求同前，$a_0$ 表示有序慢限制。取固定十六个正交实标签，把壳范数改成
\[
 m_u^2=\sum_{j=0}^3 b^{-2j}
    \sum_{\beta_1,\ldots,\beta_j}
      \|\mathbf1_{\{R/8<r<8R\}}Q_{\beta_1}\cdots Q_{\beta_j}u\|^2 .
\]
取 $u,v\in D(h^{3/2})$。令 $Q$ 为其中一个标签，$Q_s$ 为同标签慢超荷，用[波延拓 (3)](wave.md#构造) 定义 $Z$，其中快核选[低能误差](weak.md) 所用公共提取。则
\[
 \boxed{\begin{aligned}
 \left(\sum_{j=0}^3 b^{-2j}\|Q_s^j Zu\|^2\right)^{1/2}
                    &\le C(1+k)^6 m_u,\\
 |\mathfrak m_\alpha[u,a v]-\mathfrak m_\alpha^s[Zu,a_0 Zv]|
                    &\le P_N H b^{5/2+\nu}m_um_v .
 \end{aligned}} \tag{2}
\]
$P_N=C N^C$ 独立于 $H$。$\alpha$ 可任取。第一行已经由[波延拓 (2)](wave.md#记号与命题) 证明，$Z$ 的输出仍支撑于 $|y|\le8R$。正交改基不改变这里的 $m_u$。下文将 $m_u,m_v$ 各归一为一，零值时由传播及支撑条件直接成立。

## 同时比较原列和超荷像

记 $\zeta$ 为提取前的放宽开关，$f_u=F\zeta u$。令 $T=c_1\min(d,1/b)$、$d=cR/(1+k)^2$。以 $\mathcal O$ 表示 $\operatorname{supp} a_0$ 的一个开邻域，选到满足[有限传播的间隔](extension.md#用有限传播隔开二阶截断代价)，并包含导数支撑。则对每个 $\beta$，
\[
 \begin{aligned}
 \|\mathbf1_{\mathcal O}(Zu-f_u)\|&\le P_N b^{3/2+\nu},\\
 \|\mathbf1_{\mathcal O}(Q_\beta^s Zu-F\zeta Q_\beta u)\|
                                    &\le P_N b^{5/2+\nu}. \tag{3}
 \end{aligned}
\]
第二行的右边比较列中，$\zeta$ 在 $Q_\beta$ **之后**作用，不需要对 $\zeta u$ 的三阶图作估计。

为证 (3)，取 $w=u$ 或 $Q_\beta u$，相应 $\ell=0,1$。用 $w(t)=e^{-itQ}w$。由有限传播及[二阶截断](jet.md#结论)，对 $|t|\le T$，
\[
 \|h^{j/2}\zeta w(t)\|\le P_N b^{j+\ell}
 \quad (0\le j\le 2),\qquad
 \|h^{j/2}\zeta Q w(t)\|\le P_N b^{j+1+\ell}\quad (0\le j\le1).
\]
其中用于截断的更宽开关仍在放宽壳中。所需输入都由 $Q^j w$ 在放宽壳的范数控制。设 $E_\gamma=Q_\gamma^s F-F Q_\gamma$，取源
\[
 B_\gamma(t)=(E_\gamma\zeta+F[Q_\gamma,\zeta]) w(t).
\]
在含 $e^{\pm it' Q_s}$、$|t'|\le T$ 的积分中只看 $\mathcal O$ 上的值。先由有限传播丢去 $F[Q_\gamma,\zeta]$ 的隙、内径向及 $|y|\ge3R$ 的外径向部分，余下快尾有 $|z|\ge\sqrt7 R$。此处只在 $F[Q_\gamma,\zeta]$ 的输入上作固定可测分区，记删去后的源为 $\widetilde B_\gamma$。在做完这一步之后，才按输出谱分解。由[快尾界](wave.md#局部一致性)、[一阶线性估计](linear.md#结论) 和[低能误差 (1)](weak.md#命题)，
\[
 \begin{aligned}
 \|\widetilde B_\gamma(t)\|&\le P_N b^{5/2+\ell},
 &\|\partial_t\widetilde B_\gamma(t)\|&\le P_N b^{7/2+\ell},\\
 \|\Pi\widetilde B_\gamma(t)\|&\le P_N b^{5/2+\ell+\nu},
 &\Pi&=\mathbf1_{[0,1]}(h_s).
 \end{aligned} \tag{4}
\]
快尾至多 $P_N R^{-4} b^\ell$，时间导数多一个 $b$。源在 $L^2$ 中强可微，因为 $w(t)$ 在形式图中可微。

对 $t=\pm s T$，由[波演化式 (4)](wave.md#局部一致性)，
\[
 \left\|\mathbf1_{\mathcal O}
       (e^{itQ_s}F\zeta w(t)-F\zeta w)\right\|
      \le P_N b^{3/2+\ell+\nu}. \tag{5}
\]
事实上右侧积分的低频部分只乘 $T\le C/b$。高频部分把指数写成对时间的导数乘 $(i Q_s)^{-1}(1-\Pi)$，后者范数至多一。两个端点及导数项合计至多 $P_N b^{5/2+\ell}$。平均 (5) 给 (3) 第一行。

在共同正谱上各实单位超荷除以 $\sqrt h$ 构成有界 Clifford 族且保持谱投影，在零核上各超荷消失。若 $\beta$ 与 $Q$ 同标签取 $\eta=1$，正交取 $\eta=-1$，则 $Q_\beta e^{it Q}=e^{i\eta t Q}Q_\beta$，慢端亦同。故
\[
 \begin{aligned}
 Q_\beta^s Z u
  ={}&\int\omega(s)e^{i\eta sTQ_s}F\zeta e^{-i\eta sTQ}Q_\beta u\,ds\\
    &+\int\omega(s)e^{i\eta sTQ_s}
                  (E_\beta\zeta+F[Q_\beta,\zeta])u(sT)\,ds .
 \end{aligned}
\]
第一行用 (5) 的 $\ell=1$。第二行在 $\mathcal O$ 上先作前述源删减，再按 (4) 的 $\ell=0$ 估计。低频直接平均，高频作一次 $s$ 分部积分，高频费用至多
$P_N(T^{-1} b^{5/2}+b^{7/2})\le P_N b^{7/2}$，
因 $T^{-1}\le C(1+k)^2 b$。由此得 (3) 第二行。此处无须断言对 $F\zeta u$ 的全局超荷像有同样小的高频误差。

## 自旋配对中的快补

在[自旋恒等式 (2)](spin.md#直接恒等式) 中先展开 $Q_\beta(a v)=a Q_\beta v+[Q_\beta,a]v$。由局部性，令
\[
 U=\zeta u,\qquad U_\beta=\zeta Q_\beta u,\qquad
 V=\zeta v,\qquad V_\beta=\zeta Q_\beta v ,
\]
分别替代各列。其在 $h^{j/2}$ 下的范数至多 $P_N b^{j+\ell}$，$0\le j\le2$，带 $\beta$ 取 $\ell=1$，其余 $\ell=0$。平直化后仍用相同字母 $U,V$ 等，按上下文区分。先比较
\[
 \langle U_\beta,a S V\rangle,\qquad
 \langle U,S a V_\beta\rangle,\qquad
 \langle U,S [Q_\beta,a] V\rangle , \tag{6}
\]
以及 $S=I$ 的普通配对。$S=S^s+S^f$ 表示任一平面自旋。

先把前两式的 $a$ 换为 $a_0(y)$。由环面不变性，$|a-a_0|\le C b^2 |z|^2$。由[胞估计 (6)](cell.md#不截去任何快坐标)，每侧的 $|z|$ 范数至多 $P_N R^{-1/2} b^\ell$，故代价至多 $P_N b^3/R$。第三式取**环境梯度**，用规范旋转后在 $y+z$ 处的正交慢快颜色分量。$z=0$ 时，跨块标量环面使快梯度为零，慢梯度为有序限制的梯度。同一事实对一个慢方向微分仍成立。于是
\[
 [Q_\beta,a]= P_f\otimes[Q_\beta^s,a_0]+D_s+D_f ,
 \quad |D_s|\le P_N H b^3 |z|^2,\quad |D_f|\le P_N b^2 |z| .
\]
$D_f$ 只有单个快费米子，包含第 $e$ 轴的快方向。$D_s$ 用两侧各一个 $|z|$ 给 $P_N H b^3/R$。$D_f$ 在两条快线间的自旋配对为零，因为 $S$ 保持快费米宇称。故至少一侧用快补，范数至多 $P_N b/\sqrt R$，另一侧给 $|z|$ 范数（投影列同样有此界），代价至多 $P_N b^3/R$。

余下的三种配对统一提出一个 $b$。将带 $\beta$ 的列除以 $b$，第三种配对把 $[Q_\beta^s,a_0]$ 除以 $b$。归一化后两个输入的 $0,1,2$ 阶超荷范数各至多 $P_N b^j$。慢乘子 $B$ 取 $a_0$ 或 $[Q_\beta^s,a_0]/b$。它及伴随作用在提取列上都满足
\[
  \|B F U\|+\|h_s^{1/2} B F U\|\le P_N H ,
\]
对其余归一化列也成立。标量只用乘积公式，含费米的情形用[梯度插入 (1)](jet.md#结论)，取 $1/b$ 为长度尺度。若 $H$ 大，先将 $a_0$ 除以 $H$ 再应用该估计。

分解每列为 $J F U+w_U$ 等。慢自旋及恒等配对的单快补交叉项自动为零，因 $P_f$ 在快线上为一，且与快投影对易。任何双快补项至多为 $P_N b^2/R$。快自旋的单快补项用[反射 (5) 的第二项](reflection.md#测试列)，快测试向量 $S^f J$ 关于快位置反射为偶，慢测试为刚才的 $B F U$ 或伴随情形，得 $P_N H b/R$。若快宇称因子也在，仍为同一测试。最后的快自旋对角项为标量 $J^* S^f J$，对易时消失，按[弱消失 (1)](vanishing.md#命题) 得 $P_N H R^{-3/2-\nu}$。补回外面的 $b$，总误差至多
\[
 P_N H\, b\,( b^2/R+b/R+R^{-3/2-\nu})
                    \le P_N H b^{5/2+\nu}.
\]

故 (6) 可以改为慢自旋或恒等，用 $a_0,[Q_\beta^s,a_0]$ 和 $F\zeta u,F\zeta Q_\beta u$ 等列。再由 (3) 分别换为 $Zu,Q_\beta^s Zu$ 等。每一处未带超荷的列误差都与 $O(P_N b)$ 的超荷列或梯度相乘，故仍在 (2) 内。合并各标签恢复慢形式，证明 (2)。所有计算局部在光滑紧支撑核上成立，有限传播部分用谱演算，局部列上的域结论由[二阶截断](jet.md) 和形式图逼近给出。
