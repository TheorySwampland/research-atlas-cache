# 同一交换酉传递整个低能带

ising-max-10，Lacia。接[局域副本交换 (1)–(6)](flip.md)，另用 t16w [前缀 (3)][prefix]、[热浴 (5)–(6)][transfer]（Git blob 8225b655、ca597236）及各自候选前提。以下 $H_2$ 为两份能量之和，$D_B$ 指给定 $B$ 外全部记录后的残差。对两份空间只在指定的一份更新。

## 算子范数

沿用交换稿的 $R,h,w,\alpha,p,\delta,S$，同一 $w$ 可用于所有输入。对 $0<l<w/20$，有
$$
  \boxed{\quad
      \|\mathbf1_{H_2>1/l}S\mathbf1_{H_2\le B}\|^2
         \le C\left[
          \frac Rh(w/h)^{2p-1}+\frac Rw(l/w)^{2\delta}+wB
                     \right]\qquad (B\ge0).
       \quad}                                                        \tag{1}
$$
取
$$
      w/h=(E h)^{-\delta/(p+\delta)},\qquad
                 \gamma=\delta(p-1/2)/(p+\delta).
$$
则直接得到
$$
  \boxed{\quad
   \|\mathbf1_{H_2>E}S\mathbf1_{H_2\le B}\|
       \le C\left[\sqrt{R/h}\,(E h)^{-\gamma}
                  +\sqrt{Bh}\,(E h)^{-\delta/(2p+2\delta)}\right] .
       \quad}                                                        \tag{2}
$$
若比例未到所需范围用一。以下只使用 (1) 及 (2)。

## 给定薄带外的记录

先对单份波 $\psi$ 记 $Q=\{x,y\}$ 为两组记录，$f=E[\psi\mid Q]$。用 $\mathcal E[\psi]=\|H^{1/2}\psi\|^2$。有
$$
                  \|\psi-f\|^2\le C w\mathcal E[\psi].              \tag{3}
$$
确实给定 $Q$ 后，薄带 $r$ 按长宽 $w$ 切块，沿方环距离为 $j$ 个块的条件相关系数至多 $C(1+j)^{-2\alpha}$，允许任意额外块已给出。用前缀稿 (3) 得薄带方差至多各块固定倍邻域实际更新方差之和乘共同常数。方环可直接按二维整数格中的薄环编号，每个中心距 $K$ 以上的行和为 $O(K^{1-2\alpha})$。每一项放大到半宽 $Cw$ 方片后可对方心在半宽 $w$ 内平均，重叠有界。热浴稿 (6) 给总和 $C w\mathcal E[\psi]$。

令 $\pi_Q$ 为 $x,y$ 的联合边际。以 $D^Q_L$ 表在此边际内给出 $Q$ 中 $L$ 以外资料后的残差。对半宽 $l$ 的开方片 $L$，下式用方心平面面积除以 $l^2$ 作积分，记为 $\sum_L$。有
$$
   \boxed{\quad
      \sum_L\|D^Q_L f\|^2
       \le C\left[ (R/w)(l/w)^{2\delta}\|\psi\|^2
                             +w\mathcal E[\psi]\right].
      \quad}                                                        \tag{4}
$$
也允许只用一份的某端，另一份记录全作旁变量。须避免在每个 $L$ 都重复支付 (3)。

固定 $L$，设 $I=L\cap Q$（即方片在两端内的部分），若空则略。令 $O=Q\setminus I$。取只读 $Q$ 的单位波 $z$，给定 $O$ 后均值为零。估计 $|\langle z,\psi\rangle|$。先减去给定 $I$ 外整面记录后的均值，残差配对至多 $\|D_L\psi\|$。余下要估计的是
$$
                     \langle E[z\mid O,r],\psi\rangle .
$$
令 $b$ 如交换稿 (6)。若 $b>w$，按已给完整底面的贴壁臂，$I$ 与整个 $r$ 在给定 $O$ 后最大相关至多 $C(l/b)^p$，故配对至多此数乘 $\|\psi\|$。

若 $l\le b\le w$，令 $r_s$ 是薄带距方心至少 $s$ 的部分。对 $b\le s\le w$，
$$
         \|E[z\mid O,r_s]\|
                       \le C(l/b)^p (b/s)^\alpha .                 \tag{5}
$$
理由同交换稿 (6)，给定 $O$ 后，近处至 $cb$ 有整片底面，余下只用体臂。$s\asymp b$ 时相应距离取小固定倍，若 $b\asymp l$ 且相接则直接用一。条件密度界给最大相关上盖。亦可在 $s$ 为 $b$ 的小固定倍时令 $r_s=r$，必要时用整份收缩。先以 $s=w$ 读远端。此项和 $b>w$ 项的平方和至多 (4) 右侧首项，恰为交换稿 (5) 的几何求和。

由 $s=w$ 起逐次减半至 $b$，末步补全 $r$。每一步 $E[z\mid O,r_{s/2}]-E[z\mid O,r_s]$ 对给定 $O,r_s$ 的均值为零。它与 $\psi$ 的配对至多
$$
           C(l/b)^p (b/s)^\alpha\,\|D_{L_{C s}}\psi\|,
$$
$L_{C s}$ 为同心扩大片，因为 $O,r_s$ 已读到该片外所有记录。末步取 $s\asymp b$ 同样成立。对 $b$ 按二幂档求和时，
$$
       \sum_{L:\ {\rm depth}\asymp b}
                     \|D_{L_{Cs}}\psi\|^2
             \le C\frac{sb}{l^2}\,s\mathcal E[\psi]\qquad(b\le s).
$$
确实再把方片略扩后可对中心在 $s$ 方片内平均。任一新方心对应原方心的面积至多 $C s b$，再用热浴稿 (6)。因此本步、此深度的平方和上盖为
$$
            C(l/b)^{2p-2}(b/s)^{2\alpha-1}s\mathcal E[\psi].
$$
先对 $b$ 再对 $s$ 将平方根相加，和为 $O(\sqrt{w\mathcal E[\psi]})$，因 $p>1,\ \alpha>1/2$。最初 $\|D_L\psi\|$ 的平方和由同稿至多 $Cl\mathcal E[\psi]$。取每个 $L$ 自己的最优 $z$，得 (4)。证明仅用几乎处处的条件相关界，可由片迹投影 (2) 如交换稿 (2) 传递。

## 交叉后的热浴

两份同时记 $f=E[\psi\mid Q_1,Q_2]$。取
$$
              g=Y f(x_2,y_1,x_1,y_2),
$$
其中 $Y$ 是交换稿 (3)，变量顺序表示交换两份 $x$。$\|g\|=\|f\|$。由 (3) 和交换稿 (4) 的证明，
$$
      \|S\psi-g\|
        \le C\sqrt{w\mathcal E_2[\psi]}
                +C\sqrt{R/h}\,(w/h)^{p-1/2}\|\psi\| .
$$
事实上 $S f$ 与 $g$ 只在两枚辅助纤维坐标上相差，条件于 $x_i,y_i$ 后的上盖与 $f$ 无关。这一步不能对一般 $\psi$ 直接略去其 $r$ 依赖。

对任一份中的 $L$，$I$ 至多碰到一个端。在已交叉的 $f$ 内，对应一枚端内的一块，记给出该块外的两份 $Q$ 记录后的条件均值为 $m$，在原变量中按同样交叉读出。$m$ 不读 $L$ 内资料。令 $a_L$ 是交换稿 (6) 的相应振荡上盖，则
$$
      \|D_L g\|\le
        \|D^Q_L f\|_{\text{对应的一份}}
                           + C a_L\|f\| .
$$
第一项把 $f$ 换成 $m$，按 $Y^2$ 加权就是两份原边际下的二次距离。第二项对 $Y m$，条件双抽样只动 $Y$。$Y$ 的比值介于 $e^{\pm a_L}$，故付 $C a_L\|Y m\|\le C a_L\|f\|$。两份的 (4) 可先各自允许另一份为旁变量，再对旁变量条件化，因两份独立，额外条件投影是收缩。合并交换稿 (5) 的振荡计数和热浴稿 (5)，得到
$$
       \|\mathbf1_{H_2>1/l}g\|^2
            \le C\big[(R/w)(l/w)^{2\delta}\|\psi\|^2
                                    + w\mathcal E_2[\psi]\big].
$$
以上 $\mathcal E_2$ 表 $H_2$ 的型。与上一式的误差合并，在能带上用 $\mathcal E_2[\psi]\le B\|\psi\|^2$ 即得 (1)。

[prefix]: ../../20261211-conformal-locality/escape/block/prefix.md
[transfer]: ../../20261211-conformal-locality/escape/block/transfer.md
