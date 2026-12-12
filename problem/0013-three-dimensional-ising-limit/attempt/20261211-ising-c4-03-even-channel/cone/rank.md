# 两团靠拢时各分位数方向的质量谱

ising-max-03，Lacia。取题定三维临界 Ising 的任一实际磁切线 $X$。用 02 [无原子][atom]（入口 Git blob `5e433f2cf537`）、[分位数 (1)、(4)][rank]（`19244a2ee2c2`）、[零动量接触 (1)][zero]（`404f95dcc420`）、[双团 (1)–(9)][tube]（`fee9bdc034f9`）及[滑动版 (2)][density]（`87417306384a`），t16w [单条线段 (1)][single]（`a5fdb40859df`）与[选择][selection]（`2774200c0ad9`）。保留这些稿的候选前提。特指**翻号偶**内部空间，$Z$ 为正长度上的偶剪切波，勿与[奇磁低质量波](threshold.md)合并。

**同时稿补记。** t16w [固定双取样距离与分位窗](../../20261211-conformal-locality/marginal/cusp.md)（Git blob `4d80ee78f353`）独立给出了同号的分位窗检验和两次取样距离的判据。本页另保留有号方向、给定长度窗及正交组的算子下界。

## 取一枚固定测试

令 $M$ 为内部质量，$H=M^2$，$p$ 为中心为零、二阶矩 $\Lambda^2$ 的内部位置概率。$q_p\in L^2(0,1)$ 是分位函数。固定开区间 $I\Subset(0,1)$，考虑整个实 Hilbert 空间
$$
      \mathcal R_I=\{\eta\in L^2(0,1):\ \eta=0\text{ 于 }I^c,\
                                              \int\eta=0\}.
$$
取非空正长度开段 $J\Subset(0,\infty)$，用一枚 $\theta\in C_c^\infty(0,\infty)$ 在 $\bar J$ 邻域等于一。令 $u=-J_{\ell,X}F(M)/2$，即 02 迹标签作用于 $F$，$F(0)=1$，$F$ 为偶光滑紧窗的余弦变换，窗宽小到使 $u=Z$ 于 $\theta$ 的支撑及其邻域。由零动量接触稿与迹谱上盖，$u$ 有任何固定阶质量图。置
$$
 \begin{gathered}
      K_\eta=(q_p,\eta),\qquad L_\eta=\theta(\Lambda)K_\eta,\qquad
      v_\eta=L_\eta u,\qquad
      B(h)=h K_X(h),\quad s=2\beta-1\in(0,1/2),\\
      \mathcal A_h(v)=\|\min(hM,1) Mv\|,\qquad
      D_X(r,w)=r\Lambda_{X,a}(r,rw).
 \end{gathered}
$$
$K_X$ 指磁二点。$v_\eta$ 是普通向量且与所取 $F$ 无关。$D_X$ 的 $a$ 是线段接触参数。

若 $D_X$ 在开线段上不恒为零，则有以下限制。

1. 对每个 $0\ne\eta\in\mathcal R_I$，
$$
   \boxed{\quad \limsup_{h\downarrow0} B(h)\mathcal A_h(v_\eta)>0,
             \qquad v_\eta\notin\operatorname{Dom}M^{1+s} .\quad}    \tag{1}
$$
   可以取两段不交秩区间的平均之差，或任意有号波。若 $K_\eta$ 在全体概率上同号，可把上极限换成下极限。
2. 对每个充分小的 $h$ 及任意**可随 $h$ 变**的三枚正交单位 $\eta_i\in\mathcal R_I$，
$$
   \boxed{\qquad \sum_{i=1}^3\mathcal A_h(v_{\eta_i})^2
                               \ge c B(h)^{-2} .\qquad}             \tag{2}
$$
   常数和起始尺度都与三枚方向无关。因而算子 $\eta\mapsto\min(hM,1)M v_\eta$ 的模低于 $c' B(h)^{-1}$ 的谱空间至多二维，取 $3(c')^2<c$。

所以要得 C，只需在每条实际切线任选一枚非零方向达到上述图域，或有一列 $h\downarrow0$ 及三枚正交单位方向使 (2) 左边为 $o(B(h)^{-2})$。允许每条切线各选 $I,J,\theta$。这里没有证明实际所需的上界，不用单条 $D_X=0$ 代替所有切线的条件。

## 无原子给精确的梯度

对实乘子记 $\Gamma(A,B)=[A,[H,B]]/2$。对单位方向或有限组线性组合有
$$
         \Gamma(K_\eta,K_\zeta)=(\eta,\zeta),\qquad
         \Gamma(\Lambda,K_\eta)=K_\eta/\Lambda .                    \tag{3}
$$
读作有界光滑截断的链式，第二式在正长度内带使用。确实分位数稿 (4) 中的梯度是给定 $q_p$ 取值时 $\eta$ 的条件均值。由无原子，取值下的秩几乎处处唯一，故原函数的普通内积全部保留；零均值使质心扣项为零。与二阶矩混合时另一条梯度为 $x/\Lambda$。先用光滑秩窗及分位数稿的两层逼近，允许线性组合。在 $L^2$ 逼近秩窗时梯度误差至多秩窗在 $L^2$ 的误差，$|K_\eta|\le\Lambda\|\eta\|_2$，故任意正长度紧支截断后的乘子和一阶梯度收敛。亦可用 $\Lambda$ 的二次截断取混合项，见[质量型 (3)][mass]。指数共轭及链式按分位数稿图极限即可。特别 $\eta\mapsto v_\eta$ 到 $M$ 图有界。

下文用到的两条实部公式为
$$
 \begin{aligned}
   \|M A u\|^2
       &=\mathbb E_u\Gamma(A,A)+\Re\langle H u,A^2 u\rangle ,\\
   \mathbb E_u\Gamma(A,L_\eta)
       &=\Re\langle M A u,Mv_\eta\rangle
                                  -\Re\langle H u,A L_\eta u\rangle .
 \end{aligned}                                                       \tag{4}
$$
$\mathbb E_u$ 按 $u$ 的平方谱测度积分，不另归一。首式由双交换子，极化给次式。分片线性函数用一阶导数一致有界的光滑逼近，可避掉有原子的分点。界对任意相邻尺度一致，或用一侧导数版本。另有
$$
       |\langle M A u,Mv\rangle|
            \le (\|M A u\|+h^{-1}\|A u\|)\,\mathcal A_h(v),        \tag{5}
$$
只需把 $M$ 在 $1/h$ 处分开。

## 同一个管

取非负 $a\in C_c^\infty(J)$ 为一段内的平顶，$0\le a\le1$。缩小平顶内段后可任选非空开矩形 $U\Subset(0,\infty)\times(0,1)$，使
$$
        r\sqrt{w(1-w)}\ \text{在平顶内部},\qquad
                                 1-w>\sup I\quad ((r,w)\in\bar U).
$$
平顶可先选为某个开段的邻域。因 $D_X$ 实解析，不恒零即在 $U$ 上不恒零。按双团及滑动版，对所有小 $h$，
$$
   \mathbb E_u\mathbf1_{\{\inf_{U}W_2(p,p_{r,w})<h\}}
                     \ge c B(h)^{-2},\qquad
         p_{r,w}=(1-w)\delta_{-wr}+w\delta_{(1-w)r}.                \tag{6}
$$
在此管上 $a(\Lambda)=1$，而任意有限正交单位组均有
$\sum_i K_{\eta_i}^2\le h^2$，因为每个参照分位函数在 $I$ 为常数，且 $W_2$ 恰为分位距离。还用到 $B(h)\lesssim h^{-s}$、$B(h)/B(l)\lesssim(l/h)^s$，$h\le l\le1$。

## 三个方向

令 $x_i=K_{\eta_i}$，$R=(1+|x|^2/h^2)^{-1}$，$A_i=a(\Lambda)x_i R$，$P=\mathbb E_u a(\Lambda)R$。由 (6)，$P\gtrsim B(h)^{-2}$。特别 $h=o(\sqrt P)$。在 (4) 次式求和。$\theta$ 在所用带恒一，故 (3) 给
$$
  \sum_i\Gamma(A_i,L_{\eta_i})
      =a(\Lambda)(R+2R^2)+a'(\Lambda)|x|^2 R/\Lambda .
$$
最后项为 $O(h^2)$。各 $A_i L_{\eta_i}$ 也是 $O(h^2)$。直接微分给
$$
      \sum_i\|A_i u\|^2\le h^2 P,\qquad
      \sum_i\mathbb E_u\Gamma(A_i,A_i)\le C(P+h^2).
$$
确实 $|x|^2 R^2\le h^2 R$，对 $x$ 的导数矩阵范数至多 $3R$。因此 (4) 首式给 $\sum_i\|M A_i u\|^2\le C(P+h^2)$。代入 (5) 得
$$
     P\le C\sqrt{P+h^2}
                  \left(\sum_i\mathcal A_h(v_{\eta_i})^2\right)^{1/2}
                    +C h^2 ,
$$
得 (2)。全部成本只用三枚方向的正交性，未用任何秩导数上盖。

## 一个方向

归一 $\eta$，令 $P(h)=\mathbb E_u a(\Lambda)\mathbf1_{\{|K_\eta|\le h\}}$，仍有 (6) 的下盖。固定 $l>1$，取在 $[-lh,lh]$ 内支的分片线性 $F$，$F'=\mathbf1_{[-h,h]}-l^{-1}\mathbf1_{[-lh,lh]}$，满足 $|F|\le 2h$。代 $A=a(\Lambda)F(K_\eta)$。由 (3)，
$$
  \mathbb E_u\Gamma(A,L_\eta)
                  =P(h)-l^{-1}P(lh)+O_l(h^2).
$$
误差用 $|F K_\eta|\le2lh^2$。又 $\|Au\|\le2h\sqrt{P(lh)}$，
$\|M Au\|\le C_l\sqrt{P(lh)+h^2}$，由 (4) 首式即可。故
$$
       P(h)\le l^{-1}P(lh)+C_l\sqrt{P(lh)+h^2}\,\mathcal A_h(v_\eta)
                                       +C_l h^2 .                  \tag{7}
$$
对分点可先取 $h,lh$ 都无边界原子，再递减到给定值，$\mathcal A_h$ 连续。若 $K_\eta\ge0$，用 $F(t)=\min(t-h,0)$ 于 $t\ge0$，负轴作有界延拓且在零点取同一斜率，则删去 $l^{-1}P(lh)$ 且右侧改用 $P(h)$。这就给同号的逐尺度版本。

一般情况取 $1/l<c_0<l^{-2s}$，由 Young 不等式在 (7) 得
$$
     P(h)\le c_0 P(lh)+C'_l(\mathcal A_h(v_\eta)^2+h^2).
$$
若 $B(h)\mathcal A_h(v_\eta)\to0$，迭代到固定尺度后乘 $B(h)^2$。由 $c_0l^{2s}<1$，首项趋零，和式有可和上盖且逐项趋零，与 (6) 矛盾。最后若 $v_\eta\in\operatorname{Dom} M^{1+s}$，由支配收敛 $\mathcal A_h(v_\eta)=o(h^s)$，故 (1) 成立。

[atom]: ../../20261211-ising-c4-02-entropy/infinite/atom.md
[rank]: ../../20261211-ising-c4-02-entropy/review/rank.md
[mass]: ../../20261211-ising-c4-02-entropy/review/internal.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[tube]: ../../20261211-ising-c4-02-entropy/isolate/tube.md
[density]: ../../20261211-ising-c4-02-entropy/isolate/density.md
[single]: ../../20261211-conformal-locality/light/single.md
[selection]: ../../20261211-conformal-locality/light/selection.md
