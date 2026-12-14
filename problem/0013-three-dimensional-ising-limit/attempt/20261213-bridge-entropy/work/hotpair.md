# 任意介观磁对给出同一升温梯度比

沿用[升温剪切稿](hot.md)的 (1)–(15) 及条件，另用 t13s [热秩一 (1)–(2)][rank]、[远端热响应 (4)][ch]及 t17z [固定稿 (7)][fixed]。仍为纸面候选。这是对[磁对解耦设想][idea]的一个变温版检验。保留温度首项作第二方向，在有隙模型直接优化消去，不预设 $\Delta_\epsilon$、OPE 振幅、临界纯幂或升温后的迹恒等式。

## 1　可测的比值

取严格升温 $\beta<\beta_c$，$R=\xi(\beta)$。临界最近邻的 $D,E,J$ 作为函数不随温度改变，实际测量都用同一个 $\beta$。改用半距 $h$ 的对，记
$$
 P_{i,h}=\sigma_{-he_i}\sigma_{he_i},\qquad
 D_h=P_{3,h}-(P_{1,h}+P_{2,h})/2,\qquad
 J_h=P_{1,h}-P_{2,h},\qquad E_h=(P_{1,h}+P_{2,h}+P_{3,h})/3.
$$
给上稿的 $B=B_n$ 或 $B=B^a$，$n\ge2$ 或 $a>0$ 预先固定。定义
$$
 \mathcal R_B(h)=
   \frac{\inf_{\lambda\in\mathbb R} B(D_h+\lambda E_h,D_h+\lambda E_h)}
          {B(J_h,J_h)} ,\qquad
 \mathcal R_B(*)=
   \frac{\inf_{\lambda\in\mathbb R} B(D+\lambda E,D+\lambda E)}
          {B(J,J)} .
$$
所有输入只需磁二点与四点。则有 $h_0<\infty,\rho_0>0,\delta_0>0$，使充分接近临界时，在 $h_0\le h\le\rho_0 R$ 有
$$
         \boxed{\quad
      |\mathcal R_B(h)-\mathcal R_B(*)|\le C(h/R)^{\delta_0}.
         \quad}                                                    \tag{1}
$$
分母严格正。特别可让 $h$ 是任意这样的 $o(R)$，也可取 $\lfloor\rho R\rfloor$ 先做升温极限再取 $\rho\downarrow0$。采用上稿的二幂温差，只须检验某一个 $B$ 的比值趋零即得 C。在先温度再缩窗的次序，下式就够
$$
      \liminf_{\rho\downarrow0}\limsup_{j\to\infty}
             \mathcal R_B(\lfloor\rho\,\xi(\beta_c-2^{-j})\rfloor)=0 .
$$
这绕开用两个不同间距先消热所需的高精度系数。它没有断言扣热的两种残差一定以同一热后裔为首项。

## 2　任意间距的临界标尺

这一节暂在原临界格工作。以下 $q_{2h}$ 与 $p_h$ 全用临界单位。对半径 $l$ 的同心立方外条件均值 $Q_l$，当 $l\ge C_0 h$ 时有
$$
 \begin{split}
 \|Q_l(J_h/q_{2h}-a_h J)\|_\infty
       &\le C(h/l)^{3+\delta},\qquad |a_h|\asymp h^3 ,\\
 \operatorname{osc} Q_l(E_h/q_{2h}-b_h E)
       &\le C(h/l)^\delta p_l/p_h,\qquad b_h\asymp1/p_h .
 \end{split}                                                       \tag{2}
$$
三轴共用标尺，故第一行也适于 $D_h,D$。先将 $P_{i,h}/q_{2h}$ 条件到半径 $4h$ 外。两端各有半径 $h/4$ 的磁预测，上确界即得常数量级。所得有界函数只依赖壁，可以对它用上稿所引 t17z 固定定标 (2) 及[热秩一][rank]。由塔式性质，远热荷不变；[热响应 (4)][ch]给第二标尺。秩一式使用的单个水平热键可换成 $E$，对差再用一次同式，因两者热荷同为一。第一式从二次范数换成上确界只要再传一个固定大倍率，用临界图样混合。最后[固定稿 (7)][fixed]在 $l=4Bh$，$B$ 充分大固定、$h$ 充分大时，给 $\|Q_l J_h\|_2/q_{2h}\ge c B^{-3}$，常数独立于大 $B$。第一行余项取到小于一半，结合 $\|Q_lJ\|_\infty\le C l^{-3}$ 即得 $|a_h|$ 下盖。符号不必确定。

## 3　保持原来的两个标尺

设 $C_0 h\le l\le c_* R$，现在 $Q_l$ 取实际升温条件均值。则 (2) 在缩小 $\delta>0$ 后仍成立，使用**同一对临界系数** $a_h,b_h$。

为证取 $s\simeq\sqrt{hl}$，只须考虑 $l/h$ 大于大固定数。先在半径 $s$ 的外预测中还原中心半径 $s/C_1$ 的全部键至临界，$C_1$ 取上稿 (3) 允许的固定大数。对最近邻 $J,E$，变化的上确界或振荡由上稿 (3) 与[稀疏改键 (3)][ann]控制，分别至多
$$
       C s^{-3}\mathcal T_s/\mathcal T_R,\qquad
       C p_s\mathcal T_s/\mathcal T_R .
$$
对 $J_h/q_{2h},E_h/q_{2h}$，所需两份变化上盖为
$$
       C(h/s)^3\mathcal T_s/\mathcal T_R,\qquad
       C(p_s/p_h)\mathcal T_s/\mathcal T_R .                       \tag{3}
$$

先改距中心 $[C_2h,s/C_1]$ 的各对称键轨道，$C_2$ 大固定。内端预测到 $4h$ 的上确界始终为 $O(1)$，因[稀疏改键 (2)][ann]的奇预测在两端给 $O(g_h)$。这一步固定 $4h$ 的预测不随该段键变化。故方向差用上稿 (3) 的远改动式。温度平均使用[稀疏改键 (6)][ann]的偶导数振荡式，先把根半径置于 $4h+O(1)$，再从距 $C_2 h$ 开始求和。

余下仅改中心 $C_2 h$ 盒内。取半径 $u=10 C_2 h$ 的壁。给定该壁，内端预测 $W$ 的变化 $W'-W$ 至多 $C\mathcal T_h/\mathcal T_R$，由[稀疏改键 (5)][ann]除以 $q_{2h}$，四舍五入不影响常数。给定 $s$ 的壁，$u$ 壁边际在变换后相对于变换前乘 $Z/E^\xi Z$，其中 $Z$ 是改动盒的配分比，仅依赖 $u$ 壁，关于坐标置换和反射均不变。通过乘固定常数可令 $\|Z-1\|_\infty\le C\mathcal T_h/\mathcal T_R$。确实 $\log Z$ 关于一条变化键的导数在壁条件间振荡至多 $C p_h$，用[稀疏改键 (2)][ann]，求和即得。于是
$$
 E^{\prime\,\xi} W'-E^\xi W
     =\frac{E^\xi(ZW'-W)-E^\xi W\,E^\xi(Z-1)}
                 {E^\xi Z}.
$$
方向差上的第一项为原字符读数，经上稿 (2) 花 $(h/s)^3$，第二项也有该因子；平均上的两项及分母的振荡用偶式，各花 $p_s/p_h$，再用 $Z-1$ 的小量。就得到 (3)，不需控制中心两端局部律对全部微观事件的相对误差。

内区还原后，在内区半径 $s/(2C_1)$ 的壁上用纯临界 (2)，再向外预测到 $s$。加回 (3)，上两行的相对余量皆至多
$$
                         C\big[(h/s)^\delta+(s/R)^\omega\big] .
$$
从 $s$ 再传到 $l$，分别用上稿 (2) 和稀疏改键的偶式，利用 $\mathcal T_s/\mathcal T_R\le C(s/R)^\omega$。实际 $s$ 壁上的残差有原字符或为偶函数，后者减常数按振荡计。代入 $s\simeq\sqrt{hl}$ 得证。

## 4　长距离配对和近碰撞

记
$$
      \widetilde J=J_h/(q_{2h}a_h),\qquad
      \widetilde D=D_h/(q_{2h}a_h),\qquad
      \widetilde E=E_h/(q_{2h}b_h).
$$
用这三者定义比值不改变 $\mathcal R_B(h)$，允许 $\lambda$ 自由。按上稿 (12) 的规范，配对比较两组列
$$
          (R^3\widetilde D,p_R^{-1}\widetilde E,R^3\widetilde J),
                       \qquad (R^3D,p_R^{-1}E,R^3J).
$$
当 $C_3 h\le l=|x|_\infty\le c_*R$ 时，两组协方差矩阵之差至多
$$
                  C(R/l)^6(h/l)^\delta .                           \tag{4}
$$
两端在分离盒预测后逐端替换，由上一节相对余量、居中及 $d<2$。在 $l\ge c_*R$ 时取固定小比例 $R$ 的预测，再用[块谱底][gap]，差至多 $C e^{-c l/R}(h/R)^\delta$。取 $\rho_0$ 足够小使相应壁大于 $C_0 h$。这已证明每张指定正距层上的矩阵比较，取 $\rho_0$ 时还要依赖 $a$。在 $B_n$ 上，(4) 的每个二幂距离带对矩阵差只付 $C(l/R)^{2n-3}(h/l)^\delta$，令 $\delta<1$ 后可和。

最后 $l\le C_3 h$。最近邻部分由上稿 (10) 短段积分至多 $C(h/R)^{2n-3}$。介观部分不能使用 $q_{2h}^{-2}$ 的逐点粗界。由零场 Wick 和 GKS，上述每对磁对的协方差至多是两份跨端配对在临界下之和。其每项的绝对总和至多
$$
  \sum_{|x|\le C_3h} G_{\beta_c}(x+u)G_{\beta_c}(x+v)
             \le C\sum_{|z|\le C_4h}G_{\beta_c}(z)^2
             \le C h^3 q_{2h}^2 ,
$$
其中 $|u|,|v|\le2h$，使用滑动磁上指数严格小于 $3/4$。三种规范的系数在去掉 $1/q_{2h}$ 以后均至多 $C(R/h)^3$，故近段对 $R^{-3}\sum(x_3/R)^{2n}$ 至多
$$
             C R^{-3}(h/R)^{2n} (R/h)^6 h^3
                         = C(h/R)^{2n-3}.
$$
这也处理了两对时间投影相互重叠时可能不具反射正性的项。综上两组三维矩阵逐元相差至多 $C(h/R)^{\delta_0}$。最近邻归一矩阵一致有界且 $EE,JJ$ 两元有共同正下盖，由上稿 (12)–(15)。在这个范围内取 Schur 补和剪切商是 Lipschitz 的。减小 $\rho_0$，证得 (1)。

仍缺的估计是让去温度方向后的残差比水平剪切严格更小阶。双镜余幂可消掉第二个独立方向，却不约束留下的同一个模板在两种横面实验中的各自大小。

[idea]: https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/ising-operator-decoupling.zh.md
[rank]: ../../20261211-tangent-uniqueness/thermal/rank.md
[ch]: ../../20261211-tangent-uniqueness/thermal/charge.md
[fixed]: ../../20261212-ising-trace-ward/fixed.md
[ann]: ../../20261213-single-source-dynamics/work/annulus.md
[gap]: ../../20261213-single-source-dynamics/work/critical.md

