# 整面恢复给内簇分布增加的远窗质量

在真实自由母盒的 FK 律 $\Phi_{s,k}$ 中，两张面对面的自由表面上的切向原键为 $\beta+s$，法向缝键为 $k$，其余原键为 $\beta=\beta_c$。$\nu_s$ 是去掉全部缝键所得的两份独立自由内边律。$\mathcal Q_{s,k}$ 先抽 $\nu_s$，再按当前商图的完整条件 FK 核开缝。因此 $\mathcal Q_{0,\beta}$ 正是本次规定的试验。用 $T(s,k)=E_{\nu_s}Y_k$ 读 (F1) 的原窗，$T_R=T(0,\beta)$。以下 $\preceq$ 比较所有物理边上的递增事件。

## 内边的确切权重

用 $\eta$ 表示原内边，$\pi(\eta)$ 是其簇分区，$A(i),B(i)$ 是同址两站的内簇，$\tau$ 为每枚内簇独立的公平符号。完整接缝的真空因子为

$$
 W_k(\eta)=E_\tau\prod_{i\in P}
       (1+\tanh k\,\tau_{A(i)}\tau_{B(i)})
 =\sum_{S\subseteq P}(\tanh k)^{|S|}
    \mathbf1_{\{\text{每枚左右内簇在 }S\text{ 上都有偶数端口}\}}.
                                                                    \tag{F17}
$$

真实内边际为 $W_k\,d\nu_s/E_{\nu_s}W_k$，两种律给定内边后的开缝核相同。开一条内边合并两枚不同内簇 $C,D$ 时，$W_k$ 乘上 $1+G_{\Gamma_\pi,k}(C,D)$，因为独立符号的认同等于插入 $1+\tau_C\tau_D$。于是 $W_k$ 递增。特别地，对原强度有

$$
       F_R-T_R=\frac{\operatorname{Cov}_{\nu_0}(Y_\beta,W_\beta)}
                         {E_{\nu_0}W_\beta}\ge0 .                   \tag{F18}
$$

在只有两根面对缝键、左右各一根面内键的单位方圈上可以直接检验归一。取相对角的两站，四键均取 $\beta$。两根内键在独立输入中各以 $t$ 开通，当且仅当两者都开时 $W_\beta=1+t^2$，其余报告的 $W_\beta=1$。故独立商图对角两点为 $y=2t^2(1-t)+t^2\tanh(2\beta)$，恢复内边权后为 $2t^2/(1+t^4)$。两者之差恰为 $t^4[\tanh(2\beta)-y]/(1+t^4)>0$。下面的单侧估计不需以整个 $W_\beta$ 给样本加权。[前案的环权与固定尺度缺损](../20261205-fk-overlap-growth/work/local-deficit.md)

## 一个方圈支付固定的缝强余量

存在与 $R$ 无关的 $s_*,e_*,\epsilon>0$，对 $0\le s\le s_*,\ \beta\le k\le\beta+e_*$ 有

$$
      \mathcal Q_{s,k}\ \preceq\ \Phi_{0,\beta-\epsilon}
                       \ \preceq\ \Phi_{0,\beta}.                    \tag{F19}
$$

这个方向允许在**独立输入**上试增一点面内切键和缝键，以所得远窗增量从下方估计 (F18)。单个缺损只铺在面上，上方模型还有两枚保留原体键的盒。以下降幅先缩小，使所用插值中的一切正耦合至少为 $\beta/2$。

证明固定 $s,k$ 于 $\beta$ 的一个小紧邻域，先比较 $\mathcal Q_{s,k}$ 与 $\Phi_{s,k}$。它们整图的密度比正比于 $w=1/W_k$。在沿面间距固定的一组不交小块中，各预选一个由两根缝键及两根对面切向键构成的方圈，离小块的可变边界至少一格，选其中一条缝键 $e$。给定块外完整物理边。若块内全闭，方圈四个站的内簇都孤立。只开圈上的两根切向键时，原先两个单键在商图中成为一对平行键，与外面的商图完全分离。式 (F17) 精确多出因子 $1+\tanh^2 k$。这笔变化一致于外部接线。

设 $\mu$ 是上方 FK 的块条件律，$\bar w=w/E_\mu w$。$\bar w$ 递减且在全闭状态至少为一。上述两次翻转至少有一次使 $-\bar w$ 增加固定正常数。条件于这条切向边 $g$ 的开闭，用吸引性对其余边作有序耦合。发生上述严格增量的位串有一致正概率，故 $\operatorname{Cov}_\mu(-\bar w,\omega_g)\ge c$。圈内 $\operatorname{Cov}_\mu(\omega_g,\omega_e)\ge c'$ 同样一致。可用共同热浴在下图关闭圈的外连边、打开另外两条圈边，此时上图将 $g$ 置开使 $e$ 的条件开率从 $\tanh J_e$ 升为 $1-e^{-2J_e}$。全协方差公式与固定单边后的 FKG 给任意递增 $A,B$ 和边 $g$

$$
 \operatorname{Cov}_\mu(A,B)\ge
 \frac{\operatorname{Cov}_\mu(A,\omega_g)\operatorname{Cov}_\mu(B,\omega_g)}
      {\operatorname{Var}_\mu(\omega_g)} .
$$

先将严格下界传到 $e$，再对任意递增事件 $E$ 得 $\mu(E)-E_\mu[\mathbf1_E\bar w]\ge c''\operatorname{Cov}_\mu(\mathbf1_E,\omega_e)$。在 $\mu$ 中将 $e$ 的开边赔率乘 $1-b$，事件概率恰下降 $b\operatorname{Cov}_\mu(\mathbf1_E,\omega_e)/(1-b\mu(\omega_e))$。故取固定充分小 $b>0$ 后，独立接合律的整块条件律仍受这张已削弱的真实图支配。其余单边按 $w$ 递减比较。依次更新各块及余单边，以上方 FK 的外部接线单调性耦合，得到整图支配。

每条缝键离一枚所选弱键至多固定多张方圈，面缘也可在盒内找这条链。对真实 FK 的任何递增事件，$\partial_{J_g}\Phi(E)=2\operatorname{Cov}(\mathbf1_E,\omega_g)/(1-e^{-2J_g})$。沿方圈的上述协方差比较给 $\sum_{g\in P}\partial_{J_g}\Phi(E)\le C\sum_{e\ {\rm 预选}}\partial_{J_e}\Phi(E)$，各预选键的指派重数有界。线性插值将局部削弱摊至全部缝键，得到 $\mathcal Q_{s,k}\preceq\Phi_{s,k-\epsilon_0}$，$\epsilon_0>0$ 一致于紧邻域。每条切向面键又与一根法向缝键同圈，故切向导数之和至多为法向导数之和的 $C'$ 倍。从 $(s,k-\epsilon_0)$ 将切向改动撤回并将法向升到 $\beta-\epsilon_0/2$。取 $e_*+C's_*\le\epsilon_0/2$，任意递增事件的概率沿途非减，即得 (F19)。上述论证在每一小块作条件比较，常数与面面积无关。[局部随机比较与摊键证明](../20261205-fk-overlap-growth/work/local-deficit.md) · [相邻原键的导数比较](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/perforated-interface.md)

## 分出同一对远窗的损失

由 (F19) 及 $T(s,k)$ 对两参数的单调性，

$$
 \begin{split}
 F_R-T_R \ \ge\ &
 \int_0^{s_*}\sum_{e\ {\rm 切向}}
       \frac{2}{1-e^{-2(\beta+s)}}\operatorname{Cov}_{\nu_s}(Y_\beta,\omega_e)\,ds\\
 &+\int_\beta^{\beta+e_*} E_{\nu_{s_*}}\partial_kY_k\,dk .
 \end{split}                                                        \tag{F20}
$$

两行都只用两枚**独立**的自由子盒。第一行只改变它们的内簇分布，第二行在同一内图上只改变中继网络热权。两者所用窗均为原来的 $U,V$。

第一行还可按物理新增站对计价。给定除一根切向边 $e$ 外的所有内边 $\eta_{\ne e}$。在 $e$ 关闭时按 $\beta$ 开全缝。若 $e$ 的两个内簇属于不同的最终簇 $C,D$，置

$$
   \Delta_e=\bigl(|C\cap U||D\cap V|+|D\cap U||C\cap V|\bigr)/|U|,
$$

其余取零。把 $e$ 两端认同后，原商图缝边的 FK 权须乘 $1+I$ 再归一，$I$ 是这两端已经由缝图接通的指标。若 $Y$ 为该样本的已连站对数除以 $|U|$，则两输入的条件磁读数之差正是 $(E\Delta_e+\operatorname{Cov}(Y,I))/(1+EI)$，因 $I\Delta_e=0$。FK 正关联使之至少为 $E\Delta_e/2$。在两盒自由内边的全协方差公式中，给定 $\eta_{\ne e}$ 的条件开率 $p_e^*$ 及 $Y_\beta$ 的条件均值均递增，余项非负。$p_e^*(1-p_e^*)$ 在参数紧区间有正下界。于是第一行至少为

$$
             c_\beta\int_0^{s_*}\sum_{e\ {\rm 切向}}
                         E_{\nu_s} E_{\Gamma_{e=0}}\Delta_e\,ds .    \tag{F21}
$$

这里求和的是真正不同的两窗站对在该键认同下的新增量。某处只生成一个不带窗质量的小圈时，它对这笔下界的贡献为零。[单次认同的连接量分解](../20261205-fk-overlap-growth/work/native-return.md)

第二行给多中继路径的另一笔费用。也可只在 (F19) 取 $s=0$，完全用原独立输入。给定 $\pi$ 与两端簇，若先只增直接束，则 $\operatorname{arctanh}g$ 至少增加 $e_* n$，其余束的增加亦非负。因此

$$
  F_R-T_R\ \ge\ |V|\,E_{\nu_0,a,b}
       \frac{(1-g^2)\tanh(e_* n)}{1+g\tanh(e_* n)}
  \ \ge\ |V|\,E_{\nu_0,a,b}\big[(1-g)\tanh(e_*n)\big].            \tag{F22}
$$

对到两端之间每条路都要穿过的商图桥，可把所有这些束一起计入。对连通的端对，$g$ 含所有此类桥的因子 $\prod_e\tanh(\beta n_e)$，因为断开一座桥后左右配分和的两种端号等权。其余连通块随耦合增强单调。若 $b_K$ 是这些桥中 $n_e\le K$ 的个数，$c_K=\min_{1\le n\le K}\tanh((\beta+e_*)n)/\tanh(\beta n)>1$，则

$$
       F_R-T_R\ \ge\ |V|\,E_{\nu_0,a,b}[g(c_K^{\,b_K}-1)].        \tag{F23}
$$

不连通的端对赋零。以 $g$ 倾斜的端对律下，若有固定质量须过 $\alpha\log R$ 座这样的小桥，恢复真母盒至少再增一个固定幂。若 $T_R$ 已取得所需正常数份额，则 $F_R/T_R=O(1)$，(F23) 迫使同一倾斜律的 $b_K$ 有一致指数尾。结合 (F16a)，相对直接束的增益若为固定幂，主贡献的两张根迹须相隔至少 $c\log R$，同时中继中单薄的必经桥数须紧。

对没有拓扑必经桥的图，仍有精确的带源判据。在 $\nu_0$ 上用商图的 $G_{\Gamma,k}(A,B)$ 加权选端对及内图，然后在该商图抽一份 $A,B$ 源电流和独立无源电流。记 $N_1(k)$ 为并流中只有一个电流单位、撤掉它就分开两源的束数。则

$$
  \int_\beta^{\beta+e_*} E_{*,k}N_1(k)\,\frac{dk}{k}
   =\log\frac{T(0,\beta+e_*)}{T_R}
   \le\log\frac{F_R}{T_R}
   \le\log\frac{C u_R\sqrt{B_R}\,[\log(2+R)]^2}{\sqrt R}           \tag{F23a}
$$

最右界在 (F8) 的尺度成立，来自 (F12)。等式可逐束验证。撤去唯一单位给 $J_e=kn_e$，余下两边端互不连通的权由换源等于 $\partial_{J_e}G_\Gamma(A,B)$ 乘无源配分和的平方。故桥的概率为 $J_e\partial_{J_e}\log G_\Gamma(A,B)$。给所有束求和、再按原窗磁权平均，就是 $k\,\partial_k\log T(0,k)$。全高斯反设下，恢复倍率的实际对数至多 $(1+o(1))\log R$，其下方这笔费用只需在独立子盒上测量。[实际整数流的单位桥与热导](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/marked-shell-thermal-response.md)

## 面积偏置与磁源偏置

还有一项完全不依赖远窗的尺度估计。取左面内 $m\asymp R^2$ 条无共端点的切向边，按任意固定顺序报告。设 $\xi$ 为真实母盒的内边际。给定任何相同的已报历史，下一根边 $e=xy$ 在 $\xi$ 下的开率比在 $\nu_0$ 下至少大一个固定 $\delta>0$。

具体地，条件于除 $e$ 外的内边。若 $x,y$ 在本侧已连，条件开率一样。若分属两个内簇，$\nu_0$ 的开率是 $t$，而 (F17) 的认同因子 $1+g_{xy}$ 使真实开率增加 $t(1-t)g_{xy}/(1+t g_{xy})$，$g_{xy}$ 为关闭 $e$ 所得商图的两点。要求 $x$ 的其它至多四根内边全闭，对面与 $e$ 对齐的切向键开。这个事件与已报匹配边不冲突，在 $\xi$ 的任意历史下有至少 $(1-p)^4t$ 的条件概率。此时 $g_{xy}\ge t^2$，两根缝键连到同一右簇。最后在相同历史下，$\xi$ 对其余内边支配 $\nu_0$（用递增的 $W_\beta$ 倾斜条件 FK），而未倾斜的条件开率递增，故以上正差在取消余边条件后仍然成立。

两份 Bernoulli 报告在每步的 Hellinger 亲和度即两概率质量平方根乘积之和，至多 $\sqrt{1-\delta^2}$。按同一历史反向求和，得到两份完整内边际的总变差距离至少为 $1-(1-\delta^2)^{m/2}$。

有一笔带深窗标签的分布改变可以直接定量。对 $x=i^-$（$i\in P^\circ$）及切向邻站 $y$，只给左半盒接上绕到右侧再回来的三键路径 $x,x',y',y$。积分该路径，左侧**原内边**的分布相对自由律的密度是 $(1+t^3\mathbf1_{x\leftrightarrow y})/(1+t^3G_-(x,y))$。设 $E=\{a\leftrightarrow x\text{ 仅用左内边}\}$，则在左自由盒内

$$
     \operatorname{Cov}(\mathbf1_E,\mathbf1_{x\leftrightarrow y})
                          \ge c G_-(a,x).
$$

给定除 $xy$ 外的边。若 $x$ 的其它内边全闭、$a$ 已连到 $y$，两个事件都是 $xy$ 开通，条件协方差为 $t(1-t)$。余边的条件均值均递增，故余项非负。为下估该报告概率，从 $a\leftrightarrow y$ 的输入出发，关闭 $x$ 的内边，在去掉 $x$ 的固定小半盒内用开路把它的各邻站接至 $y$，原路可绕行。有限能改边因而给报告概率 $cG_-(a,y)$ 的下界，又有 $G_-(a,y)\ge tG_-(a,x)$。补全右盒后原内边事件继续增加，故在真实 $\xi$ 下，左深窗臂的概率至少为 $(1+c)G_-(a,x)$，右侧同理。对真正内边际的两臂用 FKG，置 $n^\circ=|P_A\cap P_B\cap P^\circ|$，得到

$$
        |V|\left(E_{\xi,a,b}n^\circ-E_{\nu_0,a,b}n^\circ\right)
                  \ge c |V|\sum_{i\in P^\circ}l_i v_i
                  \ge c'R                                           \tag{F24}
$$

于 (F8) 的记录尺度，最后一步用两条单盒磁腿的 (F9)。这个 $cR$ 已带原窗权，但一对端点可以在多个地址被数到。对去重的 $F_R-T_R$，仍须按 (F20)–(F23a) 的磁量或实际重数结算。
