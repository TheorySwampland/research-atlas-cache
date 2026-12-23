# 已删磁簇的原符号怎样预测磁化和磁化平方

在固定边长比的三维临界自由盒 \(I\) 取四枚预定正体窗，\(Y\) 为四窗和，用原方差归一成 \(E Y^2=1\)。在 \(3/2\) 的共同好尺度写 \(h=\chi_L/L^3\asymp L^{-3/2+o(1)}\)，逐站有 \(G_I(Y,u)\le C\sqrt h\)。取已到达的删根终点 \(U=\bigcup_{j\le k} C_j\)，其几何与接下来抽的原自旋独立。每枚 \(C_j\) 是在上一余图内按一枚原窗的磁二点抽的真实有源加真空分量。允许四窗轮换及几何停时。取 \(k\) 及停前方差比例下界的倒数均至多为固定对数幂。对成功报告有 \(\operatorname{Var}(Y\mid\sigma_U=\tau)\le C\alpha\) 对各 \(\tau\) 一致。[原符号终点及截断步数](seam-erasure-sign.md)

在此终点，实际原符号对磁化平方的预测有一个三维尺度限制。固定 \(0<\theta<1\)，即使能看到**所有已删簇**，并在看完几何后任意选择有号系数，把两端相距至多 \(L^\theta\) 的原符号积作线性组合，所能解释的 \(Y^2\) 方差也至多 \(L^{-3(1-\theta)/2+o(1)}\)，这里对几何取均值。若原场沿该列高斯，完整相对符号报告却解释 \(2-o(1)\) 的方差。差额必须在宏距符号积或更高阶的相对符号函数中寻找。

## 一枚仍能翻号的原站有多少预测力

先固定任意 \(U\)，写 \(m(\tau)=E_I(Y\mid\sigma_U=\tau)\)。对 \(u\in U\) 让其余已测原站停在绝对报告 \(\eta\)，定义
\[
 b_u=G_{I-(U\setminus\{u\})}(Y,u),\qquad
 q_u(\eta)=\tfrac12[m(\eta,u+)-m(\eta,u-)] .
\]
删去站上的 \(Y\) 系数在 \(b_u\) 中置零。任意混合正负的 \(\eta\) 都有
\[
                 0\le q_u(\eta)\le b_u.                              \tag{1}
\]
下界由铁磁单调性。给剩余图中 \(u\) 加一枚实外场，使它在 \(\eta\) 条件下的边缘恰为公平。此举不影响再钉住 \(u\) 后的任何条件律。此时 \(q_u\) 就是给定 \(\eta\) 且已经调平 \(u\) 的 \(\operatorname{Cov}(Y,\sigma_u)\)，Ding–Song–Sun 给任意外场下的逐站协方差上界，正是 \(b_u\)。这也解释了为什么无需为稀有符号另付 \(1/\operatorname{Var}(\sigma_u\mid\eta)\)。[任意实场协方差上界，推论 1.3](https://arxiv.org/html/2107.09243#S1)

于是 \(T(\tau)=\sum_{u\in U}b_u\tau_u-m(\tau)\) 逐坐标递增，与同样递增的 \(m\) 由 FKG 正相关。又有 \(E[m\sigma_u]=G_I(Y,u)\)。因而
\[
 1-C\alpha\le E m^2\le \sum_{u\in U}b_u G_I(Y,u),
 \qquad \sum_{u\in U} b_u\ge c/\sqrt h .                            \tag{2}
\]
首个下界使用此份 \(U\) 已经成功。每个 \(b_u\le G_I(Y,u)\le C\sqrt h\)，所以至少需要 \(c/h\) 枚原站才能达到所需预测量。更精确的账目是 (2) 的实际 \(b_u\)：其它已报站全部移去以后，从该站进入磁窗的二点仍须合计够大。对一个单独的本色根，还可用已有结果 \(N_S=\operatorname{Var}E[Y\mid\sigma_S]\le\Pr(K\cap S\ne\varnothing)\) 及其精确的 \(\chi^2\) 余项。各次根在变动余图中抽取时，不能把它们误当成独立的原本色根来套这一上界。[一枚本色根的真实自旋预测](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/root-spin-prediction.md#一枚普通本色根保留多少信息)

## 所有近对原符号的最佳二次预测

设 \(\mathcal P\) 为一批互异的无序站对，不含同站对。给每对任意实系数 \(a_{uv}\)。在原零场有限自由盒有
\[
  \operatorname{Var}_I\left(\sum_{\{u,v\}\in\mathcal P}
                     a_{uv}\sigma_u\sigma_v\right)
                  \ge c_{\beta_c}\sum_{\{u,v\}\in\mathcal P}a_{uv}^2.
                                                                    \tag{3}
\]
这个下盖允许所有距离及系数间的抵消。证明时，将每个站以概率 \(1/2\) 独立保留成 \(A\)，然后给定 \(A\) 外的全部自旋。\(I[A]\) 的各个最近邻分量在此条件下独立。若一对不相邻的 \(u,v\) 都是 \(I[A]\) 中的孤点，用两枚条件中心化自旋的乘积作正交测试。若一对相邻的 \(u,v\) 单独构成 \(I[A]\) 的一个二站分量，就在这两枚原自旋的四状态律中，把 \(\sigma_u\sigma_v\) 投影到 \(1,\sigma_u,\sigma_v\) 的正交补，两站分量间仍条件独立。每个测试的方差有统一正下界：孤点由有限能，二站分量所有四种赋号的条件概率均有仅依六邻耦合的正下界，以公平四号测度比较最小平方误差即可。同一份 \(A\) 中所有这些测试两两正交，包括两个孤点对共用一个端点的情形。每个测试只看见其自身的 \(a_{uv}\)，其它项至少少一枚所需端点，故条件方差下盖这些 \(a_{uv}^2\) 之和乘常数。每一事前指定站对满足相应孤立条件的概率至少 \(2^{-14}\)。最后对 \(A\) 与外部符号积分即得 (3)。

另一方面，原 \(Y\) 是非负线性源，故 GKS 与 Lebowitz 给
\[
 0\le\operatorname{Cov}_I(Y^2,\sigma_u\sigma_v)
    =2G_I(Y,u)G_I(Y,v)-K_I(Y,Y,u,v)\le C h .                       \tag{4}
\]
由 (3)–(4)，若 \(L^2(\mu_I)\) 中的 \(\Pi_\mathcal P\) 表投影到这些**中心化**符号积的线性张成，则
\[
        \|\Pi_\mathcal P(Y^2-1)\|_2^2\le C h^2 |\mathcal P| .        \tag{5}
\]
这不是把每一枚符号积的单独预测力相加的独立性假设。式 (3) 正是处理了它们共用端点及彼此相关的代价。

现在用实际几何 \(\mathcal P_r(U)=\{\{u,v\}\subset U:\ 0<|u-v|_\infty\le r\}\)。设任一步启动时其源窗相对原始方差的比例至少为 \(s>0\)，源窗以总质量一计。在该步余图 \(D\) 中，磁端势由整盒的 \(C h\) 上盖，源对分母至少 \(c s h\)。一访、两访给
\[
 \Pr(u\in C_j\mid D)\le C h/s,\qquad
 \Pr(u,v\in C_j\mid D)\le (C h/s)G_I(u,v).
\]
两点落在不同步时，先对后一步条件化，再积前一步，得联合率至多 \(C(h/s)^2\)。因此
\[
 E|\mathcal P_r(U)|\le
 C L^3\left[(k/s)h\,\chi_{Cr}+(k/s)^2 h^2(r+1)^3\right].          \tag{6}
\]
若观察集由成功历史筛出，先对全体截断历史使用 (6)，再除以成功概率。在剩余 \(p_*=3/2\) 分支，轴幂下极限及 MMS 给 \(\chi_r\le r^{3/2+o(1)}\)，而 \(k/s=L^{o(1)}\)。于是对 \(r=L^\theta\) 有
\[
 E_U\|\Pi_{\mathcal P_r(U)}(Y^2-1)\|_2^2
                        \le L^{-3(1-\theta)/2+o(1)}.                 \tag{7}
\]
这覆盖所有原近邻键能及其任意有号、依报告选出的组合。[带源根的一访、两访](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md#3-a-two-leg-capacity-and-forced-native-paths)

完整报告中 \(S_U=E[Y^2\mid\sigma_U]\) 本来就只依相对符号。成功时给定绝对符号，\(Y-m\) 一致次高斯且方差至多 \(C\alpha\)，故
\[
 E\operatorname{Var}(Y^2\mid\sigma_U)
     \le E\!\left[(Y^2-m^2)^2\right]\le C\alpha,\qquad
 \operatorname{Var}(S_U)\ge 2-d_I-C\alpha .
\]
取 \(\alpha=1/\log L\)，若 \(d_I\to0\)，完整报告保有的方差趋于二。又因每对自旋都在 \(U\) 中，\(\Pi_{\mathcal P}(S_U-E S_U)=\Pi_{\mathcal P}(Y^2-1)\)。式 (7) 的平均上盖保证可与高概率的原删根成功同时取得。于是即使在同一份报告上对所有近对作最佳回归，仍留下 \(2-o(1)\) 的回传费用。这些费用不能由近邻热响应的相加解释；远距二体及三个以上相对符号的联合函数仍待控制。

同一限制也适用于逐块读出有限枚原号后把各块报告相加。固定整数 \(m\)，将 \(U\) 中部分站任意分成 \(n\) 个不交组 \(B_i\)，每组至多 \(m\) 站。容许各组的站相距很远，且每组函数 \(F_i(\sigma_{B_i})\) 任意。那么对每份几何有
\[
 \sup_{F_i}\frac{\operatorname{Cov}_I(Y^2,\sum_i F_i)^2}
                  {\operatorname{Var}_I(\sum_i F_i)}
                   \le C_{m,\beta_c}\, h^2 n .                       \tag{7a}
\]
零方差时比值置零。给两个组之间存在最近邻原键的组图染至多 \(6m+1\) 色。选同色的各组，条件于组外全部自旋后，各组独立，且组内至多 \(m\) 枚号的每个原子概率均有仅依 \(m,\beta_c\) 的正下盖。故总方差至少为该色各 \(F_i\) 在公平号律下的方差之和乘常数；取最有利的颜色得全部之和的固定比例。对分子，将各 \(F_i\) 在其至多 \(m\) 个公平号上作 Walsh 展开。奇次项由原零场反演给零。任意非空偶次项 \(\sigma_B\) 有 \(0\le\operatorname{Cov}_I(Y^2,\sigma_B)\le C_m h\)：对两端 \(x,y\)，在 \(xyB,0\) 的未归一质量中协方差恰是 \(x,y\) 未相通的质量。这样的 \(x\) 分量必含某个 \(z\in B\)。沿 \(x,z\) 换色并取消余下限制，得到 \(G_I(x,z)\langle\sigma_y\sigma_{B\setminus z}\rangle_I\) 的上盖，再用 Wick 上盖将 \(y\) 配给另一个 \(z'\in B\)。对 \(Y\) 的两端求和，每项至多 \(C h\)。Walsh 系数的平方和正是公平号方差，用 Cauchy–Schwarz 得 (7a)。在 \(|U|\le L^{3/2+o(1)}\) 的成功记录上，每个有限组内部怎样计算都可以，最终仅相加时解释量仍至多 \(L^{-3/2+o(1)}\)。

## 把旧近根估计放回正线性预测

在同一盒几何中，令 \(A=\sum b_u\sigma_u,\ b_u\ge0\)，可任取支撑于删根内区的实际权重。旧融合结果在另一列已给距离不超过 \(L^\theta\) 的近端、相隔宏观的两枚远端一个定额的四点与交叉磁腿之比。就算在同列上的每个近对都给到交叉磁腿的全额，仍有
\[
 \frac{\sum_{|u-v|\le r} b_ub_v K_I(Y,Y,u,v)}
      {\operatorname{Var} A}
   \le \frac{C h}{[q(3r+O(1))-C h]_+}
   \le C (r/L)^\eta,\qquad \eta=(3-\log_2 6)/2>0,                 \tag{8}
\]
末式用于 \(1\le r=o(L)\) 的可用尺度，零分母时弃用中间上盖。确实，分子各项由 (4) 中的两根磁腿上盖；分母在同一组正权近对上至少支付自由盒的 \(G_I(u,v)\ge q(3r+O(1))-Ch\)，其中用了内区的六面比较。为见最后一界，令 \(t=(3r+O(1))/L\)，可用尺度给 \(\chi_{tL}\le C\chi_L t^{3-\log_2 6}\)，滑动红外给 \(\chi_{\ell L}\ge c\ell^2\chi_L\)。取 \(\ell=A t^\eta\) 且 \(A\) 固定充分大，两壳相减后用 \(\chi_{\ell L}-\chi_{tL}\le C(\ell L)^3 q(tL)\) 即得。近距离固定时也可直接用格点下界。此论证说明近根定额经过实际线性符号归一仍会衰减。式 (5)–(7) 更允许在热读数上选择有号权。[固定距离幂的接通](../../20261205-four-source-bubble/fusion.md) · [自由盒磁腿及尺度比较](interior-transfer.md#让四条磁腿留在同一个子盒)

## 一枚或几枚真实删根上的三个符号可以带回有向四点

在 \(U\) 的内区中选择三组非空站，允许来自同一枚根。三组间以及与第四个原窗 \(Y_0\) 都相隔 \(cL\)，\(Y_0\) 仍用原方差归一。每组放任意与原自旋独立的概率荷 \(\lambda_i\)，写 \(A_i=h^{-1/2}\sum_{u}\lambda_{i,u}\sigma_u\)，\(s_i^2=\operatorname{Var}_I A_i=h^{-1}\mathcal E_{G_I}(\lambda_i)\)。从三个原符号读数直接构成
\[
 B=A_1A_2A_3-G_I(A_1,A_2)A_3-G_I(A_1,A_3)A_2-G_I(A_2,A_3)A_1.
\]
在同一份 \(U\) 上，就有
\[
 \operatorname{Cov}_I(E[Y_0\mid\sigma_U],B)
  =-K_I(Y_0,A_1,A_2,A_3)\le-c/\log L,\qquad
       \frac{\operatorname{Cov}_I(Y_0,B)^2}{\operatorname{Var}_I B}
              \ge \frac{c}{(\log L)^2 s_1^2 s_2^2 s_3^2}.           \tag{9}
\]
第一式是零场四阶定义，再用在内区逐确定四端的自由盒统一下盖。每组荷总质量固定，不因其几何而丢常数。第二式来自原六矩的 Wick 上盖，给 \(E(A_1A_2A_3)^2\le 15s_1^2s_2^2s_3^2\)，三个扣项由 Cauchy–Schwarz 同样控制。将 \(B\) 随所有原站一起翻号，它正好变号；其平方及它同原窗的相关仍不依赖选哪一种整体朝向。这是有确定符号的实际磁量预测。它对线性磁化的预测尚未作正交扣除，不能把 (9) 称作超过所有线性预测的净增量。在三组分别只有一枚站时，三点律的纯三阶方向也可精确扣除：将 \(\sigma_u\sigma_v\sigma_w\) 向三枚单站自旋作线性投影，系数为 \(G_{\{u,v,w\}}^{-1}(G(v,w),G(u,w),G(u,v))^\mathsf T\)。三站相隔宏观时这与上式扣项的系数逐项相差 \(O(h^2)\)，对归一 \(Y_0\) 的协方差误差为 \(O(h^{5/2})\)，小于保留下来的 \(c h^{3/2}/\log L\)。[确定四端及固定自由盒回传](interior-transfer.md#在盒内计算重复相遇)

## 由哪几枚有真实磁质量的原 FK 簇支付剩余量

在同一原宿主抽与删根几何独立的 Edwards–Sokal 图 \(\omega\)，记每枚 FK 簇的**原窗**权重为 \(w_A\)，已按 \(Y\) 的方差归一。其原符号 \(\epsilon_A\) 在给定图后是独立公平号。让 \(j(A)\) 记录第一次从哪枚 \(C_j\) 碰到 \(A\)，未碰到则取 \(\infty\)。给定 \(\omega,\sigma_U\)，每个 \(j(A)<\infty\) 的号都已经由它在真实删根上的一个原自旋确定，未碰到的号仍相互独立。令
\[
 L_j=\sum_{j(A)=j}w_A\epsilon_A,\quad
 Q_j=\sum_{j(A)=j}w_A^2,\quad Q_\infty=\sum_{j(A)=\infty} w_A^2.
\]
固定几何 \(U\) 且尚未读自旋时，在给定 \(\omega\) 后各 \(L_j\) 独立。给定 \(\omega,\sigma_U\) 后的原窗均值恰为 \(\sum_{j<\infty}L_j\)。因此
\[
 E Q_\infty+E\left|m(\sigma_U)-\sum_{j<\infty}L_j\right|^2
                      = E\operatorname{Var}(Y\mid\sigma_U)\le C\alpha.
                                                                    \tag{10}
\]
更有 \(E Q_\infty^2\le C\alpha^2\) 和 \(E|m-\sum L_j|^4\le C\alpha^2\)。前者用 \(Q_\infty=\operatorname{Var}(Y\mid\omega,\sigma_U)\le E[(Y-m)^2\mid\omega,\sigma_U]\) 再用条件 Jensen，后者直接给 \(Y-m\) 用条件 Jensen。这里的四阶上盖来自终点逐符号次高斯误差。

给定 \(\omega\) 的独立符号展开于是把实际回传整理为
\[
 d_I=2E\sum_{j(A)<\infty} w_A^4
            -3\operatorname{Var}\!\left(\sum_{j<\infty}Q_j\right)
            +O(\alpha).                                              \tag{11}
\]
确实，原完整 FK 式为 \(d_I=2E\sum_A w_A^4-3\operatorname{Var}\sum_Aw_A^2\)，且 \(E(\sum_A w_A^2)^2\le E Y^4\le3\)。用 (10) 的二矩误差删去未命中部分即可。式 (11) 一侧按每枚实际删根**首次得到的原簇**给四次质量，另一侧只付这些簇的方差质量总和的波动。许多站或多枚根遇见同一簇时始终只算一份符号。若能在同一列证明两笔之差有固定正下界，就有严格回传。已知近根定额既不保证第一笔有足够多真实原窗质量，也不给第二笔的波动上盖；式 (7) 说明加性局部键能无法代替这笔比较。[原 FK 磁簇的条件四阶及逐簇读号](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/cluster-magnetic-prediction.md)

## 用一枚事前设计的原格磁根定位整笔幅度涨落

还可以实际选择一份把四个原窗都**线性**读出来的删根几何，站数仍为 \(L^{3/2+o(1)}\)。取宿主内一个固定比例的格立方体，涵盖四窗及支撑余量。将其 \(yz\) 截面铺成 \(m\times m\) 个矩形格胞，每胞独立均匀选一枚横坐标 \(z\)，保留整条 \(x\) 方向的站列。写 \(M=m^2\)，取 \(M Lh\asymp \ell_L\)，其中 \(\ell_L\) 为发散的固定对数幂。对任一原窗 \(Y_i=\sum f_i(x,z)\sigma_{x,z}\) 的原方差单位，\(0\le f_i\le C/(L^3\sqrt h)\)。在胞 \(B\) 内抽中的列上，把原窗系数乘 \(|B|\)，跨所有胞相加，得到正系数读数 \(A_i\)。给定原自旋，\(E_{\rm 选列} A_i=Y_i\)。各胞取列独立，而每条列上的磁和有
\[
 E_I\left[ |B|\sum_x f_i(x,z)\sigma_{x,z}\right]^2
 \le \frac{C}{M^2 L h}.
\]
实际用了沿一根原坐标轴的一维磁核可和 \(\sum_{n\ge0}q(n)<\infty\)，这由 \(p_*=3/2>1\) 给出。将各胞独立抽样误差的方差相加，就有
\[
       E_{\rm 选列}E_I(A_i-Y_i)^2\le C/\ell_L .                     \tag{12}
\]
因而可以在看原自旋以前固定同一组列，使四个窗全满足这份均方误差。对四窗和 \(Y\) 也同时成立。在立方体的一张端面上，沿胞界加一张粗方网，各选中列用至多 \(O(L/m)\) 枚站连到最近网线。全部联络段共用 \(O(mL)\) 站。连通的报告 \(P\) 至多含 \(O(ML)=O(\ell_L/h)=L^{3/2+o(1)}\) 站。如需指定两枚原窗端，可从其正平台中选站并用 \(O(L)\) 站接上。

这是自由盒上**可以实现**的一份完整 \(xy,0\) 电流根报告。取 \(P\) 的生成树，将 \(xy\) 路上的第一色电流置一，其余树键置二，所有其它第一色键及第二色键置零。这份有限图报告有正概率。设计时可以直接固定这份几何，然后恢复原模型并独立发放原自旋号。本段不要求它作为随机原根常见，也不能据此给随机取根的严重损失率下盖。若还要原路线逐份符号一致的热余量，从 \(I-P\) 按原规则继续取根，直至四窗的自由方差均达到 \(\alpha\) 门槛即可。删根定理的逐余图漂移适用于这个起点。选 \(U\supset P\) 不改变 (12)。[可从任一已达余图继续的删根预算](seam-erasure-count.md#每次按已经到达的相互作用取簇)

对四窗和，写 \(A\) 为相应的正线性估计。它的方差趋于一。由正磁源的六矩界，\(A,Y\) 的 \(L^6\) 范数一致有界，故插值给 \(\|A^2-Y^2\|_2=O(\ell_L^{-1/8})\)。将 \(A^2\) 中 \(|u-v|\le r\) 的有序对和记为 \(T_{\rm 近}\)，同点常数可去掉。因各系数非负，GKS 给 \(\operatorname{Var}T_{\rm 近}\le\operatorname{Var} A^2=O(1)\)，且 \(\operatorname{Var}T_{\rm 近}\le\operatorname{Cov}(A^2,T_{\rm 近})\)。式 (4) 及 (8) 中的自由盒近对磁腿下盖给 \(\operatorname{Cov}(Y^2,T_{\rm 近})\le C(r/L)^\eta\operatorname{Var}A\)。只在预定内窗的列站上承载 \(A\)，故对任意 \(1\le r=o(L)\) 均得到
\[
 \operatorname{Var}T_{\rm 近}=o(1),\qquad
 \|(Y^2-1)-(T_{\rm 远}-E T_{\rm 远})\|_2=o(1),
 \qquad T_{\rm 远}=A^2-T_{\rm 近}.                                 \tag{13}
\]
在这个修改模型中，几乎整份磁化幅度涨落由**一枚预选磁根上相距至少 \(r\) 的两站相对符号**承载，权为预定的正数。两站之积在整体换向后保持。甚至 \(r=L/\log\log L\) 也适用。它因此直接把回传账定位到了原物理站，上游近根相遇的距离幂尚不能控制这笔远对费用。

也有不要求 (12) 的定向判据。在任一成功 \(U\) 上预选正线性 \(A=\sum_{u\in U}a_u\sigma_u\)，令 \(\operatorname{Var}A=1,\ q=G_I(Y,A)^2\)。把 \(A^2\) 如上分为近对与远对。记 \(e=\operatorname{Cov}(m^2,T_{\rm 远})\)，它只用终端的相对符号及其真实磁窗均值。在固定内区的权上，
\[
 d_I\ge \tfrac12\left[
     2q-e-C\alpha-C(r/L)^\eta
                           \right]_+^2.                              \tag{14}
\]
事实上 \(K_I(Y,Y,A,A)=2q-\operatorname{Cov}(Y^2,A^2)\le
\sqrt{K_I(Y^4)K_I(A^4)}\le\sqrt{2d_I}\)，第一步用原四槽 Hölder。近对协方差如 (13) 前上盖；远对方差也至多 \(\operatorname{Var}A^2\le2\)。给定 \(\tau\)，\(E(Y^2\mid\tau)=m^2+\operatorname{Var}(Y\mid\tau)\)，最后一项的一致 \(C\alpha\) 上盖支付用 \(m^2\) 替代条件二矩的误差。这给 (14)。因此一个有磁量的方向上，若远对热响应 \(e\) 比 \(2q\) 少定额，就能严格回传。式 (12) 可使 \(q\to1\)；尚未在该几何的实际原符号律上证明所需的固定差额。[原四槽 Hölder](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/first-order-current-diagonal.md#四端接通与原磁源的-hölder-不等式)

实际上可要求各条线的**横向位置**分开。写 \(A=\sum_j A_j\)，其中 \(j\) 指不同线，\(p_j\) 是横截面上的地址。对每一份每胞取一线的样本，均有
\[
              \sup_z G_I(A,\sigma_z)\le C\sqrt h,\qquad
              G_I(A,A_j)\le C/M.                                    \tag{15}
\]
设横胞宽 \(d\asymp L/\sqrt M\)。距 \(z\) 的横投影不超过 \(d\) 的只有 \(O(1)\) 条线，逐线的轴向磁核和至多 \(C\sum_{n\ge0}q(n)\)。更远处按三维格距二幂环求和，在 \(s\ge d\) 的环上至多 \(CMs^3/L^2\) 枚线站，每枚磁核至多 \(q(cs)\)。壳和至多 \(CM\chi_{CL}/L^2\)。实际线站系数至多 \(C/(M L\sqrt h)\)，而 \(MLh\ge1\)，给第一界。第 \(j\) 条线的总系数至多 \(C/(M\sqrt h)\)，得到第二界。

任取横向半径 \(s\le L\)。每条线在该距离内最多遇到 \(C(1+s/d)^2\) 条线，包括自身。四阶逐项非负，而
\(K_I(A_i,A_j,A,A)\le 2G_I(A_i,A)G_I(A_j,A)\)。因此
\[
 \sum_{\substack{j_1,j_2,j_3,j_4:\\
               \min_{a<b}|p_{j_a}-p_{j_b}|_\infty\le s}}
 K_I(A_{j_1},A_{j_2},A_{j_3},A_{j_4})
                     \le C\,[M^{-1}+(s/L)^2].                      \tag{16}
\]
四个不同物理窗的线读数也有同一上盖，使用另外两个窗的磁势即可。在 (12) 的选列上 \(K_I(A^4)-K_I(Y^4)=o(1)\)，这一步使用 \(L^4\) 逼近。于是原负四阶的定额部分若存在，必须落到这枚已设计的实际根上**四条横向互相分离的线**。对于幅度平方，近线对与 \(Y^2\) 的协方差由 (4) 和同一横向计数上盖于 \(C[M^{-1}+(s/L)^2]\)，再用 (13) 的 GKS 方差论证即可只保留横距大于 \(s=o(L)\) 的线对。单线上的所有热涨落都已保留在 \(A_j\) 里；有限条线之间实际微弱的四阶如何在所有四线组上合计成固定量，仍需进一步的三维比较。
