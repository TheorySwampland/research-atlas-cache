# 双臂权下源簇对磁二点有严格可传递的删除代价

## 1　目标与归一

沿用[升温树稿](eyhottree.md)的候选前提，另用[虚角路径 (3)](dypath.md)、t1 [有序外键 (1)][tr]及[单键热差 (1)][res]，并用[正消息电流 (4)–(6)][msg]的计数法。以下为纸面候选。

取 $R\to\infty$，$L\ge R$，磁站 $x,y$ 相距 $\asymp R$，热键 $e=ij$ 距二者均 $\asymp L$。在题定临界格或 $\beta_c-t/T_L$，$0\le t\le B$，$T_L=L^3p_L$，设
$$
      H=p_L^2/p_R,\quad q_R=g_R^2,\qquad
      w_{uv}=D_e G_{uv}=\operatorname{Cov}(A_e,\sigma_u\sigma_v).
$$
先在充分大的有限自由格操作，令 $U$ 的两类权为
$$
     \mu_j(U)=W_U^{jx} G^{U^c}_{iy},\qquad
     \mu_i(U)=W_U^{ix} G^{U^c}_{jy},\qquad
     \mu=\mu_i+\mu_j .                                              \tag{1}
$$
$W$ 用[虚角路径 (3)](dypath.md)的零角值，$G^{U^c}$ 为删去 $U$ 的诱导铁磁图磁二点，标签若被删除则取零。用 $\mu[F]$ 表未归一积分。令 $\Delta_U G_{ab}=G_{ab}-G^{U^c}_{ab}$，只用于互异站点。本文结论为
$$
   \boxed{\qquad
   \mu[1]=w_{xy}\asymp H q_R,\qquad
   \mu\{\Delta_U G_{a_k b_k}\ge c q_R\ \text{对全部 }k\}
                                  \ \ge c w_{xy} .
   \qquad}                                                         \tag{2}
$$
这里 $\{a_k,b_k\}$ 为任意固定有限张表。与 $x,y$ 一起所有点互距 $\asymp R$，到 $e$ 皆 $\asymp L$。常数只依赖表长、所给各倍率和 $B$。实际使用中可对每个 $L,R$ 先将有界个真实格期望以任意所需精度自由耗尽，再使用 (2)，不要求先构造无限簇条件律。

## 2　两腿估计

(2) 第一式的恒等号是[虚角路径 (3)](dypath.md)求一次角导数。先看 $L\asymp R$。上界分别预测 $A_e-E A_e,\sigma_x,\sigma_y$，付 $C p_R g_R^2$。下界把 $x$ 沿不经过 $y$、$e$ 的有限盒链移到离 $e$ 足够小的固定比例 $R$，用 t1 [有序外键 (1)][tr]第一行。移动后由[升温点核 (1)–(2)](eyhot.md)二阶情形得到下盖。盒链最后一段的比例固定虽小，所需常数准许依赖它。

这也给相距 $\asymp L$ 的任意两键 $e,f$ 有
$$
                         D_e E A_f\asymp p_L^2 .                    \tag{3}
$$
在 $f$ 周围取与 $e$ 隔开的固定小比例 $L$ 盒，按刚证的同阶磁对及 t1 [单键热差 (1)][res]即可。当 $L/R$ 很大，取 $f$ 在 $x$ 附近，对包住 $x,y$ 的固定大倍 $R$ 盒再用同一热差和有序外键第二行，得 $w_{xy}/q_R\asymp D_e E A_f/p_R$。这完成 (2) 第一式。同样，$u,v$ 间距 $s\le C R$、均距 $e$ 约 $L$ 时
$$
                w_{uv}\asymp (p_L^2/p_s)q_s                         \tag{4}
$$
对充分大 $s$ 成立。下文只用若干固定比例 $s$。

还要一个统一上盖。若 $e$ 在远处，$L/R$ 超过充分大常数，对包住全部磁点的固定倍 $R$ 盒，t1 [有序外键 (1)][tr]第三行给
$$
                |D_e E F|\le C H\,\|F\|_\infty                     \tag{5}
$$
于严格内区读数。这里用 (2) 第一式确定其 $B_r$。若 $L\asymp R$，$F$ 远离 $e$ 至少固定比例 $R$，直接在 $e$ 的一个小盒上投影中心化热键，得到同一式。故在 (5) 中可以先将磁点或若干小团投到各自互离的壁，再估计上确界，所用规格须不读 $e$。

## 3　用一次近对融合逼出删除

选 $l=\lfloor hR\rfloor$，先取小固定 $h$，再在离 $x$ 约 $l$ 处取相距 $\lambda l$ 的互异站 $a,b$，均在小球内，$\lambda$ 另取小固定。下文常数在选择 $h,\lambda$ 前一致。先证
$$
                      D_e K_4(x,y,a,b)\ge c q_l w_{xy}.             \tag{6}
$$
写 $K_4=-\kappa_4$，展开为
$$
       G_{xa}G_{yb}+G_{xb}G_{ya}
                      -\operatorname{Cov}(\sigma_x\sigma_y,\sigma_a\sigma_b).
$$
前两项求导全非负，且 $G_{xa}w_{yb}\gtrsim q_l w_{xy}$，用 (4) 和局部磁二点下盖。最后一项的导数恰为
$$
         D_e E[\sigma_x\sigma_y(\sigma_a\sigma_b-G_{ab})]
                                     -G_{xy}w_{ab}
$$
其中括号内的中心常数冻结。后一份由 (4) 及滑动幂
$p_l/p_s\lesssim(q_l/q_s)(s/l)^\gamma$ 控制为 $C\lambda^\gamma q_l w_{xy}$。前一份把中心化近对先投到小常数倍 $l$ 的壁付 $C\lambda^\gamma q_l$，因为先分开两点预测到 $\lambda l$ 级壁再作偶传递。$x$ 另付 $C g_l$，乘积奇，传到固定小倍 $R$ 的壁付 $C g_R/g_l$，$y$ 另付 $C g_R$。用 (5) 仍得同一小量。这些预测采用[稀疏改键 (2)][ann]，先取足够小的 $R$ 比例使扰动受控。取 $\lambda$ 小即得 (6)。

由[虚角路径 (3)](dypath.md)对余下的 $y,a,b$ 求三个角导数，$j$ 型贡献精确为
$$
 \sum_U W_U^{jx}\big[
       2G^{U^c}_{iy}\Delta_U G_{ab}
      +2G^{U^c}_{ia}\Delta_U G_{yb}
      +2G^{U^c}_{ib}\Delta_U G_{ya}
      +K_4^{U^c}(i,y,a,b)\big].
$$
另加交换 $i,j$ 的贡献。补图四阶用随机流上界
$K_4^{U^c}(i,y,a,b)\le2G^{U^c}_{ia}G^{U^c}_{yb}$，删点只会减少二点。因此
$$
  D_e K_4(x,y,a,b)
       \le 2\mu[\Delta_U G_{ab}]+C q_R(w_{xa}+w_{xb}).
$$
由 (4)，余项至多 $C(p_R/p_l)q_l w_{xy}$。可先选足够小的 $h$ 再选 $\lambda$，得到
$$
               \mu[\Delta_U G_{ab}]\gtrsim q_l w_{xy}.
$$
因 $0\le\Delta_U G_{ab}\le C_\lambda q_l$，有固定正份额的质量满足 $\Delta_U G_{ab}\ge c q_R$。这时 $a,b$ 距 $x,y,e$ 的比例都已固定。

## 4　删除簇避开预定细管

在距离 $x,y,e$ 至少固定比例 $R$、且仍离 $x$ 至多固定倍 $R$ 的地方取 $Q_s(z)$，$1\le s\le c_0 R$。证明
$$
        \mu\{U\cap Q_s(z)\ne\varnothing\}
           \le C w_{xy}\,(q_R/q_s)(1+\log(R/s)).                    \tag{7}
$$
下面在原图直接重做[正消息电流 (4)–(6)][msg]中的无源簇扣除，以明确远处热键的量级不会损失。

取两份电流，总源为四个不同标签 $i,j,x,y$，第一份带全部源，第二份无源。用两份真空配分归一，只保留 $x$ 同通 $j$ 而 $i,y$ 另同通的记录，以及交换 $i,j$ 的记录。$U$ 为 $x$ 所在分量。逐一固定 $U$ 及其边计数，余图两份电流的源是另外两点及空集。故所得 $U$ 权正是 (1)。具体地，连通 $U$ 内总电流 $n$ 的两色分配数是 $2^{\sum n_f-|U|+1}$，因为各站的模二约束仅少一条独立条件。按 $Z_{\rm Ising}=2^{|V|} Z_{\rm current}$ 换单位正给 $W_U^{jx}$。以下称含任一源的两个分量为指定分量。

先将 $Q_s$ 内沿生成树接为一点 $z_*$，接线图记 $H'$。原图上指定分量都不碰 $Q_s$ 的质量在接线时不增。因为固定它们之后，只剩真空补图配分平方与全图配分平方之比，沿接线边加键由 GKS 不增。记 $w'$ 为接线图的同一总质量。在 $H'$ 上取双真空，$K$ 为 $z_*$ 的完整分量。指定分量都不碰 $z_*$ 的质量恰是
$$
       E_{H'}^{00}
          [\,{\bf1}_{K\cap\{i,j,x,y\}=\varnothing}\,w(H'-K)\,].
                                                                    \tag{8}
$$
固定这份无源分量和所有外出零边，余图仍是上述有源记录，按真空归一即得。接线亦可先取有限强度再趋于无穷，树内分离质量趋零。

需要的扰动估计为：若只在 $Q_u(z)$ 内删站或接线，$s\le u\le c_0R$，其余不改，则
$$
                   |w({\rm 改})-w_{xy}|\le C w_{xy}\,q_R/q_u .     \tag{9}
$$
的确，改动是内区翻号偶的非负密度，删站可保留独立孤点，变化支撑至多多一格。将归一密度先预测到大固定倍 $u$ 的壁，上确界为常数。这里用 t1 [局部去接线][loc]的图样赔率，或[实背景赔率][odds]将内盒、外壁分别收缩，取大固定倍率使盒臂小于 $1/2$，归一即得。再由[稀疏改键 (2)][ann]投到小固定倍 $R$ 的壁，所得密度 $D$ 有 $\|D-1\|_\infty\le C p_R/p_u\le C q_R/q_u$。常数倍径靠近时可减小 $c_0$ 或直接用图样赔率。因 $e,x,y$ 都在壁外，改后协方差精确等于
$$
              D_e E[D\,\sigma_x\sigma_y] - E[D\,\sigma_x\sigma_y]D_e E[D]
$$
其中 $D$ 冻结，$E D=1$。最初未归一密度不读 $e$，条件投影也不读 $e$，故该式是商求导。对 $D-1$ 用 (5)，磁点分别投影付 $C g_R$，得 (9)。若在 $H'$ 删去含 $z_*$ 的 $K$，可在原图直接删其还原集合，故 (9) 同时适用。

双真空下 $K$ 到达半径 $u$ 的概率至多 $C q_u/q_s$，由[正消息电流末段][msg]所用接线双真空界。此处只要盒臂上盖，升温时由 GKS 仍然成立。故在 (8) 中按半径从 $s$ 至 $c_0 R$ 分二进壳，每壳用 (9) 至多损失 $C w_{xy}q_R/q_s$。更远时只用 $w(H'-K)\ge0$。扣回原总质量便得 (7)。

## 5　移动测试点，保留同一份正质量

从 $a,b$ 分别引折线去每一对目标 $a_k,b_k$。每次先动一个点、保持另一点不动，沿线避开静止点以及 $x,y,e$，均保有固定比例的距离。有限组构型在缩放后取子列或紧覆盖，长度、距离及步数可统一。若需要中转点可预先另选。在全部折线外加宽 $\theta R$ 的细管。由 (7) 及 $q_R/q_{\theta R}\lesssim\theta^{2\alpha}$，任一管碰到 $U$ 的总质量至多
$$
                  C\theta^{2\alpha-1}(1+|\log\theta|)w_{xy}.
$$
因 $2\alpha>1$，可使之小于第 3 节末正份额的一半。

对每份保留的 $U$，管内完整。$G-G^{U^c}$ 正是从删图到原图的有序外键差，沿每一步的小盒内外图相同于所需局部规格，所有删去的边都在小盒外。按 t1 [有序外键 (1)][tr]第一行在管中移动一枚磁点，另一点静止，故 $\Delta_U G_{a_k b_k}\gtrsim\Delta_U G_{ab}$。常数可依赖已经固定的管宽，**同一个 $U$** 对全部目标同时成功。由此证得 (2)。

[tr]: ../../20261212-ising-cft-independent/transport.md
[res]: ../../20261212-ising-cft-independent/response.md
[loc]: ../../20261212-ising-cft-independent/local.md
[msg]: ../../20261211-tangent-uniqueness/thermal/message.md
[ann]: ../../20261213-single-source-dynamics/work/annulus.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
