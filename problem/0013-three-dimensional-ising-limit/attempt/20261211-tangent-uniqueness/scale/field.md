# 混合电流的近端融合与真实温度导数

记 $G(x),q(s),u_s,v_s,b_s,B_s,w_s$ 如[正场反泡图](../field/positive-field.md)，**这些量固定在临界零场**。取常数 $K_0<\infty$。以 $N(r,L)$ 表示 $[r,L]$ 中满足 $B_s\le K_0s^3q(s)^2$ 的二幂数目。任意逆温 $\beta$ 下，令 $g_\beta$ 为零场自由二点，$Q_{\beta,h}$ 为齐次正场的未截断二点，$m_\beta(h)$ 为该场磁化，$h$ 直接进入指数。

**结论。** 在临界温度先取任意充分小的 $h>0$，令 $R_h$ 为使 $q(\lfloor R_h\rfloor)\asymp m_{\beta_c}(h)^2$ 的一个半径，如第一次不超过该平方的正整数。置 $r=1+|a-c|_\infty$，则
$$
   0\le Q_{\beta_c,h}(a,c)-G(a-c)
          \le C m_{\beta_c}(h)^2 e^{-\gamma N(r,R_h)} .             \tag{1}
$$
$(C,\gamma)$ 可依 $K_0$，$\gamma>0$。若 $w_R\le K$，$|\beta-\beta_c|\le T/u_R$，$0<h\le T b_R$，将 (1) 中温度改为 $\beta$，$G$ 改为 $g_\beta$，$R_h$ 改为 $R$ 后仍成立，常数可依 $K,T$。特别地，在这些温度和正场中
$$
 \Gamma_{\beta,h}(a,c)=g_\beta(a,c)
          -m_\beta(h)^2\left[1+O_{K,T,K_0}(e^{-\gamma N(r,R)})\right]
$$
为截断二点，误差在 $m_\beta(h)^2$ 自己的量级上计。

取充分大的 $K_0$ 并采用 [t13d 的正下密度输入][ng]。存在**固定** $\delta>0$，对全部趋零的 $\lambda=|\beta-\beta_c|+h$，$h>0$，有
$$
 0\le \partial_\beta m_\beta(h)
                \le C\lambda^\delta\,m_\beta(h)^2/h .               \tag{2}
$$
该式允许温度从任一侧逼近，不需 $w_R$ 的任何假设。特别地，普通高温侧零场磁化率 $\chi_\beta$ 满足
$$
 0\le \partial_\beta\chi_\beta/\chi_\beta^2\le C(\beta_c-\beta)^\delta,
 \qquad \chi_{\beta_c-t}\ge c\,t^{-1-\delta}\qquad(t\downarrow0).      \tag{3}
$$

证明使用[稀疏壳](../higher/annular-lower.md)和[多段换源](../higher/power-fusion.md)的方法。两条新长臂的远端都是同一枚鬼点。以下只在第一色加场，保留第二色的物理零场配分。这样两个近端由鬼点连接后，仍能在**去掉鬼点的物理图**上测试是否分离。

## 有限环面与混合权

取边长大于 $100L$ 的三维周期立方环面 $H$。简写 $g=g_{\beta,H}$、$Q=Q_{\beta,H,h}$、$m=m_{\beta,H}(h)>0$。先在环面上证明一条局部结论。设 $L\ge1$，$D$ 为以下选定的充分大固定二幂。假设
$$
 (1-D^{-1})G(u-v)\le g(u,v)\le Q(u,v)
 \le(1+D^{-1})G(u-v)\quad(|u-v|_\infty\le8L),\qquad
 m^2\le q(L)/D.                                                       \tag{4}
$$
则
$$
                    Q(a,c)-g(a,c)\le C m^2 e^{-\gamma N(r,L)}.      \tag{5}
$$
对 $r>L$ 用普通的 $Q-g\le m^2$。下文任一删点余图 $T$ 的量用下标 $T$ 表示，删处取零。由 GKS 和 GHS，
$$
 g_T\le g,\quad m_T\le m,\quad
           g_T\le Q_T\le g_T+m^2,\qquad
           Q_T(x,y)-m_T(x)m_T(y)\le g_T(x,y).
$$
$t(A)=g_T(A)$ 和 $q_T(A)$ 分别表示 $T$ 的零场和有场自旋矩，前者奇阶为零，约定 $t(u,v)=g_T(u,v)$。

第一色在 $T$ 上连接场鬼 $o$，第二色只用物理键。源集写作 $(A,B)$，$B$ 必为偶集，$A$ 由物理标号组成且在基数为奇时另含 $o$。总权除以两份不同的无源配分，于是全部质量为 $q_T(A)t(B)$。物理连通指两色总图去掉 $o$ 和鬼边后的连通，组件披露时仍记录与该组件相接的所有鬼单位。每个物理分量内第二色标签数为偶数，鬼单位数与第一色标签数同奇偶。因此披露任意多个完整物理分量后，补图的鬼奇偶自动正确。沿物理路径换色不改鬼边。

以 $\mathbb P_{T,i}^*$ 表示 $(\{i\},\varnothing)$ 的归一化律，$K$ 是 $i$ 的物理分量。对 $a,c$ 互异，$(\{a,c\},\varnothing)$ 中两点物理连通的质量恰为 $g_T(a,c)$，因为换到第二色后有物理路可逆。故 $Q_T(a,c)-g_T(a,c)$ 恰为物理分离的质量。分离时，固定 $a$ 的分量 $K$，得到边际
$$
       m_T(a)\mathbb P_{T,a}^*(dK)\,m_{T-K}(c).                     \tag{6}
$$
这也说明在 $H$ 中把分离质量除以 $m^2$ 后，两条臂分别受自己的 $\mathbb P^*$ 上盖。这个单臂公式见[正场电流 (7)][positive]。以下不给分离条件下两条臂作独立近似。

## 单臂的稀疏壳下尾

对 $\mathbb P_{H,i}^*$，$i=a,c$，用[稀疏壳稿的归一化](../higher/annular-lower.md)，以 $a$ 为心。令
$$
 W_s(v)=\frac{\phi((v-a)/s)}{\sum_u\phi((u-a)/s)G(a-u)},\quad
 Z_s=\sum_{v\in K}W_s(v),\quad \nu_s(v)=W_s(v)G(a-v).
$$
其中 $\phi\ge0$ 光滑，紧支于 $1<|x|_\infty<2$ 且非零。对任意固定 $\epsilon\in(0,1)$，可取 $D$ 充分大，$c_\epsilon>0$，使得每一组 $L\ge s_1>\cdots>s_k\ge Dr$、$s_j/s_{j+1}\ge D$ 上有
$$
       \mathbb P_{H,i}^*\!\left(\sum_{j=1}^k Z_{s_j}<(1-\epsilon)k\right)
                       \le e^{-c_\epsilon k}.                       \tag{7}
$$

这里没有远端平移代价。核验所需的新恒等式如下。用 $\mathbb E_{\varnothing,T}$ 表示两色各无源。删去触及任意指定标记的完整物理分量，记余图 $U$。对源臂未触及标记的事件 $\mathcal A$，
$$
 \begin{aligned}
 m_T(i)\mathbb P_{T,i}^*(\mathcal A)
   &=E_{\varnothing,T}m_U(i),\\
 m_T(i)\mathbb P_{T,i}^*(\mathcal A,\,v\in K)
   &=E_{\varnothing,T}[g_U(i,v)m_U(v)] .
 \end{aligned}                                                       \tag{8}
$$
第一式先披露标记分量。第二式再在同一余域沿 $i,v$ 的物理路径换色，第二色有源 $iv$ 时反向路径必存在。若只标记 $w$，则
$$
 E_{\varnothing,T}[m_T(v)-m_U(v)]=g_T(v,w)m_T(w),\qquad
 E_{\varnothing,T}[g_T(i,v)-g_U(i,v)]\le g_T(i,w)Q_T(v,w).           \tag{9}
$$
后一式在第二色放 $iv$ 源，删除损失恰对应 $w$ 在该源分量。沿 $v,w$ 物理路换源到第一色后丢掉事件。第一色在场图上，故这一步只取上界。对 (8) 的单访式减去再标记 $w$ 后的量，结合 (9) 得
$$
 m_T(i)\mathbb P_{T,i}^*(v,w\in K)\le
 m_T(v)g_T(i,w)Q_T(v,w)+m_T(w)g_T(i,v)g_T(v,w).                     \tag{10}
$$
这些式子含重标，$m_T(i)=0$ 时将未归一权读为零。

令 $W_j=W_{s_j}$。在同一套混合无源试验中依次用均值 $tW_j(v)$ 的独立 Poisson 标记删簇，余图 $T_j$，$T_0=H$。记
$$
 L_j(v)=E_{\varnothing,H}m_{T_j}(v),\quad
 F_j=\exp(-t\sum_{\ell\le j}Z_{s_\ell}),\quad
 p_j=E_{H,i}^* F_j=L_j(i)/m .
$$
对小固定 $\alpha>0$，按 $j$ 归纳
$$
 p_j\ge b p_{j-1},\qquad
 |L_j(i+u)-mp_j|\le\alpha m p_j\quad(|u|_\infty\le4s_j/D),
$$
其中 $b\in(0,1)$ 可与 $D$ 及 $0<t\le1$ 无关。$L_0=m$。由 (4) 及原格尺度、梯度估计，
$$
 \sum W_j(v)g(i,v)=1+O(1/D),\qquad
 \sup_{u\text{ 在所选壳上}}\sum_v W_j(v)Q(u,v)\le C.
$$
(8) 给密度 $F_{j-1}/p_{j-1}$ 下的 $E Z_{s_j}\le C$，由 Jensen 得第一项。$L_j(i+u)$ 可将全部标记平移 $-u$ 后在同一 $i$ 处计算。以 (8) 望远镜展开前缀原指数、后缀移位指数，丢掉后缀，每个第 $\ell$ 差的费用除以 $m$ 至多
$$
 \frac{C|u|_\infty}{s_\ell u_{s_\ell}m}
       \sum_{|v-a|_\infty\le3s_\ell}g(i,v)L_{\ell-1}(v)
             \le C p_{\ell-1}|u|_\infty/s_\ell .
$$
除以 $p_j$ 并求和至多 $C\sum_{l\ge1}(bD)^{-l}$，证第二项。

为从下估计 (8) 的乘积，在第 $j$ 壳取 $v$，对 $T$ 记 $U_1=g_T(i,v)$、$U_2=m_T(v)$。一次披露前后 $(g(i,v)-U_1)U_2$ 的增量至多 $U_2$ 乘 $U_1$ 的损失。第 $\ell<j$ 步，逐点用 (9)，将 $U_2$ 以上一步终值上盖，再平均独立标记。费用至多
$$
 tL_{\ell-1}(v)\sum_w W_\ell(w)g(i,w)Q(w,v)
         \le C m p_{\ell-1}g(i,v)\,s_j/s_\ell .
$$
除以 $mp_{j-1}g(i,v)$ 并求和仍至多 $C\sum_{l\ge1}(bD)^{-l}$。取 $\alpha$ 小、$D$ 大，因而在密度 $F_{j-1}/p_{j-1}$ 下的均值至少 $1-\epsilon/4$。二次矩由 (10) 在 $T_{j-1}$ 上平均、保留唯一的余域 $m_T$、其余腿用 (4) 上盖，至多固定常数。对 $e^{-tZ}$ 用 $1-tZ+t^2 Z^2/2$，取小固定 $t$，$p_j/p_{j-1}\le1-t(1-\epsilon/2)$。乘积和指数 Markov 即证 (7)。

## 两批标记的分离

下面按[多段换源稿 (3)–(5)](../higher/power-fusion.md)分段。每段三个带，每带 $l$ 枚相邻比至少 $D$ 的好壳，所有段在同一列壳上。每段独立地给红、蓝各抽一对标点，均匀选两个不同的带，各带先均匀选壳再依 $\nu_s$ 抽站。红、蓝新标签集记为 $A,B$，对应的同段同组二点积记为 $P_A,P_B$，二点统一用 $g$。若两组共标，分离质量取零。记 $\mathcal M_T(A,B)$ 为第一色无源、第二色带全部 $A\cup B$ 源时，任一物理分量不同时含红蓝标签的质量。分离要求使任何物理分量携带偶数枚本组标记。

**单段。** 先考察普通两色都无鬼的权 $\mathcal M_T^0(uv,wl)$，$u,v$ 是红对，$w,l$ 是蓝对（此处 $l$ 为站名）。它等于 $g_T(u,v)g_T(w,l)-U_T(u,v,w,l)$，其中 $U_T=-\kappa_{4,T}/2$。在 (4) 下[多段换源稿 (3)](../higher/power-fusion.md)的原证明给
$$
 E_{\rm 标}\frac{\mathcal M_T^0(uv,wl)}{g(u,v)g(w,l)}\le1-\kappa .
$$
只需 $g_T\le g$、中间好壳的平方行和至多 $C B_{4s}$、四枚长腿有固定倍数比较。(4) 在这三处均只将常数改变固定倍数。故 $\kappa>0$ 与 $D,l,L$ 无关。

在两色 $(\varnothing,\{u,v\})$ 的物理源分量上，不带任何鬼单位的部分相对于无场完整分量律的密度为
$$
       g_T(u,v)\exp[-W_T(K)],\qquad
 W_T(K)=\log E_{T,0}e^{h\sum_{i\in T}\sigma_i}
              -\log E_{T-K,0}e^{h\sum_{i\in T-K}\sigma_i}\ge0.
$$
只改变第一色外围配分，故指数系数为一。此部分的总质量下界为 $Q_T(u,v)-m_T(u)m_T(v)$，因为两色都施场时相同密度的指数系数为二，此时未接鬼的全部质量正是截断二点。特别地，混合试验中源分量携带鬼单位的质量至多 $m^2$。先披露红对的物理分量，剩余蓝对质量是 $g_{T-K}(w,l)$。因此
$$
       \mathcal M_T(uv,wl)\le\mathcal M_T^0(uv,wl)+m^2g(w,l).
$$
由 $g(u,v)\gtrsim q(L)$，取 $D$ 充分大，得混合单段收缩 $1-\kappa/2$。

**多段。** 在任意 $j$ 个指定段仍有
$$
        E_{\rm 标}\frac{\mathcal M_H(A,B)}{P_A P_B}\le(1-\kappa_1)^j  \tag{11}
$$
且 $\kappa_1>0$ 与 $D,l,L$ 无关。具体地，沿用[多段换源稿 (4)–(5)](../higher/power-fusion.md)把某个标记与别段标记同分量的段记为坏段。好段依次披露，每段可用上述余域一致上盖。对 $b$ 个坏段，至少一种标签组有 $b/2$ 个以上的段在该组内越段。固定这组为红，先揭所有含红的分量，剩余蓝矩 $t(B)$ 用 $e^{Cb/D}P_B$ 上盖。红组的权是 $(\varnothing,A)$。每个带标分量独立任选偶子集，至少存在一种选择使 $b/4$ 个以上的红对被拆开。沿物理路把选中标记 $I$ 切换到第一色，丢掉事件给上界 $q_T(I)t(A\setminus I)$。两组矩分别用增广图和物理图的 Wick 上盖。$I$ 为偶集，增广图没有鬼标，所有标点间的每条 $Q_T$ 腿与 $g_T$ 腿均受 (4) 上盖。故有序半径的配对计数逐字适用，权至多 $P_A e^{Cb/\sqrt D}(C/D)^{b/32}$。求和至多 $4^b$ 种选择和两组，坏段代价为 $\omega(D)^b$，$\omega(D)\to0$。再对坏段集合求和得 (11)。

## 原来两条通鬼臂

在 (6) 的分离记录上把两物理分量记为 $K,L'$。仍设选中 $j$ 个段。若一条臂含它那一组的全部偶数枚标签，可沿物理路将整组切换到第二色。因此
$$
 \mathrm{wt}(\mathrm{sep},A\subset K,B\subset L')
          \le q_H(\{a\}\cup A)\, q_H(\{c\}\cup B)\,\mathcal M_H(A,B).    \tag{12}
$$
确实先固定 $K$，在 $H-K$ 中将 $B$ 换给第二色，丢事件后提出 $q_H(\{c\}\cup B)$，剩下 $g_{H-K}(B)$，这里 $g_{H-K}(B)$ 指零场偶矩。换为先揭所有携带 $B$ 标签的分量，所余图中把 $A$ 换给第二色，提出 $q_H(\{a\}\cup A)$，余下恰为 (11) 中的分离质量。这正是[多段换源稿 (7)](../higher/power-fusion.md)的两次披露，但两批新标都放在**没有鬼边的第二色**，此前的通鬼远端留在已提出的矩中。

用增广图 Wick 配对估计 $q_H(\{a\}\cup A)$，把唯一鬼标排在最外。它配任何物理标都给同一个 $m$。于是有序配对估计给
$$
        q_H(\{a\}\cup A)P_A
        \le m e^{Cj/D}\prod_{v\in A} G(a-v)                           \tag{13}
$$
及蓝色对应式。这里无需 $m/q(s_{\max})$ 小，因为切口以外仅一枚鬼标时，跨切口边数必为一，那一处的额外指数恰为零。也可在每个配对中直接约去唯一的 $m$。最内端从 $a$ 换成 $c$ 的误差由最小半径 $\ge Dr$ 控制。

对带 $I$ 记 $X_I=l^{-1}\sum_{s\in I} Z_s$，该段 $Y$ 为三种不同带对的 $X_I X_{I'}$ 的平均。由 (11)–(13)，任意 $j$ 个指定段上，
$$
 m^{-2}\!\int_{\mathrm{sep}}\prod_{\text{指定段}} Y(K)Y(L')\,d\mathrm{wt}
                              \le \rho^j,\qquad \rho<1 .
$$
取 $\epsilon,\theta$ 足够小使 $(e/\theta)^\theta[\rho/(1-\epsilon)^4]^{1-\theta}<1$，再取 $D$ 足够大同时满足 (7)，最后固定大 $l$。从 $N(r,L)$ 枚好壳中按间隔抽取 $k\ge c_{D,l} N(r,L)-C_{D,l}$ 个整段。若超过 $\theta k$ 个段的某个 $X_I$ 未达 $1-\epsilon$，则一条臂至少有 $\theta k/2$ 个不同带未达标。对这些带上的全部壳使用 (7)，再用 (6) 的边际上盖，除以 $m^2$ 后代价至多 $2\cdot 2^{3k}e^{-c_\epsilon l\theta k/2}$。其余情形选取至少 $(1-\theta)k$ 个达标段，用上式及二项计数，同样得到指数衰减。这证明 (5)。

## 回到实际温度

对任意固定 $h>0,\beta$，正场周期极限为唯一 Gibbs 态。零场周期极限和自由态的偶矩一致，因为[Raoufi 的不变态定理][Raoufi]将两者表示为正负相的混合。固定 $h$ 后让环面任意大，涉及 (4) 的只是一批有限距离。临界点取 $L=c_D R_h$，用 $Q-G\le m^2$、$q(t)/q(s)\le Cs/t$ 及固定倍径比较，选 $c_D$ 足够小使 (4) 有严格余量。截去的好尺度数至多一个常数。由此得 (1)。

若 $w_R\le K$ 且 $|\beta-\beta_c|\le T/u_R$，$h\le T b_R$，则
$$
            m_\beta(h)^2+\sup_x |g_\beta(x)-G(x)|
                                          \le C_{K,T} v_R.            \tag{14}
$$
为证，施辅助场 $H=A b_R$，$A\ge T+1$ 充分大。先在环面上，原临界 $m_{\beta_c}(2H)\le M=C_K A^{1/3}\sqrt{v_R}$ 由[正场估计 (1)](../field/positive-field.md)，取足够大环面并留因子二。记 $\Gamma$ 为截断二点、$\chi$ 为行和。GHS 给 $\partial_\beta m\le6m\chi$。从 $2H$ 起以 $-12M$ 的斜率随逆温增加，固定选 $A$ 使 $12MT/u_R\le H$，则 $m$ 不可能首次向上越过 $M$。所以固定场 $H$ 的整个温区上 $m\le M$、$\chi\le M/H=:\mathcal L$。

在该场上令 $E$ 为温区内全部站对的 $|Q_{\beta,H}-Q_{\beta_c,H}|$ 的上确界。用[双层比较 (2)](../core/bilayer.md)的逐键上盖，对每条真实最近邻边求和，得到
$$
       0\le\partial_\beta Q_{\beta,H}(i,j)
                 \le C[\sum_z\Gamma(i,z)^2+M^2\mathcal L].
$$
对 $\sum\Gamma^2$，用 $\Gamma\le Q_{\beta_c,H}+E$。临界零场环面二点在距离 $\le R$ 的部分有平方行和 $\le 2B_R$，其余位移有一致上盖 $C v_R$。后一条可直接由环面 MMS，将任一最大坐标绝对值 $\ge R$ 的点水平折向相同方向上距原点 $\lfloor R\rfloor$ 的点，再将横坐标折到零，取环面充分大；沿偶数边长环面，过点和过键反射都可用。近处作 $g_{\beta_c}\Gamma\le(g_{\beta_c}^2+\Gamma^2)/2$，远处取点态界，得
$$
 E\le C T u_R^{-1}[ B_R+(v_R+M^2+E)\mathcal L ] .
$$
取 $A$ 大至 $CT\mathcal L/u_R\le1/2$，用 $B_R\le K u_Rv_R$，即得 $E\le C_{K,T} v_R$。各温度从零场到 $H$ 的未截断二点差至多 $M^2$。耗尽给 (14)，由此在 $L=c_{D,K,T}R$ 再用 (5)。这里不要求 $h$ 对 $b_R$ 有相对下界。

对无 $w_R$ 前提的 (2)，更粗的控制即可。设 $H=\sqrt\lambda$。在大环面和场 $H$ 下 $\chi\le 1/H$，上面两种热导数都至多 $C/H$。临界 $m_{\beta_c}(H)\lesssim H^{1/5}$，故
$$
           m_\beta(h)^2+\sup_x |g_\beta(x)-G(x)|\le C\lambda^{1/5}.
$$
对局部 (4) 也可先在环面上作相同估计，以环面的临界零场 $g_{\beta_c,H_{\rm torus}}$ 为参照，最后只在 $|x|_\infty\le8L$ 内用临界局部收敛。取 $L=\lambda^{-1/20}$，因 $q(\lfloor 8L\rfloor)\gtrsim L^{-2}$，(4) 有严格余量。由[正下密度][ng]可选 $K_0$ 使 $N(2,L)\ge c\log L-C$。所以任一近邻键 $e$ 的实际响应满足
$$
             0\le Q_{\beta,h}(e)-g_\beta(e)\le C\lambda^\delta m_\beta(h)^2 .
$$
均匀场下，$\partial_h Q_{\beta,h}(e)/h$ 非负且非增。有限图上可用[逐键实场增量][thermal]，其式 (4) 只用先揭避鬼的磁分量，余域磁化除场强由 GHS 非增，删域配分比也非增。故
$$
 0\le\partial_\beta m_\beta(h)=3\partial_h Q_{\beta,h}(e)
           \le \frac6h[Q_{\beta,h}(e)-g_\beta(e)] .
$$
环面上严格成立，充分大的环面上界同常数。可在任意紧正场、紧温度区间先积分再取极限，故逆磁化的对应积分界在无限态仍成立。正场下用通常的解析性或可和热导给 (2)。高温侧在 $h\downarrow0$ 除以 $h$，由零场高温的解析性或直接对 $h/m_\beta(h)$ 的温度积分界取极限得 (3)，其中使用了 $\chi_\beta\uparrow\infty$ 的临界发散。

若 $\beta>\beta_c$，把 $h$ 送至 $0+$ 时 $Q_{\beta,h}$ 的极限为正相二点，按[同一定理][Raoufi]仍是 $g_\beta$。此时 (5) 左侧趋零，截断二点与零场自由二点的差恰为 $-m_\beta(0+)^2$，不可把正相的截断二点当作零场自由二点。

## 两侧的齐次磁化

(2) 直接给出零场自发磁化的一个指数界。取 $0<a<1$ 使 $m_{\beta_c}(h)\le C h^a$，例如[正场估计 (6)](../field/positive-field.md)给 $a=1/5$，采用严格的磁化率幂上界时还可取 $a>1/5$。对 $t\downarrow0$，
$$
       m_{\beta_c+t}(0+)\le C' t^{(1+\delta)a/(1-a)}.               \tag{15}
$$
确实置 $H=A t^{(1+\delta)/(1-a)}\le t$。固定该场，对 $\partial_\beta(1/m)$ 用 (2) 从临界点积分，得到 $1/m_{\beta_c+t}(H)\ge1/m_{\beta_c}(H)-C t^{1+\delta}/H$。取 $A$ 充分大，第二项至多第一项之半，再撤场即得 (15)。两侧同一估计更给
$$
 \left|\frac{m_{\beta_c}(H)}{m_\beta(H)}-1\right|
 \le C t(t+H)^\delta m_{\beta_c}(H)/H,\qquad |\beta-\beta_c|\le t.
$$
特别地 $w_R\le K$、$H=b_R$ 时，只要 $0<\alpha<\min(\delta,1/2)$，在 $t=R^\alpha/u_R$ 上右端为 $O(R^{-\delta+\alpha})$，因为 $t+H\lesssim R^{-1}$ 及 $m_{\beta_c}(H)/H\lesssim_K u_R$。更一般的温度稳定性和同一导数的另一条证明见[热导数的幂估计](../core/rate.md)。

## 有限图核验

在本目录运行 `uv run python -B check.py`。程序对三角形、带一条对角线的四边形、六边形作有理数精确比较。逐边独立求和零、正偶、奇三种物理重数，再按第一色奇偶约束对鬼边求和。自旋侧单独枚举。测试包括不均匀场、零场站、重标与所有删除标记集。六边形上检验 (12) 的全部 $720$ 种六标排列及同一组单段质量比较。程序只检验有限图代数，不涉及可选壳数或热力学极限。

[ng]: ../../20261211-critical-magnetic-path/paper/field.tex
[positive]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/positive-field-magnetic-connection.md
[thermal]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-thermal-crossover/work/free-cube-turn.md
[Raoufi]: https://arxiv.org/abs/1710.07608
