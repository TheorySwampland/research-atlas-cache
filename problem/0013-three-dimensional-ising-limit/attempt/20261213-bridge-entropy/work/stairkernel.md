# 阶梯面重抽在梯度空间上的两个核

## 1　目的和输入

[多步稿](stepflow.md)里的 $C_S$ 是同一真实整面上的往返核。下篇[有效速度](stairtime.md)要把它迭代到宏观时间。这里解决固定步数的两个问题。记 $\mu$ 为真面边际，$\nu_\xi=T(\xi,\cdot)$ 为下一整面的条件律。$\eta\sim\mu$，$\xi\mid\eta\sim\nu_\eta$，联合律可交换。$D_i$ 为置正减置负的**半差**，$a_i=\operatorname{Var}_\mu(\eta_i\mid\eta_{\ne i})$，
$$
  \mathscr G=\bigoplus_i L^2(a_i\,d\mu_{\ne i}),\qquad
  L=D^*D .
$$
$L$ 是速率一的平面单站热浴生成元。沿用 [07 梯度稿][spin]、[环境稿][env]和[标定稿][cal]及其输入。只在已知的临界原格上作计算，所有结论为候选。无需假设 C。

对每个确定的 $S$ 构造有界算子 $J_S,N_S$ 作用在 $\mathscr G$ 上，满足
$$
 \boxed{\quad
   I-C_S=D^*J_SD\quad\text{按型},\qquad 0\le J_S\le C I,\qquad
   DC_S=N_SD,\quad\|N_S\|\le C .
 \quad}                                                        \tag{1}
$$
这里 $J_S$ 不指[位移稿](clockplane.md)的预测数值。若 $S$ 周期，则两个算子都将远端有号预测的梯度乘局部环境函数，变为同类向量的强极限，见 (7)。这是将静态位移推进到固定次数重抽需要的性质。由 (1) 可以逐次作用 $N_S$，最后一次用 $J_S$ 读出通量。两种核不可互换。

## 2　带任意钉扎的协方差行

固定 $\xi$，在 $\nu_\xi$ 下给定 $\eta_A$，$i\notin A$。记
$$
  b_i^A(f)=\operatorname{Cov}_{\nu_\xi}(\eta_i,f\mid\eta_A),
  \qquad v_i^A=b_i^A(\eta_i).
$$
$v_i^A\ge c$。以下用[位移稿 (5)](clockplane.md)中的逐图样两端贴壁上盖 $C H_{ij}$，$H_{ij}=(1+|i-j|)^{-2-2\kappa}$，$\kappa>0$。有一组权 $w_{ij}^A(\xi,\eta)$，使
$$
 b_i^A(f)=E_{\nu_\xi}\!\left[
            \sum_j w_{ij}^A(\xi,\eta) D_jf(\eta)\ \middle|\ \eta_A\right],
 \quad |w_{ij}^A|\le C H_{ij},\qquad w_{ij}^A=0\quad(j\in A).       \tag{2}
$$
对每个固定的下标和确定集合可以取连续版本，构造与平移相容。连续性用下述原格事实。给定前层和任意一部分本层，有限个站的条件概率对给定自旋有连续版本。在远处改变图样对一个固定未钉站的影响由去实场单臂控制，钉站看作删点和共同场。有限表逐站揭晓，分母有有限能下盖。此论证同[位移稿第 5 节](clockplane.md)，也适用于给定任意确定无限子集。积分对象若连续，可先一致逼近为柱函数。

证明 (2)。取固定大 $K$，按从 $i$ 出发的距离及打破平局的固定次序，把 $A$ 外离 $i$ 远于 $K$ 的站全部揭晓。第 $k$ 站之前的已读集记作 $A_k$，终集为 $A_\infty$。逐次作全协方差分解，
$$
 b_i^A(f)=E_{\nu_\xi}\!\left[
 b_i^{A_\infty}(f)+
 \sum_k\frac{b_i^{A_k}(\eta_k)}{v_k^{A_k}}\,b_k^{A_k}(f)
                 \ \middle|\ \eta_A\right].                        \tag{3}
$$
最后一项的系数至多 $CH_{ik}$，先对有界柱函数使用鞅收敛。终项只有固定小盒内的自由站，用两份样本的差乘积表示协方差，再逐站改写一份样本为另一份。每个中间表在小盒内的概率至少 $c_K$，故把中间表的半差改成对原表积分只需有界连续权，支撑在 $|j-i|\le K$。展开 (3) 的右端递归项，各已读集嵌套，系数在相应已读集上可测，所以每条路径的权可以直接在同一份 $\eta$ 上相乘。远跳卷积核 $C H_{ik}\mathbf1_{|i-k|>K}$ 行和小于 $1/2$。余项一致趋零。对路径总位移，至少一步长不小于总位移除以步数，和[位移稿 (5)](clockplane.md)相同的卷积求和给 $C_K H_{ij}$。各固定项连续，绝对一致可和，证得 (2)。涉及最初的 $A$ 时权不需再取任意集合的上确界极限。

## 3　能量核及导数核

令
$$
 u_f(\xi,\eta_S)=E_{\nu_\xi}[f\mid\eta_S],\qquad
 C_S f(\eta)=\int u_f(\xi,\eta_S)\,\nu_\eta(d\xi).
$$
由上下分隔，给定 $\xi,\eta_S$ 的预测和只给阶梯面的预测相同。先给 $S$，再按固定字典序揭晓 $S^c$。对 $i\notin S$，$A_i$ 是 $S$ 并上补集中先于 $i$ 的点。以 $b_i^{A_i}(f)/\sqrt{v_i^{A_i}}$ 为第 $i$ 行，置换 (2) 中的 $D_jf$ 为任意边向量 $Y_j$，得到算子 $P_S$，值域带 $\sum_{i\notin S}E_{\mu(d\xi)\nu_\xi(d\eta)}$ 的二次范数。条件 Jensen 及 $H$ 可和给一致有界性。取
$$
                         J_S=P_S^*P_S .
$$
逐站方差分解即得 (1) 的前半。无限次序先在增大的方片内作分解，$S$ 始终已给。对柱函数逐个增量用鞅极限，远端按 (2) 一致可和，故可通过。继而用 [07 梯度稿][spin] 的柱型核延拓。

为写出 $N_S$，取 $\eta^i$ 为将 $\eta_i$ 反号。置 $\ell_i(\xi\mid\eta)=d\nu_{\eta^i}/d\nu_\eta(\xi)$。这是 $\exp(-2\beta_c\eta_i\xi_i)$ 除以其均值，有界且连续。对任何 $q$ 写
$$
  D_i^\eta\int q(\xi)\nu_\eta(d\xi)
    =k_i(\eta)\operatorname{Cov}_{\nu_\eta}(\xi_i,q)
$$
其中只对测度求导。确切地 $k_i=\sinh(2\beta_c)/(2 E_{\nu_\eta}e^{-2\beta_c\eta_i\xi_i})$，由 $\eta_i(1-\ell_i)/2$ 的中心化一次式得到。对 $u_f$ 按 $\xi_k$ 求半差，若 $k\notin S$，同理得
$$
           D_k^\xi u_f=k_k^S(\xi,\eta_S)b_k^S(f),
$$
$k_k^S$ 用给定 $\eta_S$ 的均值代替分母均值，$k\in S$ 时差为零。改写 $C_S f$ 时先单独改变积分测度，然后在新测度中改变固定图样。因此
$$
 \begin{split}
 D_i C_S f(\eta)
   ={}& k_i(\eta)\int\sum_{k\notin S}w_{ik}^{\varnothing}(\eta,\xi)
             k_k^S(\xi,\eta_S)b_k^S(f)\,\nu_\eta(d\xi)\\
   &+\mathbf1_{i\in S}\int \ell_i(\xi\mid\eta)\,
          \frac{b_i^{S\setminus i}(f)}{v_i^{S\setminus i}}\,
                                                      \nu_\eta(d\xi).
 \end{split}                                                        \tag{4}
$$
第二行是两值条件回归的斜率。第一行使用 (2) 时固定 $\eta_S$ 作参数。对柱函数 $f$，$u_f$ 关于 $\xi$ 连续，且上述半差上确界按 $k$ 可和，故可用外部填定的柱函数逼近来用 (2)。

在 (4) 的 $b$ 中再用 (2)，以 $Y$ 代 $Df$。若输出读到 $\eta_i$，作给定 $\eta_{\ne i}$ 的条件平均，得到 $N_S$。在梯度上此平均无作用。$N_S$ 和 $J_S$ 都由下列类型的核求和再作相同的末端平均，
$$
          Y\longmapsto
          E\big[c(\eta,\xi,\zeta)Y_j(\zeta)\mid\eta\big]
                           \quad\text{输出在 }i .                   \tag{5}
$$
这里 $\xi\sim\mu$，给定 $\xi$，先抽 $\eta\sim\nu_\xi$，再在给定 $\eta_A$ 下独立重抽一份 $\zeta$，$A$ 确定。两份边际都恰是 $\nu_\xi$。$c$ 连续，含有界的密度转换因子，例如 $J_S$ 的伴随还要除以 $a_i$。这是因为两份条件平均的内积正是同一钉扎下两份后验之积。对 (4) 两行分别取 $A=S,S\setminus i$。对每个 $i,j$ 所有中间指标的上确界费用之和至多
$C(H_{ij}+\sum_k H_{ik}H_{kj})\le C'H_{ij}$。由两边际相同及有限能，每项的二次范数算子界至多常数乘 $\|c\|_\infty$。故可按行列和去掉远尾。此亦证明 (1) 的后半，先用柱函数再用闭梯度。特别，不要求 $C_S$ 在普通热浴型上收缩。

## 4　加入有限周期

以下取固定有限指数子格，胞群记作 $U$，用 $[i]$ 表位相。$S$ 及后续使用的所有图样都对这份子格周期。在 [07 环境稿 (3)–(6)][env] 中加一份有限位相，记
$$
  \mathscr V=L^2(U\times\widehat\gamma),\qquad
  d\widehat\gamma=a_0\,d(\rho_{2,0})_{\ne0},
$$
$U$ 用均匀概率。$F$ 为上确界至多一、横向投影半宽 $C R$、高至少 $c R$ 的有限读数，$f$ 为它在零面的预测。写
$$
 x_i=D_i f,\quad d_R=R\sum_i E x_i^2,\quad
 (\iota_R V)_i=\sqrt R x_i V([i],\theta_i\eta),
$$
$\theta_i$ 把 $i$ 搬到原点，$V$ 不读标记站。对连续的 $V$，
$$
              \|\iota_R V\|^2=d_R\|V\|_{\mathscr V}^2+o(1).          \tag{6}
$$
这里 $d_R\le C$，有磁点序列使 $d_R\ge c>0$。说明有限位相没有额外假设。未加位相时，环境稿 (3) 的证明给逐站乘子误差，乘任一有界确定权后总误差仍是 $o(1)$。只需 $RE x_i^2$ 在胞群上渐近均分。先用 $Tf$ 代 $f$，按[真面热浴 (4)](kineticwall.md)和预留 $c'R$ 步平滑，有
$R\|D(T-I)f\|^2=O(R^{-2})$。$D_i Tf$ 正是邻层协方差乘 $k_i$，故
$E[(D_i Tf)^2/k_i^2]$ 是[位移稿 (11)](clockplane.md)的 $R_i(F,F)$。该式证明只用最低层距。若 $k_i$ 读取标记站自身，先按给定其它站取 $k_i^{-2}$ 的均值。它是严格正的连续乘子。用环境稿逐站乘子式，任意一个位相上的 $R\sum R_i(F,F)$ 即为同位相上 $R\sum E(D_i Tf)^2$ 乘一个共同正常数再加 $o(1)$。前者按 (11) 在固定倍 $R$ 盒内均分，盒外用 [07 标定稿 (2)][cal] 的可和尾。得到 (6)。

沿用 $\to_*$ 表示可用 $\iota_R V_n$ 逼近，$V_n$ 连续且趋于给定环境向量，误差按先 $\limsup_R$ 再 $n\to\infty$ 取 $\mathscr G$ 范数。存在有界 $\widehat J_S,\widehat N_S$ 使
$$
     \boxed{\quad Y_R\to_* V\ \Longrightarrow\
         J_SY_R\to_*\widehat J_S V,\qquad
         N_SY_R\to_*\widehat N_S V .\quad}                           \tag{7}
$$

证明。按 (5) 的一致可和上盖，只需固定各相对位移和中间指标，且 $V$ 连续。以 $\xi$ 为共同前层，[07 标定稿 (6)、(7)][cal] 及其证明给
$$
  \|x_j(\zeta)-R_{ij}(\xi,\eta,\zeta)x_i(\eta)\|_{L^2\mid\xi}
       \le o(1) H_i(\xi),
 \quad R_{ij}=\frac{Q_{ij}(\xi,\zeta)}{Q_{ii}(\xi,\eta)} .
$$
$H_i$ 为该稿单下标振幅，$R\sum_i E H_i^2\le C$。此处的 $R_{ij}$ 是**梯度比**。上盖只用两条给定 $\xi$ 的边际相同，见该稿 (3)、(5) 至 (7) 的推导。具体地，两个有号归一梯度各自距同一条件均值为小量，两振幅之比则用逐行正负矩。固定偏移时 $R_{ij}$ 可在逐 $\xi$ 一致的任意固定有限次均方意义下由连续函数逼近，取[双后验稿 (3) 证明][metric]的 $R_{ij}^N$ 即可。乘 $x_i$ 的误差再用条件四次范数上盖 $CH_i(\xi)$。

因此 (5) 作用于 $\iota_R V$ 后，可以先把 $\sqrt R x_i(\eta)$ 提出，留下连续的系数近似。确实固定 $N$ 时积分连续性由第 2 节给出，最后省略标记站的平均不改变 $x_i$。平移相容性使这些乘子只读 $[i],\theta_i\eta$。其逼近误差经 $R\sum_i EH_i^2$ 控制，对所有允许的预测一致。取 $d_R$ 有正下盖的测试，(6) 使连续近似在 $\mathscr V$ 中 Cauchy，并把原算子范数上盖传给极限。再取位移截断极限及稠密延拓即得 (7)。同理混合内积收敛，$\widehat J_S$ 非负自伴。

## 5　普通热浴的零空间在加入位相后仍是一维

记 $\mathcal H$ 为 [07 梯度稿 (3)][spin] 的梯度热算子。对固定 $s\ge0$，
$$
 Y_R\to_* V\quad\Longrightarrow\quad
        e^{-s\mathcal H}Y_R\to_* e^{-s\widehat{\mathcal H}_U}V,\qquad
        \ker\widehat{\mathcal H}_U=\mathbb R W .                    \tag{8}
$$
$W$ 是 [07 普通时间稿][ordinary] 的 $\Pi 1$，严格正，与位相无关。为说明扩充，环境稿中的翻号不动位相，跳到另一标记站 $k$ 时将位相 $u$ 换成 $u+[k]$。对固定距离截断用该稿 (4) 即得，跳距尾的算子上盖不变。仅翻号半群的证明对每个位相分别适用，梯度两站差的平方和界也不变。按该稿 (6) 用有界扰动级数，得到上述收敛及非负自伴性。

核的证明也可直接用该稿末节。实核向量的正负部仍在核。非负核向量的零集在每一位相上对有限翻号不变，故按该稿尾平凡性为全或空。若在一个位相全零、另一位相严格正，用非负测试只放在零位相，则翻号部分和恒等项为零，负跳转项严格负，因每个位移 $k\ne0$ 的跳系数严格正，且相应换元保零集。矛盾。故非零非负核向量处处位相几乎必然严格正，核至多一维。位相常量子空间还原原算子，给出 $W$。这一步允许下篇在**每一步用同一个固定周期原点**，不用随机化位相。

[spin]: ../../20261211-ising-c4-07-radial-comparison/shell/spin.md
[env]: ../../20261211-ising-c4-07-radial-comparison/shell/environment.md
[cal]: ../../20261211-ising-c4-07-radial-comparison/shell/calibration.md
[metric]: ../../20261211-ising-c4-07-radial-comparison/shell/metric.md
[ordinary]: ../../20261211-ising-c4-07-radial-comparison/shell/ordinary.md
