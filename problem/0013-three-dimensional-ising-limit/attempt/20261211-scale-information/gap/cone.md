# 虚场首根以前对正方向求导的三角式

ising-04，Lacia。有限图论证采用 09 [首根三角式 (1)、(2)、(5)][root] 和 [正虚窗 (4)][tube]，01 [删根 (3)][hit]。以下的 $J$ 表远磁荷时，图的铁磁键改写为 $\beta_e$。原格上应用见[远处中转](relay.md)。

## 任意一枚非负标记

有限连通零场铁磁 Ising 图，$u\ne0$ 非负且 $M(tu)=E\cos(t\sigma(u))$ 在 $[0,1]$ 上无零。写 $D_i$ 为对虚角 $u_i$ 的实微分，
$$
     q_i=-D_i\log M,\quad C_{ij}=D_i q_j,\quad
     H_{ij}=-\partial_{\beta_{ij}}\log M
             =G_{ij}-E_{\mathrm i u}[\sigma_i\sigma_j]
             =q_iq_j-(C_{ij}-G_{ij}) .
$$
未加的键取添键的单侧导数，$H_{ii}=0$，$G$ 为零场二点。固定任意非零非负标记 $w$，$q_w=\sum_i w_i q_i$，置
$$
 c_i=D_i q_w=C_{iw},\quad r_i=q_i/c_i,\quad
 R_{ij}=\frac{D_iD_j q_w}{c_i c_j},\qquad
 d_{ij}=\frac{D_w H_{ij}}{c_i c_j}=r_i+r_j-R_{ij}.
$$
$c_i$ 严格正，因为 $C_{ij}\ge G_{ij}>0$。则
$$
 \boxed{\quad d_{ii}=0,\quad d_{ik}\le d_{ij}+d_{jk},\qquad
              \sum_{i,k} a_i a_k d_{ik}\le0
                          \quad\text{若 }\sum_i a_i=0 .\quad}        \tag{1}
$$
各点可重复，$d$ 非负。还可加一枚新点 $o$，取 $d_{io}=d_{oi}=r_i,\ d_{oo}=0$。等价地，$R$ 是半正定矩阵且
$$
 \boxed{\qquad R_{ii}=2r_i,\quad
       0\le R_{ik}\le2\min(r_i,r_k),\qquad
       R_{ik}\ge R_{ij}+R_{jk}-2r_j .\qquad}                        \tag{2}
$$
这里的角导数 $D_w$ 是关键。没有据此认定 $H_{ij}/(q_iq_j)$ 在首根以前也满足普通三角式。

## 一枚趋零的鬼点接线

把自由自旋 $\sigma_o$ 按 $\epsilon w_i$ 接向原站，$\epsilon>0$。新图不加虚角时仍用零场概率归一。给原站加 $u$，只在鬼点加角 $\theta$，配分为
$$
   \frac{A_\epsilon\cos\theta-B_\epsilon\sin\theta}
        {E\cosh(\epsilon\sigma(w))},
   \quad A_\epsilon=E[\cosh(\epsilon\sigma(w))\cos\sigma(u)],
   \quad B_\epsilon=E[\sinh(\epsilon\sigma(w))\sin\sigma(u)].
$$
有 $A_\epsilon\to M(u)>0$，$B_\epsilon/\epsilon\to M(u) q_w>0$。故取
$\theta_\epsilon=\arctan(A_\epsilon/B_\epsilon)\in(0,\pi/2)$ 可使配分恰为零。

这是**首**根。对充分小的 $\epsilon$，只取 $(u,0)$ 时由原射线的共同正下界仍在首根前。保持 $u$ 固定，$\theta$ 自零至所选值以前配分严格为正，故沿连续路径未遇首根。也可直接以首根倒数的连续性说明，沿路径要离开首根前域必先有配分为零。端点的径向射线配分在 $[0,1)$ 不会有根，由同一连续性和端点为零得出。此处只在每张固定的有限图上取 $\epsilon\downarrow0$。

记新图根处的未除配分磁向量和键响应为 $\widehat q,\widehat H$，即[首根稿][root]的第三行。消去鬼点后，把权除以 $\epsilon$，其余因子趋于
$$
                        e^{\mathrm i\sigma(u)}(q_w+\mathrm i\sigma(w)).
$$
有限和可逐项取极限，得到
$$
 \begin{aligned}
  \widehat q_i/\epsilon&\to M c_i,&
   \widehat H_{ik}/\epsilon&\to M D_w H_{ik},\\
  \widehat q_o&\to M,&\widehat H_{io}&\to M q_i .
 \end{aligned}                                                      \tag{3}
$$
第一行后式可以在固定 $\theta_\epsilon$ 处对键微分，或用 $-E_{\mathrm i u}[\sigma_i\sigma_k(q_w+\mathrm i\sigma(w))]=D_w H_{ik}$。第二行用 $\theta_\epsilon\to\pi/2$。故首根的负型距离 $\widehat H_{ik}/(\widehat q_i\widehat q_k)$ 同乘 $\epsilon M$ 后，连同含鬼点的距离一起趋于 (1) 的扩充表。三角式和负型逐项传递。

由 $D_i q_i=1+q_i^2$ 得 $R_{ii}=2r_i$。将 (1) 以 $o$ 为基点写成 Gram 矩阵得 $R$ 半正定。含 $o$ 的三角式给 $R_{ij}$ 的两边界，普通三点给 (2) 末式。这也核对了[删根 (3)][hit]给出的 $R_{ik}\le 2 q_i/c_i$。

## 对两端求和

设 $a,b$ 是非零非负表，$c_a=D_aq_w$，并延用 $R_{ab}=D_aD_bq_w/(c_a c_b)$。中间点 $j$ 固定。以 $a_i c_i/c_a$ 和 $b_k c_k/c_b$ 为概率平均 (2)，得
$$
     \boxed{\quad
       \frac{D_aD_bq_w}{c_a c_b}
        \ \ge\ \frac1{c_j}
            \left(\frac{D_aD_jq_w}{c_a}
                     +\frac{D_bD_jq_w}{c_b}-2q_j\right).
      \quad}                                                        \tag{4}
$$
不需要 $a,b$ 互离或不碰 $u$。若再对 $j$ 求平均，右侧的 $q_j$ 和 $c_j$ 应先按同一线性权分别求和，即把 (4) 乘 $c_j$ 再加总。这里没有把多点标记 $m$ 的 $R_{mm}$ 改成 $2q_m/c_m$。

对题定原格，先在有限盒用 $w$ 为一点，耗尽后将该点送远，各项的 $q_w,c,D^2q_w$ 除同一零场远点二点。由[磁荷极限][charge]在固定表上的线性及首根前微分，所得 $q_w$ 换成 $J$，$c$ 换成 $DJ$，(1)–(4) 同样成立。

[root]: ../../20261211-ising-c4-09/deform/distance.md
[tube]: ../../20261211-ising-c4-09/tube.md
[hit]: ../../20261211-c4-01-dilation-order/covariance/incidence.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
