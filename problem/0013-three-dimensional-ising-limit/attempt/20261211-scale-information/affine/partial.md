# 一次固定正质量的跨格配准

ising-04，Lacia。目标为[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。采用[条件熵 (1)–(4)](entropy.md)、原 t13s [局部可积误差恢复 (1)](../../20261211-tangent-uniqueness/transport/rigidity.md)、[轴向规范](../../20261211-tangent-uniqueness/rigidity/inverse.md)及[量词换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)的候选输入。只用固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。两次取样的单向参考律用上页的有场辅助模型，不在有场模型上重述 C。

## 有限窗的确切极限

沿用 $A,T,\mathbb P_N,I_N,t_N$。另取一份零场实际样本
$$
                Y_R(x)=\omega_{\lfloor Rx\rfloor}/g_R .
$$
$\omega$ 的完整原格边际固定，允许它任意依赖已经构造的 $\xi,\tau$。$Y_R$ 是希望配准的目标，$\tau$ 的第二层则一开始以 $\mathbb P_N$ 为参考。固定 $0<\theta<1$，例如 $1/10$。在有限组 $L^2(D)$ 正交归一的实光滑紧内窗 $f=(f_1,\ldots,f_m)$ 上，定义
$$
 J_N(f,\varepsilon)=
   \inf\left\{
      I_N(Q_{\xi,\tau})\ \middle|\
      Q_\xi=Q_\omega=\nu,\quad
       Q\big(|T(f)-Y_R(f)|<\varepsilon\big)\ge\theta
       \right\}.                                                   \tag{1}
$$
$\nu$ 是原格无限自由态，向量取 Euclidean 范数。$Q$ 是三份样本的任意联合律，熵只对前两份收取。这个定义不要求 $Q_\tau=\nu$，不要求配准失败的余量与识别目标有关。窗口和容差均先于格极限固定。

设原先的 $(A,Y_R)$ 两个**边际律**分别趋于 $X,Y$。对 $\mu=\operatorname{Law}(X(f)),\ \lambda=\operatorname{Law}(Y(f))$ 置
$$
  C_\theta(\mu,\lambda)=
   \inf_{\substack{\zeta\ge0,\ \|\zeta\|=\theta\\
                 \zeta_1\le\mu,\ \zeta_2\le\lambda}}
           \frac12\int |u-v|^2\,d\zeta(u,v) ,
$$
即两边各取至多原有的质量，只运输总量 $\theta$。则
$$
 \boxed{\quad
   \lim_{\varepsilon\downarrow0}\liminf_N J_N(f,\varepsilon)
   =\lim_{\varepsilon\downarrow0}\limsup_N J_N(f,\varepsilon)
   = C_\theta(\mu,\lambda).
       \quad}                                                      \tag{2}
$$
这里 $s,r$ 沿同一格列可任意变化，$k$ 在固定正紧段内变动。

**下盖。** 取 $\varepsilon_N\downarrow0$、有界代价的近极小列。按[条件熵 (1)](entropy.md)，可取联合极限 $(X,T_*,Y)$，并一并保留配准成功的指标 $B$。极限满足 $\Pr(B=1)\ge\theta$，且在 $\{B=1\}$ 上 $T_*(f)=Y(f)$。故下极限至少为
$$
 \tfrac12 E\|T_*-X\|_2^2
     \ge\tfrac12 E\!\left[\mathbf1_{B=1}|Y(f)-X(f)|^2\right]
     \ge C_\theta(\mu,\lambda).
$$
最后一步若成功量超过 $\theta$ 就对该子概率测度整体缩放。上述论证也给出了 (2) 迭代下极限的不等式，若其失败可取递减容差的对角违例。

**上盖。** 取 $\theta<\theta'<1$。近极小的质量 $\theta'$ 运输加上余下两份边际的任意配对，可表示为 $(X(f),Y(f),B)$，其中 $B$ 标出运输的那部分。按相应条件律补齐 $X,Y$。记
$$
       H=\mathbf1_{B=1}\sum_i(Y(f_i)-X(f_i)) f_i .
$$
则 $E\|H\|_2^2/2$ 为该运输的代价。用[取到代价](entropy.md#取到代价)的构造，在 $A\to X$ 时一并令 $Y_R\to Y$ 依概率，按这两个读数各自补齐原自旋。可用由两个极限场到原格场的两份条件核，给出 $X,Y,B$ 后独立抽取。先将 $H$ 的坐标向量截到大球，只损失少于 $(\theta'-\theta)/2$ 的成功概率。按偏置 $h=(\gamma_1/\gamma_2)H$ 使用原格第二层，再抛去辅助变量。$\xi$ 给定后对不同 $h$ 混合，按熵凸性，代价仍至多为原运输代价加 $o(1)$。由[条件矩 (2)](entropy.md)可知每个固定 $\varepsilon>0$ 时 (1) 终将满足。最后 $\theta'\downarrow\theta$。$C_\theta$ 对质量凸且在 $[0,1]$ 上有限，前者由子运输测度的凸组合，后者用有限二阶矩和乘积律。因此在内点连续，给 (2)。

## 只保留一张粗格与它的整数倍

甚至可固定自然输入宽 $s=1$ 和 $k=1$，此时 $S=N,R=rN$，$r$ 为任意正整数。$a=g_1/g_N$，故
$$
               t_N\asymp N^3g_N^2=\chi_N .
$$
这里 $\chi_N$ 指原 t13s 用的二点尺度，和格盒二点行和一致可比。定义
$$
             J_*=\sup_f\lim_{\varepsilon\downarrow0}
                           \limsup_{N\to\infty}\sup_{r\ge1}
                                     J_N(f,\varepsilon).
$$
上确界只取各自固定的有限正交窗表，任一枚表可有任意多个窗，允许有号。则
$$
            \boxed{\qquad
              \mathrm C\ \Longrightarrow\ J_*=0,\qquad
              \neg\mathrm C\ \Longrightarrow\ J_*=+\infty .
                 \qquad}                                          \tag{3}
$$
特别地，若能在 (1) 中证明对每张固定的表和每个 $\varepsilon>0$，存在 $N_0(f,\varepsilon)$ 使 $N\ge N_0$、任意 $r$ 时，找到一个实际改律，满足配准要求且
$$
                   D(Q_{\xi,\tau}\Vert\mathbb P_N)\le C\chi_N,
                                                                    \tag{4}
$$
其中 $C$ 不依赖表的长度、形状及容差，即足以得完整 C。也可把 $r$ 限制为 $r\ge \Phi(N)$，$\Phi$ 为任意预定有限下界，允许增长得非常快。

## 从所有窗口到同一个耦合

若 C 成立，所有轴向规范的切线同律。对任意固定 $f,\varepsilon$，若出现代价有正下盖的列，抽出两边际收敛的子列。由 (2) 对角运输代价为零，矛盾。

反过来，先说明任意两枚轴向规范的实际切线 $X,Y$ 均能由 $N,rN$ 的两套格表同时实现。沿给出 $X$ 的任一整数列取 $N$，在另一列中选足够大的 $R'$ 使 $R'/N\ge \Phi(N)+N+1$，再将 $R'$ 改成最近的 $N$ 整数倍。相对误差趋零，改变格宽分母时原来的自旋和只在测试窗作微小伸缩，方差范数误差趋零。轴向二点归一比仍趋一，见[轴向规范的紧性](../../20261211-tangent-uniqueness/rigidity/inverse.md)。同样，任何正实伸缩后按轴向规范再归一，仍得到实际切线。

若 $J_*<\infty$，由 (2) 对每一对 $X,Y$ 和任一固定表 $f$ 有 $C_\theta(\mu,\lambda)\le J_*$。取一个实光滑紧内可数族，其线性张成在 $\mathcal D(D)$ 中稠密。去掉线性相关项并作 $L^2$ 正交化，所得序列 $f_i$ 也在 $L^2(D)$ 总张。对前 $m$ 项的部分运输补齐原场，得边际分别为 $X,Y$ 的联合概率律，另带一枚质量 $\theta$ 的指标 $B$，满足
$$
        \tfrac12 E\mathbf1_{B=1}
               \sum_{i=1}^m |X(f_i)-Y(f_i)|^2\le J_*+1 .
$$
固定边际保证联合紧。取一条弱收敛子列，先对任意固定前缀使用非负连续函数的弱下半连续性，再令前缀增长。于是在 $\{B=1\}$ 上有 $X-Y\in L^2(D)$，由平方系数可和及 $\mathcal D(D)$ 稠密即可识别分布。原 t13s [样本复原 (1)](../../20261211-tangent-uniqueness/transport/rigidity.md)同时适用于任意样本依赖的局部可积误差和实际切线的正倍数，故在这个事件上 $X|_D=Y|_D$ 几乎必然。得
$$
       \Pr\{X|_D=Y|_D\}\ge\theta
                              \quad\text{在某一耦合下}.              \tag{5}
$$
不能把各个有限表上单独的好事件取交，因而使用了整张场上的耦合紧性。

## 全空间的放大

若 $X,Y$ 两条轴向规范切线不同，对每个整数 $L\to\infty$ 将两者分别作 $x\mapsto Lx$ 后以轴距一重新归一，套用 (5)。这给原来两场在 $LD$ 上相差某个**确定**正常数 $c_L$ 的耦合事件，概率至少 $\theta$。各个耦合可不同。$c_L$ 及其倒数保持有界。事实上取一个固定光滑局部窗，对应的两个非退化读数无零原子，可用原 t13s [单盒密度](../../20261211-tangent-uniqueness/field/density.md)的立方总磁化，或本组[解析推前 (1)](regular.md)作用于非零紧内光滑线性窗。若 $c_L\to\infty$ 或趋零，一边的有界概率区间与另一边在零点外的有界概率区间经缩放后不能相交，而两个例外概率总和可小于 $\theta$。

补齐全空间边际，抽取 $c_L\to c\in(0,\infty)$ 和联合弱收敛的子列，同时保留质量至少 $\theta$ 的好指标。对可数紧支测试，极限在好指标上满足 $X=cY$ 于整个空间。原场各自平移混合，由[两盒相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)先对局部有界连续柱函数再用稠密性传递。两条不同平移遍历律不能有共同正质量，具体可取任一使期望不同的有界局部读数作大盒平移平均，方差趋零，故在等号事件上不能趋向两个不同常数。得到 $X$ 与 $cY$ 同律。轴距一二点均为一，故 $c=1$，矛盾。于是全部归一切线同律，按[量词换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)给出正实格距、混合矩、非零和任意确定正归一化的非零弱切线只差正常数。

**实际缺口。** (2) 固定窗时的自然上盖仅由该窗上两边际二阶矩支付。随着窗数增长，这个上盖没有理由保持有界。式 (4) 允许任意方法改动第二层，甚至不要求其在微观上逼近目标，只保留一份固定正概率上的有限窗配准。尚未证明 (4) 中的共同常数，故仍无完整 C。
