# 任意联合条带的单指数下盖

本页改进[长环稿 (1)–(2)](sector.md)。沿用其上游，特别是[窄角改动 (1)–(2)](aperture.md)、[任意实场赔率 (3)][odds]、[滑动幂 (2)][upper]、[单孔平方和 (2)–(3)](grid.md)和[单孔对偶 (1)](dual.md)。以下不使用不变测度，不要求某条切线有尺度律。

## 结论

设 $G$ 为任一实际切线的非常数真面读数，$\|A^{1/2}G\|_2<\infty$。以 $\mathcal L_{k,\delta}$ 表[角格稿](degree.md)中每项可联合读至多 $k$ 条宽 $\delta$ 开直条带的二次闭线性张成，位置和方向逐项任选。存在固定 $a,C<\infty$ 及 $c_G>0$，使
$$
 \boxed{\qquad
  \operatorname{dist}_{L^2(\pi)}(G,\mathcal L_{k,*})
                 \ \ge\ c_G e^{-C k^a},\qquad
     \mathcal L_{k,*}=\bigcap_{\delta>0}\mathcal L_{k,\delta} .
          \qquad}                                                     \tag{1}
$$
对于所有充分大的 $k$ 还可用一份宽度 $e^{-C' k^a}$，见 (9)。

更具体地，$F$ 为正高度紧支有界实读数，$u_F=E[F\mid\xi]$，$x$ 在固定紧片 $K$ 中。$\alpha>1/2$ 为磁滑动幂下端。对任意固定 $\epsilon>0$，存在 $a,C_\epsilon$ 使对所有 $k\ge1$、$J\in\mathcal L_{k,h}$ 及充分小的 $h$ 有
$$
 \boxed{\quad
  |\langle D_h^x u_F,D_h^x J\rangle|
     \le C_{F,K,\epsilon}\,e^{C_\epsilon k^a}
                        h^{1+\alpha-\epsilon}\|D_h^x J\|_2 .
       \quad}                                                         \tag{2}
$$
关键是让新增的角列花费依赖 $k$ 的常数，已经见过的角列不再逐环花费。这样在估计条件一次矩时可以不固定角格间的立体壁，只固定较窄的平面缝。

## 逐行展开的有限表引理

给定一份共同资料后，变量表有 $n$ 行、$N$ 列，各行相互独立。同一行内允许任意相关。假设每行联合律对该行一份各列乘积律的密度及其倒数均不超过 $C_0\ge1$。令 $J$ 是下述函数的有限和。每项在至多 $k_0$ 列上可读全部行，其余每列至多读 $q$ 行。各项允许不同的选择，也可任意依赖共同资料。

置 $m=N(q+1)$。存在分解 $J=\sum_\ell J_\ell$，每份只读至多 $k_0$ 个整列及至多 $m$ 个额外整行，连同共同资料。分量数及二次范数满足
$$
       \#\{\ell\}\le[2^N(n+1)]^{m},\qquad
         \sum_\ell\|J_\ell\|_2^2\le C_0^{2m}\|J\|_2^2 .              \tag{3}
$$
先在每份共同条件下作，行数、列数及上盖固定后也可对条件积分。分量的索引及其读数范围都由以下有限选择决定，毋须随条件改变。

从第一行到末行依次展开。各路径给每列记一个初值为零的计数，计数到 $q+1$ 后不再增加，称这些列为自由列，其集记为 $U$。处理当前行时，其它行先当参数。$W_\emptyset$ 是当前函数 $W$ 给定本行 $U$ 后的真实条件平均，暂不改其它行。把 $W-W_\emptyset$ 在本行的非自由列上按参考乘积律作平均及补平均投影的正交展开。对每个非空补平均指标集 $R$，取该分量，再减去它给定 $U$ 后的真实条件平均，记为 $W_R$。空指标的参考分量只读 $U$，扣去真实条件平均即消失。因而
$$
   W=W_\emptyset+\sum_{R\ne\emptyset}W_R,\qquad
   \|W_\emptyset\|_2^2+C_0^{-2}\sum_{R\ne\emptyset}\|W_R\|_2^2
                              \le\|W\|_2^2 .
$$
这里将真实范数和参考范数互换各一次，真实条件中心化为收缩。先对当前行作，再对其余行积分。每个 $W_R$ 在当前行只读 $U\cup R$。沿该分支仅给 $R$ 内的列计数加一。

若原来某一项在当前行不读某个非自由列，任何包含该列的 $R$ 在该项上的分量都为零。条件于共同资料时各行独立，前面步骤也不会给后面的行添入新坐标。故到终点，任一项有非零贡献的路径上至多 $k_0$ 列成为自由列。不满足的路径可直接去掉。每次 $R\ne\emptyset$ 都使计数总和增加，故全程至多 $m$ 次非空选择。其余行只读最终自由列。把非空选择所在行与集合 $R$ 按顺序登记，不足 $m$ 项补空白，即得 (3) 的计数。沿树逐层应用上式的带权平方和，末端每份的权至少 $C_0^{-2m}$，得 (3) 的第二式。

## 用长环作行

以下先在原格上，孔心移至原点，取 $r=c_*h$，$c_*$ 固定大，$S$ 固定且小于 $F$ 最低高度的充分小倍。取大二幂 $L$，写
$$
       R_j=L^jr,\qquad n=\lfloor\log(S/r)/\log L\rfloor,
             \qquad 0\le j<n .
$$
$L$ 将只依赖 $\epsilon$ 和模型。按[长环稿的分段](sector.md)，可选固定大二幂 $M$，在各长环上选一份非负函数 $b_j$，只读
$$
              2M R_j<|y|<R_{j+1}/(2M)
$$
内的平面记录，且满足
$$
 \begin{aligned}
    |D_h^0u_F|&\le C_F C_1^n \prod_{j=0}^{n-1} b_j,\qquad
                   0\le b_j\le C_1,\\
    b_j&\asymp b_\xi(R_j,R_{j+1}),\qquad E b_j\le C_1 L^{-1-\alpha}.
 \end{aligned}                                                       \tag{4}
$$
常数 $C_1$ 不依赖 $L,k$。确实按[点标记 (5)][mark]分段，舍去两端的固定倍率后可取仅在所列平面环内读取的振幅，或用所列环内记录并以固定表填满外部再计算整段振幅。后者只付[窄角稿 (2)](aperture.md)的端部比较。$R_n$ 到 $S$ 的末段用有界性。一次矩仍先在切线上用[点标记 (9)][mark]及滑动幂，再对固定 $h,L$ 的有限组长环取原格足够细。

令 $U_0$ 为下列资料。给出所有三维开环 $2R_j<|z|<R_{j+1}/2$ 以外的原格站，并给出平面上除
$$
             W_j=\{M R_j<|y|<R_{j+1}/M\}
$$
各环以外的全部记录。条件于 $U_0$ 时，$W_j$ 内的面记录按 $j$ 独立，来自互隔立体环的条件独立。且
$$
                          E[b_j\mid U_0]\le C_2 L^{-1-\alpha} .     \tag{5}
$$
$C_2$ 不依赖 $L,k$。因为 $b_j$ 所读的核心与外部记录的外侧之间留出了固定外半径倍的余量。按[实场赔率][odds]先与该外侧比较，再在给定外侧后，将内侧记录当小组与核心比较，内侧直径和间距之比仍固定。与[型域次数稿 (3)](form.md)同理，不能拿外半径除以内侧间距作一次估计。

将模 $\pi$ 的方向分成 $N$ 列，宽度 $\theta=\pi/N$。每列与相邻列之间从平面记录中先取宽度为 $\lambda$ 的小角缝，$\lambda<\theta/100$。令 $U$ 为 $U_0$ 及所有角缝的记录。$W_j$ 内余下各列组成表的第 $j$ 行。条件于 $U$ 各行仍独立，单行联合律与本行条件边际积可双向比较，常数满足
$$
                         \log C_0\le C_L N\lambda^{-2}.             \tag{6}
$$
逐列加入时，所加入一列与此前各列相距至少 $c\lambda R_j$。将本列分成 $O_L(\lambda^{-2})$ 个小片，逐片加入，用[赔率 (3)][odds]，已给出的同列片及 $U$ 都是共同背景。每次只花固定常数，证 (6)。

## 少数角列和细缝的联合观测

固定 $0<\epsilon_0<\epsilon/4$。每个 $W_j$ 上，观察全部缝及指定的至多 $4k$ 列，记这些面记录为 $Z_j$。下文取 $N,\lambda$ 使
$$
       \left(E\left[\,|E[b_j\mid U_0,Z_j]|^2\,\middle|\,U_0\right]\right)^{1/2}
                            \le C_3 L^{-1-\alpha+\epsilon_0}        \tag{7}
$$
且 $C_3$ 不依赖 $L,k$。这里是给定 $U_0$ 的二次平均，不要求每种狭长图样下仍保持相同的一次矩。

在这些指定列外侧再留角宽 $\eta_1$ 的缓冲，在每条缝外侧再留角宽 $\eta_2$ 的缓冲，$\theta\ll\eta_1$，$\lambda\ll\eta_2$。把 $b_j$ 中所有这两类区域的记录换成固定值，得 $\widetilde b_j$。由[窄角稿 (2)](aperture.md)，只需
$$
                  C_4(4k\eta_1^{p-1}+N\eta_2^{p-1})
                                   \le \epsilon_0/2 ,
$$
即可保证 $b_j,\widetilde b_j$ 的比值及倒数均不超过 $C_5 L^{\epsilon_0/2}$。$p>1$ 是严格自由壁臂幂。也有 $0\le\widetilde b_j\le C_1$，它本身是一份图样的振幅。指定列的观测与 $\widetilde b_j$ 的变量支撑相隔至少 $c\eta_1 R_j$，各缝则相隔至少 $c\eta_2 R_j$。

在给定 $U_0$ 的条件表中，分小片依次披露 $Z_j$。指定列可分成至多 $C_L k/\theta$ 个直径 $\le C\theta R_j$ 的片，所有缝可分成至多 $C_L N/\lambda$ 个直径 $\le C\lambda R_j$ 的片。每次给出指定列的一片，$\widetilde b_j$ 条件均值的改变量至多 $C(\theta/\eta_1)^\alpha$。确实按[实场赔率 (3)][odds]，其它已披露站均为共同背景，该片与所测全部剩余记录的相对密度误差由[滑动幂 (2)][upper]给上述幂。缝上一片同理付 $C(\lambda/\eta_2)^\alpha$。条件鞅增量的平方可求和，故
$$
 \operatorname{Var}\left(E[\widetilde b_j\mid U_0,Z_j]
                               \,\middle|\, U_0\right)
 \ \le\ C_L\left(k\theta^{2\alpha-1}\eta_1^{-2\alpha}
                       +N\lambda^{2\alpha-1}\eta_2^{-2\alpha}\right).
$$
取值次序为先取 $\eta_1$，再取 $N$，再取 $\eta_2$，最后取 $\lambda$。先使第一类的窄角费用不超过 $\epsilon_0/4$，再使第一类的方差上盖不超过 $L^{-2-2\alpha}/2$。对第二类重复。由于 $p>1$、$2\alpha>1$，可使 $N+\lambda^{-1}\le C_{\epsilon,L} k^{b_0}$，$b_0<\infty$ 固定。可同时要求 $N>8k$。于是先用 (5) 控制 $\widetilde b_j$ 的条件均值，再用上述方差界，乘回 $C_5L^{\epsilon_0/2}$ 得 (7)。大的 $C_L$ 只影响所取角宽，不进入 (7) 的 $C_3$。

## 合并

令 $H_h$ 如[长环稿 (7) 前](sector.md)只按近片律对孔内中心化。孔及近片在 $U_0$ 内。对每项联合读至多 $k$ 条带的任意和 $J$，给定 $U$ 后 $H_hJ$ 也满足有限表引理的要求。确实只需 $k_0=4k$，$q\le Ck(1+|\log\theta|)$，按[同稿 (7) 前](sector.md)给出的偏置直线计数。故取 $W_\ell$ 为 (3) 作用于 $H_hJ$ 时的分量。对每条路径 $\ell$ 记 $\mathcal B_\ell$ 为 $U$ 加该份允许的整列及例外行。由 (4) 和条件于 $U_0$ 的各行独立性，先对 $\mathcal B_\ell$ 取条件平均，再在给定 $U_0$ 时取二次范数。每个非例外行的因子用 (7)，例外行的因子只用常数，得
$$
 \begin{aligned}
 \|E[|D_h^0 u_F|\mid\mathcal B_\ell]\|_2
    &\le C_F C_6^n L^{-(1+\alpha-\epsilon_0)(n-m)_+},\\
 |\langle D_h^0 u_F,D_h^0J\rangle|
    &=|E[(D_h^0u_F)H_hJ]|\\
    &\le C_F C_6^n L^{-(1+\alpha-\epsilon_0)(n-m)_+}
           [2^N(n+1)]^{m/2} C_0^m\,\|D_h^0J\|_2 .                 \tag{8}
 \end{aligned}
$$
这里已用 $H_h$ 的统一二次比较。$C_6$ 是与 $L,k$ 无关的常数。先定 $L$ 充分大使 $C_6\le L^{\epsilon_0}$，再按上节选角宽。由于 $N,q,m,\log C_0$ 均由 $k$ 的固定次幂乘常数上盖，$m\log(n+1)\le \epsilon_0 n\log L+C_{\epsilon,L}m\log(2+m)$，且 $L^n\asymp_{F,L}h^{-1}$，得 (2) 的格上版本。固定 $h,k$ 传到切线和取闭包的次序同[长环稿 (7)](sector.md)，只传最后的单孔配对及范数。

最后选 $0<\epsilon<\alpha-1/2$，$\gamma=\alpha-1/2-\epsilon$。对非常数有限能量 $G$，照[长环稿末段](sector.md)选 $F,K,f$ 检出非零的 $\mathcal E_f(u_F,G)$。若 $e=\|G-J\|_2$，则 (2) 与[单孔平方和 (2)](grid.md)给
$$
  |B_h(u_F,J)|\le C_{F,K,\epsilon}e^{C_\epsilon k^a} h^\gamma
                        (\|A^{1/2}G\|_2+h^{-3/2}e).
$$
余项由[单孔对偶 (1)](dual.md)上盖于 $C_{F,K}h^{-1/2}e$。取固定 $C'$ 充分大，$h_k=e^{-C'k^a}$，使 $C'\gamma>C_\epsilon$，因而 $e^{C_\epsilon k^a}h_k^\gamma$ 趋零。由 $|B_{h_k}(u_F,G)|$ 有固定正下盖，得
$$
                 \operatorname{dist}(G,\mathcal L_{k,h_k})
                      \ge c_G h_k^{3/2}\qquad(k\text{ 充分大}).      \tag{9}
$$
对余下有限个 $k$ 各自令 $h$ 充分小，再缩小 $c_G$ 即证 (1)。上述限制也适用于尺度协变切线，尚未单独消去迹。

[odds]: ../../box/posterior.md
[upper]: ../../rigidity/upper.md
[mark]: ../../../20261211-ising-c4-03-even-channel/mark.md
