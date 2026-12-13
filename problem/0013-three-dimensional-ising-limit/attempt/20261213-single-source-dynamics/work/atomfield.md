# 非零场、任意热偏移符号下的逐点比较

[非零场稿](magnetic.md)在均匀磁剂量正紧区间上证明整场比较。本页在相同的两份模型、设定和候选前提下，将其提升至任意 $k$ 个分离的裸格点。令 $H=v_n/M_R$ 为指数中的真实外场，$0<c\le |v_n|\le A$，$R=s_n$。则任给 $k<\infty$、$D<\infty$、$\lambda>0$，
$$
 \sup_{\substack{x_a\in Q_{DR}\\ |x_a-x_b|_\infty\ge\lambda R\ (a\ne b)}}
   g_R^{-k}\left| E_{J_1,H}\prod_a\sigma_{x_a}
                   -E_{J_2,H}\prod_a\sigma_{x_a}\right|
                         \longrightarrow0 .                        \tag{1}
$$
这包括[二阶相界稿第 5 节](curvature.md)及[面斜键温度窗 (11)](diagonal.md)的两侧近临界比较，取较小固定倍率时依旧如此。整场到点的提升不要求单个模型的极限唯一。为了得到 (1)，下面对每一份模型单独证明点值的有界性与一致 Hölder 界。后一论证允许任意 $|v_n|\le A$，包括零场。零场本身的两模型比较见[裸点 (2)](atomic.md)。

## 1. 给定报告后加入均匀实磁场

固定一份模型，按[磁源传递 (1)](probe.md)的零场实际轨道记 $Q_i$，以下本页不再在受扰模型上标波浪号。保留该轨道每级实际报告核，外场改变后也**不重算**增益、图表或任何参数。写 $Q_i(H)$ 为对应的实际有场条件比，$M_i=M_{s_i}$。只要 $|H|M_j\le u$，$u$ 充分小，则对全部 $0\le i\le j$ 有
$$
 \|Q_i(H)-Q_i\|_\alpha\le C|H|M_i,\qquad
 \|Q_i(H)-Q_i-H[V_i]\|_\alpha\le C(|H|M_i)^2.                    \tag{2}
$$
$V_i$ 为该份模型在零场时，每胞原磁和给定该层字母表后的均值。方括号为密度取平移复制作用的条件比。

为证，记冻结报告核后的条件比映射为 $F_i$，$\mathcal A_i=D F_i(Q_i)$。由 07 [解析映射](../../20261211-ising-c4-07-radial-comparison/flow/map.md)和[密度投影 (5)](../../20261211-ising-c4-07-radial-comparison/spectrum/project.md)的一步论证，
$$
          \mathcal A_i[V]=[B_iV].
$$
$B_i$ 是本份零场模型的细胞求和再给定粗表的投影。这里不对无限体积的无条件期望求导。固定粗表及外细字母，微分有限区内配分比，得到求和密度的两份后验均值差。由[裸点 (9)](atomic.md)所用任意共同钉孔下的后验指数局部性，大支撑先截断，远平移之差可和，传到无限区即得公式。输入若已在小扰动轨道，仍以原临界轨道作隐藏参考，在其共同解析邻域内作同样计算。首层固定，故同样给
$Q_0(H)=Q_0+H[V_0]+O_{s_0}(H^2)$。指定报告后的有限体积实现与[磁源传递](probe.md)相同。

单步 $B_i$ 把指数 $\alpha$ 的标量范数送入严格较强指数。因[解析递推 (4)](../../20261211-ising-c4-07-radial-comparison/flow/analytic.md)中的输出指数高于 $\alpha$，粗覆盖开销可由加大 $b$ 支付。故取 $[B_iV]$ 得同一 $\alpha$ 的条件比范数上界 $C_b\|V\|$。而在标量空间
$$
          \|B_{l-1}\cdots B_i\|\le C(s_l/s_i)^3
$$
由磁源传递 (5) 在原临界轨道的估计、一步差及变常数给出，除以体积比后误差和系数至多 $C_b\sum_{i\le n}\epsilon_i\le C e$。给 $\mathcal B_\alpha$ 输入取该映射稿 (4) 的密度代表，最后一步保留强指数再加方括号，得到
$$
                \|\mathcal A_{l-1}\cdots\mathcal A_i\|
                                         \le C(s_l/s_i)^3 .
$$
对 $V_i$ 则有 $\|[V_i]\|_\alpha\le C M_i$，因首层固定，后续用磁源传递 (7) 给 $V_{i-1}$ 的标量界，最后一次仍用强指数。$[V_i]$ 的线性递推由塔式法则成立。对余项作变常数，用
$$
        \sum_{i<l}(s_l/s_i)^3 M_i^2\le C M_l^2
$$
（$3-2\beta_0>0$）及统一二阶 Taylor 上盖，先取归纳常数再缩小 $u$ 即证 (2)。每一步的后验计算也保证真实外场模型在此区间给出 $Q_i(H)$，不需要有场报告另行建立原格屏蔽。

## 2. 单点及其位置差

写 $Y_i^x(H)=E_{J,H}[\sigma_x\mid D_i]$，$Y_i^x=Y_i^x(0)$，仍在 (2) 的层范围内。对所有输入，不限奇偶，冻结的零场单路投影多步范数至多常数。确实原临界轨道直接按磁源传递 (5) 的粗覆盖证明逐个位置传递，无平移数因子。对本份零场轨道仍用 $\sum\epsilon_i$ 作变常数。故由[裸点 (8)](atomic.md)、(2) 和单步投影 Lipschitz，
$$
       \|Y_i^x(H)-Y_i^x\|\le C g_{s_i}|H|M_i,\qquad
                  \|Y_i^x(H)\|\le C g_{s_i}.                       \tag{3}
$$
具体地，变常数每层的费用至多 $C|H| M_l\|Y_l^x(H)\|$，首层 $O_{s_0}(|H|)$。因 $\sum_{l<i}M_l g_{s_l}\le C M_i g_{s_i}$，由小 $u$ 归纳。

记 $d=1+|x-x'|_\infty$。先在零场，依裸点稿第 4 节，存在 $\eta>0$ 使
$$
       \|Y_j^x-Y_j^{x'}\|\le C g_{s_j}(d/s_j)^\eta,\qquad d\le s_j .
$$
确实对内层 $s_i\asymp\sqrt{ds_j}$，共同根的两读数差在 $g_{s_i}$ 单位至多
$C(d/s_i+(s_i/R)^\rho)$，再由零场单路奇传递上盖 $C g_{s_j}/g_{s_i}$ 送到 $j$。$d$ 与 $s_j$ 可比时直接用单点上盖。

加实场后奇性丧失，可以改用真实条件期望的上确界收缩。对 $w=d/s_j$ 很小取 $s_i\asymp s_j w^\theta$，$0<\theta<1$。由塔式法则、(3) 与零场差上界，
$$
 \frac{\|Y_j^x(H)-Y_j^{x'}(H)\|_\infty}{g_{s_j}}
 \le C\frac{g_{s_i}}{g_{s_j}}\left[(d/s_i)^\eta+|H|M_i\right]
 \le C\big[w^{(1-\theta)\eta-\theta\beta_0}
                               +w^{\theta(3-2\beta_0)}\big].
$$
取 $\theta$ 充分小即得某个正幂。该式仅需上确界，不试图让有场线性传递在奇空间封闭。

## 3. 分离点值的统一模

取 $s_j\le \lambda R/4$ 且 $|H|M_j\le u$。由 (2)，[裸点 (9)–(10)](atomic.md)的逐层后验乘积估计照用，读数范数由 (3) 控制，故
$$
 \left| E_{J,H}\prod_a\sigma_{x_a} -
                      E_{J,H}\prod_a Y_j^{x_a}(H)\right|
                   \le C_k g_{s_j}^k e^{-c\lambda R/s_j}.
$$
取固定足够小比例的 $s_j/R$ 得 $C_{k,A,\lambda}g_R^k$ 上盖。再改一枚点，仍保持间距条件，置 $w=d/R$ 很小，取 $s_j\asymp R w^{\theta'}$。由前节的正幂 $\eta'>0$，乘积差及两次误差在 $g_R^k$ 单位至多
$$
 C_{k,A,\lambda} w^{-\theta'k\beta_0}
           \left[w^{(1-\theta')\eta'}+
                                \exp(-c'\lambda w^{-\theta'})\right].
$$
选择 $\theta'$ 充分小得所需点值模。

最后，若 (1) 失败，抽取归一位置趋向固定互离组的子列。对每处极限位置取支于半径 $\delta$ 球的平滑非负积分一窗。逐点比较与积分平均的归一误差上极限至多 $C\delta^\xi$，$\xi>0$ 为上段的共同幂。两份系统的平均乘积由[非零场稿](magnetic.md)趋同，令 $\delta\downarrow0$ 即矛盾。

