# 两个不同源的磁响应差有逐站正核分解

`ising-c4-01` · 2026-12-11 · 数学推导，待独立复核。下面只用有限铁磁图，不调用其它切线手稿。动机为 t13w 的[相位式 (1)](../../20261211-scale-rigidity/zero/phase.md)，该式给同一个源上的导数。这里把**两套独立选取**的源放进一个正半定核，用一组矩阵同时处理所有源。

## 定理

取有限图 $V$，无外场，边强度 $J_{ij}=J_{ji}\ge0$，记零场概率为 $p(\sigma)$。固定一点 $o$。设
$$
 M(v)=E e^{i v\cdot\sigma},\qquad
 H(v)=E[\sigma_o\sin(v\cdot\sigma)],\qquad G_{oj}=E[\sigma_o\sigma_j].
$$
存在实对称正半定矩阵 $C_j$，各由非负向量的外积相加得到，行列以 $V\setminus\{j\}$ 上的配置标记。记
$$
 B_j(v,w)=4\sum_{\alpha,\beta} C_j(\alpha,\beta)
                  e^{i(v_{\hat j}\cdot\alpha-w_{\hat j}\cdot\beta)} .
$$
$B_j$ 为两个复向量的整函数。对任意 $v,w$ 有
$$
 \boxed{\quad H(v)M(w)-M(v)H(w)=
            \sum_j \sin(v_j-w_j) B_j(v,w).\quad}                    \tag{1}
$$
在实向量上 $B_j$ 是实对称正半定核。还有
$$
 \begin{aligned}
 B_j(0,0)&=G_{oj},\\
 B_j(v,v)&=M(v)\partial_j H(v)-H(v)\partial_j M(v),\\
 |B_j(v,w)|^2&\le B_j(v,v) B_j(w,w)\le G_{oj}^2
                   \qquad(v,w\text{ 实}).
 \end{aligned}                                                       \tag{2}
$$
在任意复向量表上正半定的是 $B_j(v,\bar w)$。正系数还有一个直接用法，$B_j(-i f,i g)\ge0$ 对所有实 $f,g$ 成立，包括有号场。

## 配置上的分解

设 $s_j=(\sigma_j+\tau_j)/2$。先证明
$$
       s_o p(\sigma)p(\tau)=\sum_{j\in V}
                     s_j C_j(\sigma_{\hat j},\tau_{\hat j}).        \tag{3}
$$
关键是消掉右边第 $j$ 项所乘系数对第 $j$ 站的依赖，同时对余站保持矩阵正性。

用 $L\subset V$ 表已换成积分变量的站，$U=V\setminus L$。在 $L$ 上乘 $\prod_{l\in L}\mathbf 1_{\sigma_l=\tau_l}$，每个 $t_l\in[-1,1]$ 用未归一测度 $(1-t_l^2)^{k_l}dt_l/2$，$k_l$ 为非负整数。置 $z_l=t_l$ 于 $L$，$z_l=s_l$ 于 $U$。权为
$$
 W_L=\exp\left\{
   \sum_{ab\subset U} J_{ab}(\sigma_a\sigma_b+\tau_a\tau_b)
       +\sum_{ab:\,\{a,b\}\cap L\ne\varnothing} 2J_{ab}z_a z_b
                \right\}.                                           \tag{4}
$$
边各计一次。每个待处理项在该权中多一个标记因子 $z_i$，整体乘非负常数。起点为 $L=\varnothing,i=o$，常数为自旋求和定义的零场配分的倒数平方。

若 $i\in U$，写 $B=2\sum_{j\ne i}J_{ij}z_j$，去掉接触 $i$ 的边后余权为 $W'$。逐项恒等式是
$$
 s_i W_L
    =s_i W'\cosh B
       +\mathbf1_{\sigma_i=\tau_i} W'\!
            \int_{-1}^1 e^{t_iB}\,B\,\frac{dt_i}{2}.             \tag{5}
$$
两自旋不等时两端为零，相等时只需 $s_i e^{s_iB}=s_i\cosh B+\sinh B$。首项在 (3) 输出到 $j=i$。对任一固定旧积分变量表及 $\cosh$ 拆出的任一符号，$W'e^{\pm B}$ 在 $U\setminus\{i\}$ 上为同一个非负函数对两份自旋的乘积乘正常数。在 $L$ 上的等号指示为单位矩阵。因此输出矩阵是非负向量外积的正组合。第二项把 $i$ 放入 $L$，新 $k_i=0$，跳到每个邻站 $j$ 的系数为 $2J_{ij}$。

若 $i\in L$，对 $t_i$ 作分部积分，得
$$
 \int_{-1}^1 t_i(1-t_i^2)^{k_i}e^{t_iB}\frac{dt_i}{2}
 =\frac{B}{2(k_i+1)}
        \int_{-1}^1 (1-t_i^2)^{k_i+1}e^{t_iB}\frac{dt_i}{2}.       \tag{6}
$$
此处 $B$ 仍由同一邻站和定义。将 $k_i$ 增一，跳到 $j$ 的系数为 $J_{ij}/(k_i+1)$，分母用旧 $k_i$。其余不动。

一条长 $n$ 的未终止路至多有 $|V|$ 次 (5) 的跳跃。所有 (6) 的分母中整数的乘积为 $\prod_i k_i!$，当 $n>|V|$ 时至少为 $\lfloor(n-|V|)/|V|\rfloor!$。有限图的加权路径总数至多指数增长，所有剩余积分及输出项中去掉路径常数的部分均由仅依赖图的常数上盖。因此余项一致趋零，全部输出绝对收敛。非负秩一矩阵的积分或可数和也可改成有限和，在迹一截面取非负单位向量外积的紧凸包即可。按构造也可直接用积分。由此得到 (3)，同时把 $C_j$ 与同时翻转两配置而得的矩阵取平均，仍保留恒等式与正性。

## 磁源

将 (3) 乘 $e^{i(v\cdot\sigma-w\cdot\tau)}$ 求和。左边为 $i(H(v)M(w)-M(v)H(w))/2$。右边第 $j$ 项对该站求和给 $2i\sin(v_j-w_j)$，得到 (1)。同步翻号保证实源上的核为实，矩阵正半定给 Gram 性。令两源相同之前先微分一次给 (2) 的第二式。零源给第一式，非负系数给对角上盖，Cauchy–Schwarz 给余项。

## 有理形式

写 $a_j=\tan v_j$。定义
$$
 P(a)=E\prod_j(1+i a_j\sigma_j),\qquad
 N(a)=-iE\sigma_o\prod_j(1+i a_j\sigma_j).
$$
则 (1) 是多项式恒等式
$$
 N(a)P(b)-P(a)N(b)=\sum_j(a_j-b_j)
       4\sum_{\alpha,\beta}C_j(\alpha,\beta)
         \prod_{k\ne j}(1+i a_k\alpha_k)(1-i b_k\beta_k).         \tag{7}
$$
分式 $N/P$ 除去分母后由此有逐站的 Pick–Agler 分解，正核指把第二自变量取共轭后的核。这里由 (3) 直接给出分解，不用从无零性推出分解。多变量背景术语可参见 [Knese 的 Agler 分母论文](https://arxiv.org/abs/1008.4560)。有限图的 (3) 还可用于任意两张外场表或对根取非负加权和。

下游见[切线上的积分分解](limit.md)。相同源上的非负 Rayleigh 导数单独并未提供 (1) 的两源恒等式。

## 两份配置的全部矩

当 $G_{oj}>0$，令 $\pi_j(\alpha,\beta)=4C_j(\alpha,\beta)/G_{oj}$，$A,B$ 表两份配置，并人为置 $A_j=B_j=0$。下文配置 $B$ 与式 (1) 中的整函数按自变量区分。$E_j$ 表在 $\pi_j$ 下取期望。

* 两份配置可写为给定同一随机资料后条件独立同律。这是非负外积表示，在各向量的一范数平方上分配概率即可。
* 任意自旋单项式有 $E_j[A_I B_L]\ge0$，两侧槽可重合。事实上按 (5) 输出时，先保留积分变量和 $\cosh$ 拆出的公平符号。可见的两份自旋、积分变量和该符号之间只有非负二体作用，单站基准全为对称测度。对每条边按幂级数展开即得。等号矩阵对应的已积站另在两层共用独立公平符号，仍有同样性质。
* 对每个偶数大小的互异站集 $I$ 和任意 $k$，
$$
 G_{ok}\left(E\sigma_I-E_k A_I\right)=
         \sum_{i\in I\setminus\{k\}}G_{oi}\,
                           E_i[A_{I\setminus\{i\}} B_k]\ge0.       \tag{8}
$$
当某个 $G_{oi}$ 为零，对应项直接作零处理。此式由 (7) 取 $a_I b_k$ 系数，约去公共符号即得。若 $k\in I$，左边第二项为零，因该站设为零。奇数阶的单层矩由翻号为零，重复站可先消去平方，若在删去的站重复仍取零。因此任意阶单层矩都由原图对应矩上盖。另由 $b=0$ 时的 (7)，奇数大小的互异站集 $I$ 满足
$$
          E[\sigma_o\sigma_I]=
                \sum_{i\in I}G_{oi} E_i A_{I\setminus\{i\}}.        \tag{9}
$$
(8) 尤其给出所有实向量 $h$ 的界
$$
        E_j e^{h\cdot A}\le E e^{|h|\cdot\sigma}
           \le \exp\left(\tfrac12\sum_{x,y}|h_x|G_{xy}|h_y|\right).\tag{10}
$$
绝对值逐项取，最后一步用零场 Wick 界。分解可不唯一，不要求沿原格得到唯一的一组 $\pi_j$。
