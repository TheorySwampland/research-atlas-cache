# 一个实磁源严格辨认温度，两侧共用

## 1　格上单键的正下盖

先不要求短端或伸缩信息条件。用 t1 [临界单位][input]、[局部二点上下界][local]、[外键传递 (1)][transport]、[热响应 (1)][response]、[正磁场 (1)–(2)][magnetic]、[去内场 (2)][cone]及各候选前提。以下均为纸面候选。

在根键 $e$ 周围半宽 $R$ 的完整格立方内允许
$|J_f-\beta_c|\le B/(R^3 p_R)$，外接任意零场有限铁磁图，或作耗尽。令 $A_e=\sigma_z\sigma_{z+e_i}$。$E_H$ 表增加非负磁场表 $H$ 后的期望，$E_0$ 为该图原零场期望。若立方中
$$
                  h_- u_R/R^3\le H_x\le h_+ u_R/R^3,
                   \qquad 0<h_-\le h_+<\infty ,
$$
则对充分大 $R$ 有
$$
          \boxed{\qquad
             c h_-^2 p_R\le E_H A_e-E_0 A_e\le C p_R .
             \qquad}                                               \tag{1}
$$
常数只依赖 $B,h_+$ 与输入常数。外部磁场可任意大但非负。下盖只需在下述两只小立方上有这份磁场下盖，甚至不要求别处有上盖。根键与所有内盒中心的格距取整误差均可保持在常数内。

### 两处靠壁的短配对

取 $r=\lfloor c_0 R\rfloor$，$c_0$ 足够小，使距中心 $3r$ 内的二点可以用局部上、下盖。以根站为心取半宽 $r$ 的小立方。$a,b$ 在相反两面内侧，坐标为 $\pm(1-2\eta)r e_1$。$D_+,D_-$ 是相应两面外侧、中心为 $\pm(1+2\eta)r e_1$、半宽 $\eta r/2$ 的两只小盒。先固定充分小的 $\eta>0$。记 $q_r=g_r^2$ 为临界二点单位。对任意 $x\in D_+,y\in D_-$，在零场下由 GKS 和局部比较，
$$
 \begin{split}
  \operatorname{Cov}_0(\sigma_a\sigma_b,\sigma_x\sigma_y)
  &\ge E_0(\sigma_a\sigma_x) E_0(\sigma_b\sigma_y)
                -E_0(\sigma_a\sigma_b)E_0(\sigma_x\sigma_y)\\
  &\ge c q_{\lfloor\eta r\rfloor}^2-Cq_r^2\ge c' q_r^2 .
 \end{split}                                                       \tag{2}
$$
第一式直接对两份**短**磁对作 GKS。最后一步用严格正的磁滑动幂。局部二点常数与 $\eta$ 无关。现在把 $\sigma_x\sigma_y$ 视为增加小立方外一条零强度键的导数。虽然 $a,b$ 靠近两面，它们仍在固定比例 $1-\eta$ 的内立方中。由[外键传递 (1)][transport]第二行，$B_r$ 至少为 $c_\eta q_r$，由[热响应 (1)][response]，
$$
             \operatorname{Cov}_0(A_e,\sigma_x\sigma_y)
                         \ge c_\eta p_r q_r .                      \tag{3}
$$
这是对每一对 $x,y$ 的下盖，没有使用分离热核在变温后的连续性。

### 从磁对到真实磁源

由 GKS 将磁场减到两小盒上的共同下盖，记留下的指数为
$S=h_- u_R R^{-3}\sum_{x\in D_+\cup D_-}\sigma_x$。展开
$$
    E_H A_e-E_0 A_e\ \ge\
          \frac{\operatorname{Cov}_0(A_e,e^S)}{E_0 e^S}.
$$
分子每一项非负，二阶交叉部分由 (3) 至少为
$c h_-^2 u_R^2 R^{-6}|D_+||D_-| p_r q_r\ge c' h_-^2 p_R$。
分母用零场 GHS 或 Wick 及局部行和至多 $\exp(C h_+^2)$。这给 (1) 左侧。

### 上盖

先移去半宽 $r$ 小立方内部的磁场。与完全无场比较，外部磁场的效应可由同一个零场鬼站的增键实现，偶读数不变。按[热响应 (1)][response]，根键增量至多 $C p_r$，因为决定 $B_r$ 的标准磁对在两种图中均由局部二点给 $C q_r$ 上盖。

从外向内逐二幂壳补回内部场。写 $j$ 为当前壳半径。由[去内场 (2)][cone]的证明，壳上一站 $x$ 的导数至多 $C p_j g_R$。为说明该步对非齐次表仍适用，壳内侧半宽 $j/2$ 的盒尚无磁场，$\partial_{H_x}$ 是该盒外的鬼键导数。热响应上盖把它减到一对间距可比 $j$ 的标准磁对，系数为 $C p_j/q_j$。对标准磁对用 GHS，至多是两份单点磁化乘磁二点截断的和。磁化至多 $C g_R$，用外钉正、内场 GHS 和局部零场行和。截断二点至多 $Cq_j$，用共同非负场 GHS 去场，再用局部上盖。$j$ 有界时对原根键直接用 GHS。于是总增量至多
$$
        C (u_R/R^3)g_R\sum_{j\le r\ {\rm 二幂}}j^3p_j\le C p_R .
$$
没有要求外部图的磁化率有界。这证明 (1)。

## 2　热坐标可由一个磁剂量反演

取任一归一实际磁切线 $Z$，定义
$$
          G_Z(t,h)=\Psi_Z(t/3,h)-\Psi_Z(t/3,0).
$$
用[混合压力 (3)–(7)](scatterbulk.md)，此量就是 t1 [正场稿 (2)][magnetic]的磁压。对每个 $T<\infty$ 及 $0<h_-\le |h|\le h_+$，存在一致正常数使
$$
        \boxed{\quad
          c (t_2-t_1)\le G_Z(t_2,h)-G_Z(t_1,h)
                              \le C(t_2-t_1),
           \qquad -T\le t_1<t_2\le T .
           \quad}                                                   \tag{4}
$$
证明时先在边长远大于 $R$ 的自由格盒中取两份对数配分之差乘 $R^3$ 再除站数，一份磁场为 $|h|u_R/R^3$，一份零磁场，键强同取 $\beta_c+t\lambda_R/(3R^3)$。对 $t$ 求导等于将 (1) 中的差对所有键相加，再乘 $\lambda_R/3$ 除以站数。严格内区每站有三键，$\lambda_R p_R\asymp1$。固定 $R$ 时边缘项除以体积趋零，根键粗界二足够。先积分再送体积无穷，最后沿实现格列取极限即得。负磁场由全翻号。没有对无穷体积的零场能量作可微假设。

现在加上[低场混合体压 (1)–(2)](cusprgbulk.md)的全部条件。取 $h=1$，定义
$$
           D_{v,L}(u)=L^3[P(v+\delta_L u,\omega_L)-P(v+\delta_L u,0)].
$$
对实际紧段、任一有界 $u$ 集合，选 $T$ 使 $\ell_v(u)\in[-T,T]$。将 $D_{v,L}(u)$ 截到闭区间 $G_{X_L}([-T,T],1)$ 后取反函数，得到
$$
           G_{X_L}(\,\cdot\,,1)^{-1}\big(\operatorname{clip}D_{v,L}(u)\big)
                         =\ell_v(u)+O(L^{-\zeta}).                  \tag{5}
$$
刻度可完全由同一 $P$ 在 $v$ 的热轴上取回，因为
$G_{X_L}(t,1)=D_{v,L}((t/a_X)e_1)$ 精确成立。若只要法向比 $\ell_v/a_X$，直接按这条轴上的耦合刻度即可。甚至对任意两份有界 $u,u'$，
$$
 \begin{split}
  c|\ell_v(u-u')|-C L^{-\zeta}
       &\le |D_{v,L}(u)-D_{v,L}(u')|\\
       &\le C|\ell_v(u-u')|+C L^{-\zeta}.
 \end{split}
$$
超过误差后，差的符号也由热荷差确定。这里的正号是**原格真实温变**的，未给出沿非热耦合的同类正号。特别在[实际轨道 (5)](cusprggraph.md)的切向上，恰只剩幂误差。由此没有判定这些切向必须为零。

[input]: ../../20261212-ising-cft-independent/input.md
[local]: ../../20261212-ising-cft-independent/local.md
[transport]: ../../20261212-ising-cft-independent/transport.md
[response]: ../../20261212-ising-cft-independent/response.md
[magnetic]: ../../20261212-ising-cft-independent/magnetic.md
[cone]: ../../20261212-ising-cft-independent/cone.md
