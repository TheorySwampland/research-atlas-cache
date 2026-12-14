# 去掉全部指定热后裔后还须传递什么

## 1　结论

固定题定临界原格。采用[两壳面积](area.md)和[三球壳](quotient.md)的上游，包括旋转、实强核、应力、固定端选择和热秩一等候选。另取[原格差分 (1)][diff]、[格上固定定标 (1)–(2)][unit]、[点插入 (1)][point]、[固定端的严格反射配对][refl]及各自条件。本页为纸面候选。所得额外限制对没有任何固定端的反例也适用。

**独立性。** 记 $\epsilon$ 为标量热插入，$\Theta$ 为应力迹。在**每条非固定实际切线**上，对任何半径的球面，所有有限阶
$$
                \partial^\alpha \epsilon(0),\quad
                \partial^\alpha \Theta(0)
$$
的外预测线性无关。指每份有限子表的 Gram 正定。不要求回归。更强地，在任意一对正距镜像点上，它们的反射 Gram 同样正定。证明见第 2–4 节。困难在于必须排除带分母的关系，例如 $(1-\Delta)\Theta=c\Delta\epsilon$，而单纯比较两端的尺度次数允许它。

**固定有限模板的实验。** 取 $P_i(x)=\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i})/2$、$\bar P=\sum_iP_i/3$，并令
$$
 \begin{aligned}
 F_{ij}(x)&=\sigma_x\sigma_{x+e_i+e_j}
                      -\sigma_{x+e_i}\sigma_{x+e_j},\\
 \bar F_{ij}(x)&=\tfrac14\sum_{u,v=0,1} F_{ij}(x-u e_i-v e_j),\\
 E&=\bar P-\langle\bar P\rangle,\qquad
 A=\sum_i\delta_i^2(P_i-\bar P),\qquad
 C_*=\sum_{i\ne j}\delta_i\delta_j\bar F_{ij} ,
 \end{aligned}
$$
$\delta_i=(\tau_{e_i}-\tau_{-e_i})/2$，$\Delta_{\rm lat}$ 取普通最近邻拉普拉斯。固定任意整数 $m\ge1$，取 $3m$ 个局部量 $V_i$，即上面 $E,A,C_*$ 各自作用 $\Delta_{\rm lat}^j,\ 0\le j<m$。以第三轴平移记
$$
 D_N(i,l)=\langle V_i(0)V_l(Ne_3)\rangle,\qquad
 R_N(i,l)=\frac{D_N(i,l)}{\sqrt{D_N(i,i)D_N(l,l)}} .
$$
$N$ 充分大时分母严格正，$R_N$ 半正定。沿任意 $X_N\to X$，它有极限，且
$$
          \boxed{\quad
          \operatorname{rank}\lim R_N=
            \begin{cases}
              3m,&X\text{ 非固定},\\
              2m,&X\text{ 固定}.
            \end{cases}
             \quad}                                                  \tag{1}
$$
也可删掉全部 $E$ 行列，此时秩分别为 $2m,m$。所以 $\lambda_{\min}(R_N)\to0$ 就给 C，反向也成立。只取 $m=1$、删热时，要证的是两个明确的有限模板在反射范数中的夹角趋于零或 $\pi$。允许在每个 $N$ 任意取最佳线性组合，允许以任意预定有限阶的拉普拉斯热单键差分重新拟合，两者都不会掩盖非固定切线。此处完全不需测出应力的两种格上定标常数。证明见第 5 节。第 7 节还证明，删热且 $m=1$ 时的原格反射行列式在实际切线上的极限，与累计应力迹满足双侧积分比较。

**球壳谱上的代价。** 在原格完整中心化偶、立方不变传递 $T_N$ 上，先在两端正交去掉任意预定有限阶的、对立方群平均过的所有热单键差分。记商上的传递为 $T_N^\perp$。取 $d_j$ 为次数 $j$ 的三元齐次立方不变多项式维数，依重数排出次数表 $n_1,n_2,\ldots$，即
$$
       \sum_{j\ge0} d_j t^j=\frac1{(1-t^2)(1-t^4)(1-t^6)},
       \qquad (n_1,n_2,\ldots)=(0,2,4,4,6,6,6,\ldots).
$$
若 C 失败，则对每个固定 $k\ge1$，
$$
 \boxed{
 \liminf_{M,l\to\infty}
   \left(\prod_{i=0}^{l-1}\|\wedge^k T_{2^i M}^{\perp}\|\right)^{1/l}
                       \ge 2^{-3k-\sum_{j=1}^k n_j}.
 }                                                                    \tag{2}
$$
若将范数换成 Hilbert–Schmidt 范数，不等号严格。商去掉的热差分阶数可以远高于 $n_k$，先固定再取极限。特别是商上前两奇异值乘积的几何平均至少为 $1/256$，前三个至少为 $2^{-15}$。证明见第 6 节。低于门槛即足够选择全律。尚未证明原模型低于门槛。

## 2　可用的局部性和径向微分

以下热单位可选 $K(1)=1$，其中 $K(|x|)=\langle\epsilon(0)\epsilon(x)\rangle$。写 $b(|x|)=\langle\Theta(0)\Theta(x)\rangle$。固定 $1<d_-\le d_+<2$，由[热插入 (1)–(3)][ins]、[滑动幂][input]和[两端乘积][prod]，
$$
        c(s/r)^{d_+}\le \sqrt{K(r)/K(s)}
                            \le C(s/r)^{d_-}\quad (0<s\le r).
                                                                    \tag{3}
$$
按长度 $r$ 换为新单位，场 $\epsilon$ 除以 $\sqrt{K(r)}$，$\Theta$ 乘以 $r^3$。以下记 $\Pi_s V$ 为点插入 $V$ 给定同心半径 $s$ 球外的有界代表，亦在球面上可读。仅用分离配对，不把点当作本身可积的随机变量。由[点插入][point]、[任意阶差分][diff]和热插入，
$$
 \|\Pi_s\partial^\alpha\epsilon\|_\infty
     \le C_\alpha s^{-|\alpha|}\sqrt{K(s)},\qquad
 \|\Pi_s\partial^\alpha\Theta\|_\infty
     \le C_\alpha s^{-|\alpha|-3}.                                  \tag{4}
$$
热式具体可在原格对给定小立方外测试的热预测作差分，在位置移动的整个小邻域用同一个外测试。小立方包含于测试所避开的球。用高一阶差分上盖及有限步长的差商，先传热插入再送差商步长到零，得到同阶导数，按外测试一次绝对矩给一致上盖。对球面用外侧薄壳逼近。外预测在球面上可读也可先对磁平方替身应用球面分隔，再取热插入极限与差商。原格 $N^{|\alpha|}\partial_{\rm lat}^{\alpha} E/z_N$ 给定任一固定相对半径格壳后的预测沿 $X_N\to X$ 强收敛到相应热预测，这里 $z_N$ 取[面积稿 (3)](area.md)的单位。零阶正是[三球稿第 6 节](quotient.md)的热替换加[强预测 (3)][germ]，平移少量后仍然适用。高阶只需对固定物理步长先作有限组合，利用刚才的高一阶一致界撤步长。多指标差分下文可取坐标中心差分的乘积，以保持群作用。

两枚分离点的任意配对可把各点换成互离小球代表。相关核实解析，包含 $\epsilon,\Theta$ 和无迹应力之间的混合项。确实，局部代表在中心移动时取同一局部函数的平移。沿使两球的投影严格分离的方向，用平面反射正性得到正时半群矩阵元，正时区间内解析。可按[分离核稿][ker]取三个线性无关方向和共同小缓冲，或直接用标量、张量的旋转协变，由轴向解析恢复全部分离核。固定分离紧集上有任意阶一致导数上盖，来自 (4) 与分别留缓冲。特别对两标量自配对，沿任意换尺度收敛列逐阶收敛，由热核的连续识别、[迹二点连续性][comp]及再高一阶界。$\Theta$ 的自配对满足 $0\le b(r)\le C r^{-6}$。它在任何非固定切线上不恒零，由[零迹判据][trace]。

## 3　多项式分母的消去

首先证明，无论在不在回归集，非固定场上不可能有一对非全零实多项式 $P,Q$ 使
$$
             P(\Delta)\Theta+Q(\Delta)\epsilon \ \sim\ 0,          \tag{5}
$$
其中 $\sim0$ 表与 $\Theta$ 和 $\epsilon$ 各自在**全部正距**的二点配对皆零。以下线性组合允许反复施加多项式，因为分离点可逐阶微分。

### 短距端

约定零多项式次数为 $-\infty$。设 $p=\deg P,q=\deg Q$。若 $q>p$，把 (5) 在距离 $r$ 的单位中除以 $r^{-2q}\sqrt{K(r)}$。由 (3) 知迹部分的系数至多 $C r^{2q-2p-3+d_-}=o(1)$。乘新单位的热标测试，沿任一 $r\downarrow0$ 的收敛子列，得到极限场热核 $K_0$ 在正距满足 $\Delta^q K_0=0$。这不可能。若 $q=0$，核应恒零。若 $q\ge1$，三维径向公式
$$
           \Delta f(r)=r^{-1}\partial_r^2(r f(r))
$$
使 $rK_0$ 在整个正轴上为多项式，而它在无穷远趋零且在一处为正。

因此 $p\ge q$，并且 $P\ne0$。改除以 $r^{-2p-3}$，热系数至多 $C r^{3-d_++2p-2q}=o(1)$。乘新单位的 $\Theta$ 测试得到 $\Delta^p b_0=0$。同一理由及 $b_0(r)\le C r^{-6}$ 迫 $b_0=0$。这证明原场的**所有短距聚点都固定**。此处还没有假设固定端的谱中缺少某个方向。

### 一个关于更弱奇性的引理

在所有短距聚点都固定的场上，令 $V$ 是 $\epsilon,\Theta$ 及其拉普拉斯幂的有限实线性组合。若
$$
              |\langle V(0)V(x)\rangle|\le C |x|^{-1}
                        \quad(0<|x|\le1),                           \tag{6}
$$
则 $\Pi_s V=0$ 于一切 $s>0$。证明用[固定端严格反射][refl]。记 $v(s)=\|\Pi_s V\|_2\le C s^{-a}$ 于小半径，$a$ 有限，来自 (4)。对任意 $\eta>0$，当 $s$ 充分小时，
$$
                     v(s)\le C_\eta s^{-1/2}+\eta v(s/2).           \tag{7}
$$
否则取 $s_i\downarrow0$，有 $v(s_i)>\eta v(s_i/2)$ 且 $s_i^{1/2} v(s_i)\to\infty$。用 $s_i$ 为长度单位，在半径 $1/2$ 的球上取单位向量 $\Pi_{s_i/2} V/v(s_i/2)$。沿子列极限场固定，单位向量有弱子列，其投至单位球面的像强收敛，由[球壳强核 (1)][strong]。像的极限范数至少 $\eta$。但该向量与关于平面 $x_1=1$ 的镜像的配对至多
$$
                C s_i^{-1} /v(s_i/2)^2=o(1).
$$
这是两枚小球代表配对及 (6)。由相同强核，极限弱向量的镜像配对为零，违反固定端的严格性。因此 (7) 成立。取 $\eta<2^{-a-1}$ 并适当加大 $a$，迭代给出 $v(s)\lesssim s^{-1/2}$。

固定 $R>0$，用[偶混合 (1)][input]传到切线后控制从小球面 $s$ 到球面 $R$ 的传递，有
$$
                v(R)\le C (s/R)^{d_-} v(s)\longrightarrow0 .
$$
这里可以先把两面读数从各自一侧用薄层逼近再用原格比较。这样 (6) 单凭前述短距聚点条件便能排除该组合。该引理对某个仅有有限上盖的单独尺度不作断言。

### 公因子和互素分母

设 $D$ 为 $P,Q$ 的最大公因子，$P=DP_0,Q=DQ_0$，$V=P_0(\Delta)\Theta+Q_0(\Delta)\epsilon$。则 $D(\Delta)\langle V(0)V(x)\rangle=0$ 于正距。乘以 $r$ 后为普通常系数齐次方程，解有界直到 $r=0$，故满足 (6)。由引理 $V\sim0$，可以约掉公因子。

取 $A_0P_0+B_0Q_0=1$，定义 $Z=A_0(\Delta)\epsilon-B_0(\Delta)\Theta$。由互素关系，
$$
         \epsilon\sim P_0(\Delta) Z,\qquad
         \Theta\sim -Q_0(\Delta) Z .
$$
若 $k=\deg P_0\ge1$，则
$$
      P_0(\partial_r^2)^2\big(r\langle Z(0)Z(re_1)\rangle\big)
                                            =r K(r).
$$
右侧至多 $C r^{1-2d_+}$。从 $r=1$ 向零解这个 $4k$ 阶常系数方程，齐次部分有界，非齐次部分由
$$
            C\int_r^1 (s-r)^{4k-1}s^{1-2d_+}\,ds
$$
上盖，因为初值为零的卷积核在零处有 $4k-1$ 阶零。该量一致有界。故 $Z$ 满足 (6)，引理迫 $Z\sim0$，与 $K(1)=1$ 矛盾。最后 $P_0$ 只能是非零常数，而 $p\ge q$ 给 $Q_0$ 也是常数或零。于是 $b(r)=c^2 K(r)$。在长距端 $b(r)\lesssim r^{-6}$ 而 $K(r)\gtrsim r^{-2d_+}$，只能有 $c=0$，与原场非固定矛盾。证毕。

这一论证也排除了单独的 $P(\Delta)\epsilon\sim0$，这项不需要非固定性，最初的 $q>p$ 情形已足够。

## 4　从标量关系到任意笛卡尔导数

取实多项式 $p,q$，变量三个。若
$$
       U=p(\partial)\Theta+q(\partial)\epsilon
$$
在某半径的球面上外预测为零，则其与 $\Theta,\epsilon$ 的配对在远处为零，由解析性在全部正距为零。若在某对镜像点的反射范数为零，同一结论也成立。确实对任意有限组严格落在同一开半空间的点，取各自足够小的局部代表，普通平面反射正性便给插入反射 Gram 的半正性。导数也用相同办法，反射须作用在导数指标上。由 Cauchy，零范数即与另一侧任意点的两种配对皆零，再作解析延拓。此法也适用于与 $T^0$ 作配对。

由旋转不变性，对每个 $g\in O(3)$ 可将两多项式都换成 $p(g\partial),q(g\partial)$。若 $p\ne0$，再对第一点施加 $p(g\partial)$ 后对 $g$ 积分。两个系数的符号均成为 $|\xi|^2$ 的多项式，且 $\int p(g\xi)^2\,dg$ 不恒为零。若只有 $q\ne0$，则改用 $q$。这给出第 3 节所禁止的关系。所以第 1 节的两种独立性都成立。对纯热导数表即使在固定点仍成立。

## 5　两个立方模板的秩

### 原格极限

沿 $X_N\to X$，在正距配对中有
$$
 \begin{aligned}
 z_N^{-1}E&\leadsto\epsilon,\\
 N^5 A&\leadsto -l_D a,\qquad a=\sum_i\partial_i^2 T^0_{ii},\\
 N^5 C_*&\leadsto -l_F c,\qquad c=\sum_{i\ne j}\partial_i\partial_j T^0_{ij}.
 \end{aligned}                                                     \tag{8}
$$
加一幂 $\Delta_{\rm lat}$ 时左边多乘 $N^2$，右边加一幂 $\Delta$。首行及后两行差分前的版本由第 2 节和[固定定标 (1)][unit]。各自可先投影到互离小立方外，故同样覆盖混合配对，也可先用归一磁平方替换热端再令替换误差趋零。无迹模板在半径 $r$ 的外预测二次范数为 $O(r^{-3})$，再留倍径缓冲，按[局部条件估计 (1)][input]给上确界同阶。于是可用[任意阶差分 (1)][diff]，选 $a_r=r^{-3}$。对每一阶先把格差商与小而固定物理步长的差商比较。后者是前者在这段步长内各平移的平均，误差由高一阶界控制。最近邻拉普拉斯也只是二次前差的平移和。各点分别作此比较即得 (8)。

这些分离极限作为 $X$ 的函数连续。事实上沿每条实际列都识别了同一个极限，故可用对角选取。对第 6 节也要用到的 $\Theta$ 与 $\epsilon$ 的混合项，令 $f(|x|)=\langle\Theta(0)\epsilon(x)\rangle$。由应力守恒
$$
          \Delta\Theta=-3\sum_{ij}\partial_i\partial_j T^0_{ij}
                          =-3(a+c)                                  \tag{9}
$$
于全部分离配对，故 $\Delta f$ 已连续依赖 $X$。而 (4) 给出 $f$ 的局部各阶一致界及远端 $|f(r)|\lesssim r^{-3-d_-}$。沿收敛列任意函数子极限与所求者相差径向调和函数，远端界排除常数和 $1/r$。故混合项的每阶导数都连续依赖 $X$。

### 未知定标常数不会使方向消失

记 $h$ 为对称四阶张量 $\sum_i e_i^{\otimes4}$ 减去
$$
   \tfrac15(\delta_{ij}\delta_{kl}
                 +\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})
$$
所得的无迹张量，以 $H=h_{ijkl}\partial_i\partial_j T^0_{kl}$ 记全缩并。则
$$
        a=\tfrac25(a+c)+H,\qquad c=\tfrac35(a+c)-H .
$$
$H$ 对空间旋转平均为零。以下证任一实际切线上，不存在非零一元实多项式 $R$ 使 $R(\Delta)H$ 对 $T^0$ 的所有分离配对恒为零。

若存在，旋转 $h$ 后仍然为零。非零调和四次式的旋转张成全部调和四次式。记 $G(x)=\langle T^0(0)\otimes T^0(x)\rangle$，对第一个无迹二阶指标作用
$$
      M(\xi)U=\operatorname{STF}(\xi\otimes\xi\otimes U),
$$
其中 STF 为对称无迹投影。于是 $R(\Delta)M(\partial)G=0$。对实 $\xi\ne0$，$M(\xi)$ 是单射。若投影为零，则 $(\xi\cdot z)^2 U(z,z)$ 被 $z\cdot z$ 整除，因三元二次式 $z\cdot z$ 不可约且 $U$ 无迹而有 $U=0$。因此 $M^*M$ 为五阶方阵，其行列式是旋转不变量、齐次二十次且严格正于非零实向量上，等于 $c_*(\xi\cdot\xi)^{10}$，$c_*>0$。以伴随矩阵消元即得
$$
                        \Delta^{10} R(\Delta)G=0 .
$$

取 $R$ 的最低非零幂 $j$。将长度单位 $L\to\infty$，令 $G_L(x)=L^6G(Lx)$，方程乘去整体因子后各高幂系数都趋零。任一实际收敛子列的极限 $G'$ 满足 $\Delta^{10+j}G'=0$ 于正距。换元、连续性及[剪切下界 (3)][shear]保证
$$
            |G'(x)|\lesssim |x|^{-6},\qquad G'_{12,12}(e_3)>0 .
$$
但每个分量只含角动量 $\ell\le4$，由两个无迹二阶张量的旋转协变性直接得到。第 $\ell$ 阶角谐的多调和径向解是幂 $r^{\ell+2i},r^{-1-\ell+2i}$ 的线性组合，$0\le i<10+j$。代入球坐标拉普拉斯即得，两个根列无重合。最小幂不低于 $-5$，全部系数由远端界被迫为零，矛盾。

### 反射矩阵

格量皆为立方不变实变量。关于中垂面的格点或键中反射都给 $D_N$ 半正定，只须 $N$ 大到两端支撑分离。用 (8) 的行列正缩放后，极限是单位距离的反射 Gram。固定非零列因子 $l_D,l_F$ 不改变秩。改基即得
$$
      \Delta^j\epsilon,\qquad \Delta^{j+1}\Theta,\qquad
      \Delta^j H,\qquad 0\le j<m .
$$
若某个组合反射范数为零，第 4 节给与 $\epsilon,\Theta,T^0$ 的分离配对全零。先对插入作旋转平均，消去 $H$。于非固定点，余下两列族由第 3 节已独立。于固定点，迹及其导数全为反射零向量，纯热仍独立。再减去平均式，用上一段的结论排除一切剩下的 $H$ 关系。因此恰得 (1) 的秩数。未改基前的每个列向量都含有非零热或非零四阶谐分量，故各自反射范数非零。按对角元归一与取极限可交换。这也证明删热版本。若 $R_N$ 的最小本征值趋零，则所有实际切线固定，按[固定端选择第 1 节](selection.md)得 C。反向由唯一性的固定性立即得到。
## 6　除去全部预定阶数的热差分

固定非负整数 $D_0$。各阶齐次立方不变多项式选一组实基 $p_1,p_2,\ldots$，按次数不降排列。因立方不变量就是三个坐标平方的对称多项式，次数表如第 1 节。用半径 $N$ 的格壳预测
$$
      (N^{n_j}/z_N)\,p_j(\delta)E,\qquad n_j\le D_0,
$$
取其张成空间 $U_N$ 及正交补投影 $Q_N$，在[面积稿第 1 节](area.md)的中心化偶立方扇区内定义
$$
       T_N^\perp=Q_{2N}T_N|_{U_N^\perp}.
$$
因格上恰有 $T_N U_N\subset U_{2N}$，这是商传递，任何多步乘积中间的正交化都不改变最终商像。只固定有限的 $D_0$，没有同时增加阶数与尺度的断言。

在一枚实际切线的半径 $r$ 上，对应热向量和另取的迹向量分别为
$$
    u_j(r)=\frac{r^{n_j}}{\sqrt{K(r)}}\Pi_r p_j(\partial)\epsilon,\qquad
    w_j(r)=r^{3+n_j}\Pi_r p_j(\partial)\Theta .
$$
从 $r$ 到 $2r$ 的传递分别将它们送到新半径同名向量的
$$
       2^{-n_j}\sqrt{K(2r)/K(r)},\qquad 2^{-3-n_j}
$$
倍。记单位球的商传递为 $T^\perp(X)$，$L_k(X)=\|\wedge^k T^\perp(X)\|$。由第 2 节的强收敛、第 4 节的纯热独立性，有限热表 Gram 连续且一致可逆。故商传递具有和原传递一样的强核收敛，由投影的 Gram 逆公式直接得到。尤其 $L_k$ 和相应 Hilbert–Schmidt 范数均连续，格上的量沿任一实际列收敛到它们。取任意多个高于 $D_0$ 阶的 $u_j$，其商像传到下一层仍独立，所以商传递无穷秩。紧性使 $L_k$ 一致离零，且外幂 Hilbert–Schmidt 范数与算子范数的比一致大于一。

### 非固定集

令 $g(X)$ 为 $w_1(1),\ldots,w_k(1)$ 正交去热后的外积范数。第 4 节给 $g(X)>0$ 于非固定点。以 $S=\sigma_{\log 2}$ 记长度换元，有
$$
          L_k(X)\ge
               2^{-3k-\sum_{j\le k}n_j}\frac{g(SX)}{g(X)} .         \tag{10}
$$
在非固定点回归时 $g$ 一致离零。为见此，在两张球心相距四的镜像单位球上取同一表的反射 Gram。它受单球二次 Gram 控制，由普通 Cauchy 即知。前者在该点严格正定，第 5 节和第 2 节给它的连续性。故沿回归列，包含热表及 $k$ 个迹向量的单球 Gram 都有一致正下界。投影后依然有该下界，因扣除热向量相当于对热系数取最小值。这证明所需断言，不需假设 $g$ 自身连续。

### 固定集

若 C 失败，任一固定点由[固定端选择](selection.md)有一个能量 $h$ 的翻号偶、旋转标量初级态 $v$，其中最低热能量 $\lambda_1$ 满足 $1<\lambda_1<h\le3$。使用[径向传递][rad]和[初级谱稿第 2 节][prim]所采用的升降代数，$P_i$ 为平移升算子，$K_i$ 为降算子。以下直接核对 $p_j(P)v$ 在每阶都独立。

否则选最低次数 $n>0$ 的非零齐次式 $p$ 使 $p(P)v=0$，这里允许全部齐次式。用 $K_i v=0$ 和共形交换式逐因子移过 $P$，有
$$
  K_i p(P)v=\big[2(h+n-1)\partial_i p(P)-P_i(\Delta p)(P)\big]v .
$$
具体地从一次式的 $2h\delta_{ij}v$ 开始，在 $P_j p(P)v$ 上增加的交换项为 $2(h+n)\delta_{ij}p(P)v+2(P_j\partial_i-P_i\partial_j)p(P)v$，给出上述归纳式。最小性使方括号内为零多项式，故梯度平行于变量，$p$ 只能是 $|\xi|^{2m}$ 的倍数，$n=2m\ge2$。代回得 $2(h+2m-1)=2m+1$，迫 $h=3/2-m\le1/2$，矛盾。

于是有 $k$ 个独立的立方不变态，能量依次 $h+n_j$。热表能量 $\lambda_1+n_i$，因 $0<h-\lambda_1<2$ 且所有次数均偶，二表正交。固定点传递为 $2^{-D}$，故
$$
         L_k(X)\ge 2^{-kh-\sum_{j\le k} n_j}
                    \ge 2^{-3k-\sum_{j\le k} n_j} .
$$

### 回到原格

任一 $S$ 遍历概率或者集中在固定集上，或者几乎处处非固定。前者用刚才的不等式，后者在回归且 Birkhoff 典型的点乘 (10)，沿回归时刻取平均。两者均给
$$
          \int \log L_k\,d\mu\ge
                    -\big(3k+\sum_{j\le k}n_j\big)\log2 .
$$
任意不变概率也成立。按[面积稿第 4 节](area.md)在任意原格长窗口取经验概率极限，连续性和统一离零准许传对数，得 (2)。Hilbert–Schmidt 的严格版来自此前一致比值下界。

**还缺什么。** 反例须在任意预先去热的商中同时支付整列低能传递，并且在非固定切线上，连点迹的任意阶导数也不能靠有限热差分重建。另一方面，(1) 表明要排除非固定动力学，可以直接寻找两个显式立方模板反射二次型的退化机制。当前的平面正性只给行列式非负，未给出趋于零的上界。立方不变使这两个模板都带有非零的四阶谐分量，旋转平均本身消不掉剩余的标量。这是本页未能完成 C 的具体位置。

## 7　两枚模板的量化公式

删热且 $m=1$ 时令
$$
   d_N=\det R_N
          =1-\frac{\langle A(0)C_*(Ne_3)\rangle^2}
                      {\langle A(0)A(Ne_3)\rangle
                       \langle C_*(0)C_*(Ne_3)\rangle},
       \qquad d(X)=\lim_{X_N\to X}d_N .
$$
事实上有与实际切线无关的常数使
$$
 \begin{aligned}
 d(X)&\asymp\langle\Delta\Theta(0)\,\Delta\Theta(e_3)\rangle_X,\\
 b_X(1)&\asymp\int_0^\infty e^{-5s}(1-e^{-s})^3 d(\sigma_s X)\,ds,\\
 c_0 b_X(1)^2&\le d(X)\le C b_X(1/2).                             \tag{11}
 \end{aligned}
$$
尤其在每个有限对数区间 $I$，
$$
  c_1\int_I b_{\sigma_t X}(1)\,dt-C
      \le\int_I d(\sigma_t X)\,dt
      \le C_1\int_I b_{\sigma_t X}(1)\,dt+C.                        \tag{12}
$$
在任何伸缩不变正测度上两积分无端点误差地可比，允许无穷测度。故用格上无需定标的两枚局部模板，可以直接读到累计迹耗费。这里的积分比较是切线上的，未把原格收敛误差当作在整条半轴上可积。

证明。取单位距离第三轴反射内积。由 (8)–(9)，两模板的未归一极限 Gram 行列式正比于 $H,\Delta\Theta$ 的 Gram 行列式，归一所需对角因子一致离零且有界。绕第三轴的旋转在反射内积下酉。$H$ 在方位频率四处的实投影 $H_4$ 来自把 $h$ 作相同投影，所得张量不为零，因为 $x_1^4+x_2^4$ 含四倍角。第 5 节对 $H$ 所用的反证适用于任一非零四阶无迹张量。因此 $H_4$ 不能有零反射范数，再由分离配对连续性及紧性，它的反射范数一致离零。$H_4$ 与 $\Delta\Theta$ 正交，故行列式介于 $\|H_4\|^2\|\Delta\Theta\|^2$ 与 $\|H\|^2\|\Delta\Theta\|^2$ 之间，得首式。

令 $u(r)=\langle\Delta\Theta(0)\Delta\Theta(re_3)\rangle$。它非负且非增，由反射半群或中点对数凸与远端衰减。又有 $u(r)\lesssim r^{-10}$ 和 $(r b_X(r))^{(4)}=r u(r)$。用 (4) 在无穷远给出的四个零边值积分，得
$$
      r b_X(r)=\tfrac16\int_r^\infty (l-r)^3 l u(l)\,dl .
$$
代入 $r=1,l=e^s$，用 $e^{10s}u(e^s)\asymp d(\sigma_sX)$ 得 (11) 的第二式。上盖积分可用 $\int_1^\infty l^4\min(u(1),C l^{-10})\,dl\lesssim\sqrt{u(1)}$，反向在 $r=1/2$ 留 $3/4\le l\le1$ 即得末行。核的质量为正常数，一阶矩有限，而平移 $I$ 所致积分误差至多 $2|s|\|d\|_\infty$，故得 (12)。不变测度上用 Tonelli 即可。

[diff]: ../../20261213-single-source-dynamics/work/difference.md
[unit]: ../../20261212-ising-trace-ward/unit.md
[point]: ../../20261211-conformal-locality/local/point.md
[refl]: ../../20261211-conformal-locality/escape/height/shell.md
[ins]: ../../20261211-tangent-uniqueness/thermal/insertion.md
[input]: ../../20261212-ising-cft-independent/input.md
[prod]: ../../20261211-tangent-uniqueness/thermal/product.md
[germ]: ../../20261211-ising-c4-05/globe/germ.md
[ker]: ../../20261211-conformal-locality/stress/kernel.md
[comp]: ../../20261211-conformal-locality/trace/compact.md
[trace]: ../../20261211-conformal-locality/stress/trace.md
[strong]: ../../20261211-ising-c4-05/globe/kernel.md
[shear]: ../../20261212-ising-trace-ward/shear.md
[rad]: ../../20261211-conformal-locality/radial/space.md
[prim]: ../../20261213-single-source-dynamics/work/multiplet.md
