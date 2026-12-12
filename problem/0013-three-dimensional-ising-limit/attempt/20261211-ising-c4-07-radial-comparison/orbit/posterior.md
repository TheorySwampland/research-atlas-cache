# 从细字母到粗字母的条件投影

本页在实际原格的逐级报告上工作，依赖[本端复合 (1)–(3)](../channel/iteration.md)、[输出增益 (6)](../flow/gain.md)、[逐字母混合](../channel/letter.md)和 t13s 的[有号首项 (1)–(2)][signed]、[局部读数 (1)–(3)][local]。目标是给**一枚局部磁读数**建立演化方程，输出的对象是粗字母函数。它适用于尺度律尚未知的原格轨道。

## 口径

固定充分大整数 $b$，令 $A$ 为宽 $R$ 的细字母，$B$ 为宽 $bR$ 的粗字母。粗字母由细字母按[逐级复合 (2)](../channel/iteration.md)在各胞独立报告。使用[校准稿](../flow/gain.md)的增益。将细字母的条件比记为 $q$，所用粗图表记为 $j$，用
$$
             P F(B)=E[F(A)\mid B],\qquad P=P_{q,j}.
$$
输出取连续版本。给定有限粗盒外细字母后，细字母在盒内按 $q$ 及报告似然计算，故这个投影只依赖 $q,j$。具体的一致极限见下节。条件期望在以下计算均给定**整表**，并未要求未观测的临界模型有指数混合。

对非空有限根集 $I$，记 $Q_L(I)=\bigcup_{u\in I}Q_L(u)$，$Q_L(u)$ 取最大范数半宽 $L$ 的闭格盒。用实范数
$$
     \|F\|_{\rho,I}=\inf_{F=\sum_{L\ge0}F_L}
               \sum_{L\ge0}e^{\rho L}\|F_L\|_\infty,\qquad
      F_L\text{ 只读 }Q_L(I).
$$
固定小的 $\rho>0$。这个范数只用于读数，解析相互作用仍用[连通支撑范数](../flow/map.md)。粗根为 $I'=\lfloor I/b\rfloor$。单个根的读数坐标总平移至原点。用 $P^u$ 表细根位于粗胞中偏移 $u\in\{0,\ldots,b-1\}^3$ 的单根算子。奇偶性以全体自旋及字母同时翻号为准，$P$ 保持奇偶性。

## 两个实际步骤的比较

任选固定 $\theta<1$ 且 $\theta>0$。对两步的条件比、粗图表 $(q,j),(\widetilde q,\widetilde j)$，写
$$
      \delta=\min(1,\|q-\widetilde q\|_\alpha+
                               \mathbf1_{\{j\ne\widetilde j\}}).
$$
$\alpha$ 为[解析映射 (1)](../flow/map.md)的指数。对每个 $n\ge1$，$|I|\le n$，有
$$
 \begin{aligned}
   \|PF\|_{\rho,I'} &\le C_n\|F\|_{\rho,I},\\
   \|(P-\widetilde P)F\|_{\rho,I'}
          &\le C_{b,n}\,\delta^\theta\|F\|_{\rho,I}.
 \end{aligned}                                                     \tag{1}
$$
第一式与 $b$ 无关。可先固定 $\theta$，再取充分小的 $\rho$，最后取 $b$ 充分大。下文的 $\theta$ 允许任意接近一。

先取 $F$ 仅用 $Q_L(I)$。记 $J=\lfloor Q_L(I)/b\rfloor$，则 $|J|\le Cn(1+L/b)^3$，$J\subset Q_{\lceil L/b\rceil+1}(I')$。给定 $Q_m(J)$ 内的粗字母和任意外细字母，读数 $F$ 的均值同 $PF$ 之差至多
$$
                   C |J|e^{-cm}\|F\|_\infty .                     \tag{2}
$$
事实上，先在完整的原格隐藏模型中把外粗胞自旋也给定。给定输出字母后，在每粗胞内的细字母只要知道本胞自旋便可独立补齐。逐字母收缩和[耦合](../channel/path.md)给 (2)，对 $J$ 中各胞的耦合失配取并界即可。将外粗胞自旋任意混合仍成立。外细字母的处处版本来自其全支撑和有限盒条件比的连续性。故此极限均匀，亦为给定全部粗字母的条件期望。特别地，改变距 $J$ 至少 $m+1$ 的输出，$PF$ 的振幅也至多 (2) 右端的两倍。

取同一外细字母表，同一输出。图表相同且 $\delta$ 足够小时，增益的对数之差至多 $C_b\delta$，由[解析校准](../flow/gain.md)及实际步骤闭包的紧性。有限盒内任意两张细记录的对数权比在步骤间之差至多 $C_b n(1+L/b+m)^3\delta$，对 $q$ 用逐点改变，对粗字母似然用固定有限表上的求导和严格正性。若对数差超过一直接用全变差上盖。因此
$$
 \|(P-\widetilde P)F\|_\infty
      \le C_{b,n}(1+L/b+m)^3(\delta+e^{-cm})\|F\|_\infty .
$$
取 $m$ 为 $C(1+|\log\delta|)$ 的整数部分，$\delta=0$ 时直接送 $m\to\infty$。得任意 $\theta_1\in(\theta,1)$ 下的 $C_{b,n}(1+L/b)^3\delta^{\theta_1}$ 界。和 (2) 的振幅界作几何插值，保留 $\delta^\theta$ 和 $e^{-c' m}$，其中 $c'>0$。按 $Q_m(J)$ 外取固定粗表的截断逐项相减，取 $\rho<c'/2$，得到 (1) 第二式，因 $(1+L/b)^3 e^{\rho L/b}\le C_\rho e^{\rho L}$。第一式只用 (2)。

## 在一枚细读数周围删去粗信号

写 $g_l^2=G(\lfloor l\rfloor e_1)$，用 $a,\beta$ 表严格滑动幂的指数，$1/2<a\le\beta<3/4$。$d=g_{bR}/g_R$。对单根读数记 $m_R(F)=g_R\ell(F)$，[有号首项][signed]中的 $\ell$ 对私有随机数先作平均。若 $F$ 只读 $Q_L$，则
$$
       |m_R(F)|\le C(1+L)^\beta \|F\|_\infty .
$$
因此 $m_R$ 在单根空间上一致连续。以下存在 $\epsilon>0$，一致于根的偏移，使
$$
 \begin{aligned}
 \|P^u F-E F\|_\infty&\le C_\rho d\|F\|_{\rho,\{0\}},\\
 \|P^u F-E F\|_\infty&\le C_\rho d b^{-\epsilon}\|F\|_{\rho,\{0\}}
                   &&\text{若 }m_R(F)=0.
 \end{aligned}                                                       \tag{3}
$$

先令 $F$ 支在细根的 $Q_L$，置 $l=L+1$ 且 $C_0 l<b/20$，$C_0$ 足够大。记目标细胞的中心为 $x$。先有限指定输出。将离 $x$ 至多 $4bR$ 的粗胞报告作为本地似然，有限个相乘得 $W$，下界为共同正常数。其余已指定报告的似然积记为 $W_*$，只用离 $x$ 至少 $2bR$ 的资料。可用距 $x$ 的最小距离定义这两组。取半径 $r$ 以细胞宽为单位，令 $W^{(r)}$ 在本地报告的所有光滑和式中把离 $x$ 至多 $rR$ 的细胞中心对应项置零，保留增益。特别记 $W^{(0-)}=W$。

对 $1\le r\le b/4$，有
$$
  E[|W^{(r)}-W^{(r/2)}|\, W_*]\le
             C (r/b)^{3-\beta} E W_* .                              \tag{4}
$$
把 $W^{(r/2)}$ 换成 $W$ 时同样成立。逐个本地因子取差，按粗核的 Lipschitz 界，每项由有限组
$$
         C\frac{g_R}{g_{bR}} b^{-3}
            \left|\sum_{i\in D_r} v_i H(A_i)\right|
$$
上盖，$|v_i|\le C$，$D_r$ 在半宽 $rR$ 的盒内。只对和式取绝对值，$H$ 是[磁位](../channel/letter.md)的 $\pm1$ 奇读数。该盒的记录与 $W_*$ 分离，按[分离密度比较](../channel/block.md)可改用未给定的零场均值。两磁位相关的上盖为 $C(g_{(1+|i-k|)R}/g_R)^2$。确实在两端分别条件到外面半径 $|i-k|R/4$ 的边界，按[有号首项][signed]或[局部读数 (2)][local]的同一论证，各条件均值有一次 $g_{(1+|i-k|)R}/g_R$ 上盖。原格最近邻性给内区条件独立，近处取常数即可。故和式二次范数至多 $C r^3g_{rR}/g_R$，按 $2\beta<3$ 求和即得。(4) 由 $g_{rR}/g_{bR}\lesssim (b/r)^\beta$ 得到。

对 $E[(F-EF)W W_*]$ 从 $W^{(b/4)}$ 开始逐次减半 $r$，最后一步从 $r\asymp C_0 l$ 恢复 $W$。首项按[有号首项 (2)][signed]在距离可比 $bR$ 的两区间计算。若 $m_R(F)=0$，上盖为
$$
         C\|F\|_\infty \frac{g_{bR}}{g_{lR}}
                    (l/b)^\epsilon E W_* .
$$
每个相邻差使用的细记录离 $x$ 至少 $rR/3$，取 $C_0$ 足够大。按同一首项和 (4)，上盖为
$$
   C\|F\|_\infty \frac{g_{rR}}{g_{lR}}
                   (l/r)^\epsilon (r/b)^{3-\beta} E W_*
   \ \le\
   C\|F\|_\infty d\, l^{\beta+\epsilon} b^{-\epsilon}
                    (r/b)^{3-2\beta-\epsilon} E W_* .
$$
最后一步无需分离，用 (4) 的整球版本，代价 $C\|F\|_\infty(l/b)^{3-\beta} E W_*$ 亦在总界内。选择 $\epsilon$ 小到 $3-2\beta-\epsilon>0$。除 $E[W W_*]\gtrsim E W_*$ 并求和，得到 (3) 第二式的单项界，右边 $\|F\|_{\rho,\{0\}}$ 暂换为 $l^{\beta+\epsilon}\|F\|_\infty$。$C_0 l\ge b/20$ 时该界由 $d\gtrsim b^{-\beta}$ 平凡成立。若不要求零磁荷，用[有号首项 (2)][signed]及其首项上盖，将上面 $\epsilon$ 换为零。沿输出盒耗尽得同一估计。

对一般读数，第一式可直接按 $L$ 求和。第二式若只知总磁荷为零，把每项 $F_L$ 改为 $F_L-m_R(F_L)H/m_R(H)$，这里 $c\le m_R(H)\le C$。改动总和为零，额外的固定多项式因子由 $e^{\rho L}$ 支付，得到 (3)。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[local]: ../../20261211-tangent-uniqueness/transport/local.md

## 磁荷正交补的收缩

将 $\rho$ 再取小。对全体单根读数 $\mathcal V$ 的商 $\mathcal V/\mathbb R$，以及单根奇读数，分别有
$$
 \begin{aligned}
    \|P^u\|_{\mathcal V/\mathbb R}&\le \tfrac12,\\
    \|P^u F\|_{\rho,\{0\}}&\le C_\rho\, d b^{-\epsilon/2}
                      \|F\|_{\rho,\{0\}}
              &&(F\text{ 奇},\ m_R(F)=0).
 \end{aligned}                                                       \tag{5}
$$
这里 $b$ 充分大。为证，取固定 $\rho_0>0$ 小于 (2) 的指数。由 (2) 的截断，对 $b\ge 2\rho_0/\rho$，$P^u$ 从 $\mathcal V_\rho$ 到 $\mathcal V_{\rho_0}$ 范数至多 $C_\rho$，无需改变已选 $b$ 以外的参数。对 $P^u F-E F$ 的截断差插值 (3) 和 $\rho_0$ 范数界，可得任意 $\eta$ 满足 $\rho/\rho_0<\eta<1$ 时的 $C_\rho d^{1-\eta}$ 或 $C_\rho (d b^{-\epsilon})^{1-\eta}$ 倍输入范数上盖。先选 $\eta<\epsilon/(2\beta+2\epsilon)$，再选 $\rho$ 小，使用 $d\gtrsim b^{-\beta}$ 得第二式。第一式对代表使用无荷限制的版本，再对所有代表取下确界。

逐次的磁荷满足精确恒等式
$$
           m_{bR}(P^u F)=d\,m_R(F).                               \tag{6}
$$
对有界局部 $F$，在 $E[F\sigma_y]$ 中用 $P^u F$ 替换 $F$，差为给定全体粗字母后条件协方差的平均，按[逐字母后验混合](../channel/letter.md)至多 $C_F\exp(-c|y|/(bR))$，$|y|$ 足够大。除以 $G(0,y)$ 后趋零，这里先固定 $R,b$。细根偏移不改变 $\ell$，用 t13s [局部读数稿][local]中的固定平移比。输出 $P^u F$ 有指数局部展开，对这种读数 $\ell$ 的连续延拓仍由原极限计算。说明尾部交换。对读半径 $L bR$ 的奇项和 $|y|\gg (1+L)bR$，在两端分别取尺度 $|y|/4$ 的原格条件均值，近端上盖 $C\|F_L\|_\infty g_{|y|}/g_{(1+L)bR}$，远端上盖 $C g_{|y|}$，由同距比较 $G(0,y)\asymp g_{|y|}^2$，比值至多 $C_{bR}(1+L)^\beta\|F_L\|_\infty$。当 $|y|\lesssim (1+L)bR$，直接用 $G(0,y)^{-1}\le C_{bR}(1+L)^{2\beta}$。偶项配对为零。故逐项求和可交换极限。这证明 (6)，一般 $F$ 再用有界性和局部读数的稠密性。

## 从未来的条件比恢复荷的比值

沿任意一条实际轨道写 $R_h=b^h R_0$，$P_h^u$ 为第 $h$ 步，$m_h=m_{R_h}$。置
$$
      \lambda_h(F)=m_h(F)/m_h(H),\qquad
      r_h=\frac{g_{R_{h+1}}m_h(H)}{g_{R_h}m_{h+1}(H)}
                    \asymp g_{R_{h+1}}/g_{R_h}.
$$
这里 $\lambda_h$ 是读数空间的协向量，与报告增益区分。由 (6) 得 $\lambda_{h+1}P_h^u=r_h\lambda_h$，尤其比值与偏移 $u$ 无关。令 $S_h^u=P_h^u/r_h$。则
$$
      \lambda_{h+1} S_h^u=\lambda_h,\qquad
      \|S_h^u F\|_\rho\le\tfrac14\|F\|_\rho
                 \quad(F\text{ 奇},\ \lambda_h(F)=0).              \tag{7}
$$
上式可先按 (5) 取 $b$ 充分大再固定，单根下标省略。$\lambda_h$ 的范数有统一上盖，$\|S_h^u\|\le C_b$。

比较任意两条实际轨道。$\delta_h$ 取 (1) 的相应差。对某个 $C_b$ 有
$$
 \begin{aligned}
    \|\lambda_h-\widetilde\lambda_h\|
       +|r_h-\widetilde r_h|
       +\sup_u\|S_h^u-\widetilde S_h^u\|
          &\le C_b\sum_{k\ge h}2^{-(k-h)}\delta_k^\theta .
 \end{aligned}                                                       \tag{8}
$$
$\lambda_h$ 的范数在奇读数空间上取。为证，令 $B_h$ 表两协向量的范数差，即 $\|\lambda_h-\widetilde\lambda_h\|$。逐步可交换两轨道使 $r_h\ge\widetilde r_h$。对任意奇 $F$ 置 $G=F-\widetilde\lambda_h(F)H$，则
$$
 r_h(\lambda_h-\widetilde\lambda_h)(F)
   =(\lambda_{h+1}-\widetilde\lambda_{h+1})\widetilde P_h^u G
      +\lambda_{h+1}(P_h^u-\widetilde P_h^u)G .
$$
在 (7) 的 $1/4$ 位置可预先取更小的常数，压住 $\|G\|_\rho\le C_\rho\|F\|_\rho$ 的因子，$C_\rho$ 与 $b$ 无关。除较大的 $r_h$ 给 $B_h\le B_{h+1}/2+C_b\delta_h^\theta$，迭代到无穷即可。再用 $r_h=\lambda_{h+1}P_h^u H$ 和 $r_h\ge c b^{-\beta}$，得 (8) 其余项。此处只比较实际步骤，允许导出它们的原格宽不同。

在商 $\mathcal V/\mathbb R$ 上无须定标。写 $\nu_h$ 为实际第 $h$ 层字母律。则
$$
         |\nu_h(F)-\widetilde\nu_h(F)|
                    \le C_b\|F\|_\rho
                             \sum_{k\ge h}2^{-(k-h)}\delta_k^\theta .  \tag{9}
$$
确实 $\nu_h(F)=\nu_{h+1}(P_h^u F)$，相同偏移用于两条轨道。对常数商用 (5)、(1)，迭代同一不等式。若 $F$ 只读有限根集 $I$ 的半径 $L$ 邻域，$|I|\le n$，设 $D=1+\operatorname{diam} I$，则有放宽版
$$
         |\nu_h(F)-\widetilde\nu_h(F)|
               \le C_{b,n}D^{C_{b,n}}\|F\|_{\rho,I}
                             \sum_{k\ge h}2^{-(k-h)}\delta_k^\theta .  \tag{10}
$$
前 $\lceil\log_b D\rceil$ 步用多根的 (1) 逐次比较，根直径降至二以内时可按单根计算，代价至多 $e^{2\rho}$，接 (9)。前期的固定因子至多乘 $O(1+\log D)$ 次，指数和后移的代价也只有 $2^{\lceil\log_b D\rceil}$，得多项式上盖。对无限局部展开按范数连续性仍有效。

(8)–(10) 同样应用于所有双向的实际轨道极限。对原格向前、向后任意固定层数，取共同子列使 $j_h$ 最终固定、$q_h$ 收敛。由 (1)、(8)、(9)，逐层投影、协向量和未给定字母律都有唯一极限，故不再需要添加隐藏的测量器坐标。这里没有说一枚 $q_h$ 本身决定了过去的轨道。
