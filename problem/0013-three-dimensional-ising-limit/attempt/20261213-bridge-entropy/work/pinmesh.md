# 永久保留的面站有一个精确的疏密门槛

## 1　两种结论

这是对[固定周期速度](stairtime.md)的补充。这里让保留集随尺度改变，不假设单站热浴在剩余位置有谱隙。采用[格磁输入][input]、[任意背景清洁中转 (2)][relay]、[距离带报告 (2)][band]、[真面分隔和单面重建][plane]、[实场赔率][odds]及其前提，结论为纸面候选。

在真面 $\eta$ 上取格网 $\Lambda_R=z_R+l_R\mathbb Z^2$，$l_R$ 为正整数，偏移任意。记
$$
      \lambda_R=(R g_R/l_R)^2,\quad
      g_R^2=E[\sigma_0\sigma_{R e_3}],\qquad P_R f=E[f\mid\eta_{\Lambda_R}].
$$
对位于面上方、支撑在 $[cR,CR]$ 高度且横向半宽 $CR$、$|F|\le1$ 的任意格读数，令 $f=E[F\mid\eta]$。有一致的
$$
 \begin{array}{ll}
   \lambda_R\to\infty : & \|(I-P_R)f\|_2\to0,\\[2mm]
   \lambda_R\to0 : & \|P_R f-E f\|_2\to0 .
 \end{array}                                                       \tag{1}
$$
对单点 $f_R=E[\sigma_{R e_3}/g_R\mid\eta]$ 还可断定
$$
 \boxed{\begin{aligned}
     \lambda_R\ge\delta>0&\quad\Longrightarrow\quad
                         \|P_R f_R\|_2\ge c_\delta>0,\\
     \lambda_R\le B<\infty&\quad\Longrightarrow\quad
                         \|(I-P_R)f_R\|_2\ge c_B>0
 \end{aligned}}                                                     \tag{2}
$$
于充分大的 $R$。$\|f_R\|^2=g_{2R}^2/g_R^2\asymp1$。所以在中间窗口两份信息都保留正比例。门槛用**真实**磁单位给出，不预设纯幂。

若各步都是 $C_{S_j}$，每步都保留同一份 $\Lambda_R$，令 $U$ 为任意长度的乘积，则
$$
                  \|(U-I)f\|\le2\|(I-P_R)f\| .                      \tag{3}
$$
因为每个核都在相应读数上恒等，其余部分收缩。由此得到周期重抽对远端预测的完全分类。若全体图样都保留某个共同剩余类，任意排程和步数下冻结。若没有这样的类且各图样概率均正，按[排程稿 (8)](schedule.md)及[速度稿 (2)](stairtime.md)平均核有严格正的速度，先固定典型排程也有相同速度。冻结只指预测或固定的连续场观测，含自由站的任意格距级单站读数一般不会冻结。

## 2　足够多的稀疏点可恢复全部平面迹

对 $C^\infty_c$ 平面窗 $\varphi$，用
$$
        Z_R=\frac{l_R^2}{R^2g_R}\sum_{i\in\Lambda_R}
                              \varphi(i/R)\eta_i
$$
估计通常的全平面磁窗，即同式取 $l_R=1$。在 $\lambda_R\to\infty$ 时 $l_R/R\to0$。沿任一实际切线列，两个窗的差在二次空间趋零。确实远离对角时，三种配对都是连续分离二点的 Riemann 和。稀疏窗自身的对角至多 $C/\lambda_R$。对角外距离小于 $\varepsilon R$ 的部分，按 $G(i-j)/g_R^2\lesssim (R/|i-j|)^{2\beta}$、$\beta<3/4$，逐环求和至多 $C\varepsilon^{2-2\beta}$。混合项固定稀疏点后按全格求和，对角至多 $C/(R g_R)^2$。从而任意固定有界 Lipschitz 面柱可由保留资料逼近。

说明这一事实为何足够处理格距级复杂的远端 $F$。片心平移到原点，取包住支撑的固定物理紧盒，外加一个仍完全位于正高度的距离带。在任意给定误差下，[距离带报告 (2)][band]及[强核稿的中间报告][kernel]允许在该带放有限维光滑体磁窗加独立高斯噪声的有限分类 $Y$，使内盒读数和整个底面给定报告后的平均总变差偏离独立至多 $\varepsilon$。具体地，先由交叉比期望界令强度足够大，再取固定有限光滑报告，最后量化。第二端可读整面，用任意大外片的同一上盖耗尽。于是
$$
            \| f-E[E(F\mid Y)\mid\eta]\|_1\le C\varepsilon .
$$
两者一致有界，二次误差至多 $C\sqrt\varepsilon$。有限分类的每个指示对噪声平均后就是固定的有界连续正侧体柱 $G$。故只需说明 $E[G\mid\eta]$ 能由保留的格网恢复。

对任一这样的 $G$，其预测的平方范数等于 $E[G\,\theta G]$，$\theta$ 为零面反射。原格用最近邻分隔，极限用[真面分隔][plane]，因此沿实际切线取极限后范数不损失。与各固定面柱的配对也收敛。极限面上的预测可在二次空间以有界 Lipschitz 磁窗柱逼近，再用同一柱及上述格网取样，在原格得到同一精度。有限分类只有有限个系数，且均至多一。撤去报告误差，违例取列即得 (1) 首式。若只问固定窗的恢复，本节第一段已经足够。

## 3　太少的点不能传递磁信号

先揭晓横向半宽 $K R$ 外所有保留点，其中 $K\gg C$。由[实场相对混合][odds]，$F$ 的条件均值与无条件均值之差至多 $\epsilon(K)\to0$。再逐站揭晓近端保留点。每次条件在已读自旋下，站周围半径 $cR/2$ 内与 $F$ 分离，站自旋与 $F$ 的条件协方差绝对值至多 $C g_R$。确实把 $F$ 隔在盒外，预测该自旋的振荡由去实场、补回删点后的临界单臂上盖，有限能给回归分母正下盖。无限已读集按鞅极限。增量正交，故
$$
        \|P_R f-Ef\|^2\le
                 \epsilon(K)^2+C(1+K^2 R^2/l_R^2)g_R^2 .           \tag{4}
$$
先增 $R$ 再增 $K$。这证明第二式。单点除以 $g_R$ 时，先在自身半径 $R/8$ 的清洁立方壁上作有界预测，$f_R$ 不变。

## 4　有限窗口的严格两侧

若 $\lambda_R\ge\delta$，第 2 节取非负非零的固定窗，$\|Z_R\|^2\le C(1+\delta^{-1})$。而 $E[Z_R f_R]\ge c>0$，由分离二点下盖和 $l_R/R\to0$。Cauchy 给 (2) 第一式。

若 $\lambda_R\le B$，令 $h=\lfloor tR\rfloor$，$t\in(0,1/2)$ 待定，格网不改。滑动幂给
$$
               (h g_h/l_R)^2\le C B t^{2-2\beta}.
$$
在 (4) 对高度 $h$ 的单点先取大 $K$，再取小的固定 $t=t(B)$。因 $\|f_h\|^2\ge c$，可使 $\|(I-P_R) f_h\|^2\ge c/2$。此处 $f_h$ 仍在**完整**零面上预测，$P_R$ 用的是原来的稀疏面。

把此下盖传回高度 $R$。由零面上下分隔，任意正整数 $u$ 有
$$
    \|(I-P_R) f_u\|^2
       =g_u^{-2} E\operatorname{Cov}\big(
         \sigma_{u e_3},\sigma_{-u e_3}\mid\eta_{\Lambda_R}\big).   \tag{5}
$$
固定保留图样，条件系统仍铁磁，所有钉扎和诱导实场都在零面附近。从 $h e_3$ 沿轴到 $R e_3$，用有限个比例清洁盒，在[任意背景中转 (2)][relay]中以另一端自旋为外部递增读数，条件协方差双向可比，常数只依赖 $t$。负端同理。先在有限钉扎下比较后传条件极限。由 (5) 及磁滑动，即得 (2) 第二式。这里用到真实三维模型能在面两侧分别移动一个点。

[input]: ../../20261212-ising-cft-independent/input.md
[relay]: ../../20261211-ising-c4-05/relay.md
[band]: ../../20261211-ising-c4-05/globe/local.md
[kernel]: ../../20261211-ising-c4-05/globe/kernel.md
[plane]: ../../20261211-tangent-uniqueness/fk/single.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
