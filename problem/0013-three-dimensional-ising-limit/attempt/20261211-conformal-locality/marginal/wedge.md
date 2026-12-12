# 单轴模连续波在大尺度两楔上的压缩

Lacia。固定题定三维最近邻临界零场自由态的实际磁切线列。采用 07 [楔的真空支撑 (3)–(6)][support]、[共同局域提升][local]、[半圈图][wedge]、02 [有限剖面强连续][operator]、08 [楔剖面代数 (1)–(2)][profile]及各自候选前提。以下假设用到的共同提升与强收敛在换单位所得的实际切线列上也适用。这里只需一根固定轴的推进和抛物线荷。不要求所有 Lorentz 变换都有连续模。

## 一根轴的真空支撑

用 $2du\,dv-dy^2$，$W_+=\{u<0<v\}$，$W_-=-W_+$。原网记 $\mathcal M_i$，真空 $\Omega_i$。在整个 Hilbert 超积中设
$$
   s(\mathcal M(O))=\operatorname{proj}
    \overline{\{[A_i\Omega_i]:A_i\in\mathcal M_i(O),\
                                                \sup_i\|A_i\|<\infty\}} .
$$
在能量紧空间取纵推进 $B_i$ 和二次剖面 $Q_i=H_{i,y^2}$ 的谱上端都紧的闭空间 $\mathcal T_n$，对 $B_i$ 取绝对值。等价地，两群对沿超滤趋零的实参数列均有一致强连续模。则
$$
 \boxed{\begin{gathered}
      s(\mathcal M(W_+))|_{\mathcal T_n}
        =s(\mathcal M(W_-))|_{\mathcal T_n}=P,\\
   P^*=P=P^2\quad\text{于 }\mathcal T_n .
 \end{gathered}}                                                     \tag{1}
$$
在所有同向固定平移的楔及这根轴的任一正曲率截锥或对截锥方向的反射版本上均是同一作用。

确实，按 [07 支撑稿 (3)–(4)][support]，在模连续部分，代数与交换子代数给相同支撑作用。有包含关系的两个区域对同时具有这两种模连续性的向量亦给同一作用。固定平移后的楔模连续性由推进和平移连续性。固定平移下的 $Q_i$ 谱紧性由 [08 抛物线紧性 (4)][tight]。截锥的模连续性由
$$
           e^{icQ_i}e^{itB_i}e^{-icQ_i}
                          =e^{ic(1-e^t)Q_i}e^{itB_i} .
$$
两枚同向平移楔可放入一枚更大的同向楔，故上述支撑作用相同。还需证明保持 $\mathcal T_n$。推进连续性从模群截断直接得到。小平移列下的楔可夹在两枚固定平移楔之间，故由协变及原向量的平移连续性有像的平移连续性。最后对 $c_i\downarrow_\omega0$，令 $\mathcal M_i(C_{c_i})=e^{ic_iQ_i}\mathcal M_i(W_+)e^{-ic_iQ_i}$。它夹在任一固定正曲率截锥与楔之间，故 $[e^{ic_i Q_i}]Pz=Pz$。用酉性亦得负参数。这给出 (1)。

以下令 $z=[z_i]\in P\mathcal T_n$ 为单位向量，取单位代表。由 [07 支撑稿 (6)][support] 的单轴证明，物理空间距离 $\ell$ 沿本轴向外平移后的两侧远楔 $W_{\pm,\ell}$ 都满足
$$
    \lim_{\ell\to\infty}\lim_\omega
        \|\omega_{z_i}-\omega_{\Omega_i}\|_{\mathcal M_i(W_{\pm,\ell})_*}=0 .
                                                                    \tag{2}
$$
例如取对面的固定截锥，在其中以范数一致有界的 $A_i\Omega_i$ 逼近 $z$。对任一自伴收缩 $C_i$，先将 $A_i^* A_i$ 与远楔元分开，费用至多 $C(1+c\ell)^{-1/4}(\sup_i\|A_i\|)^2$。先送 $\ell$ 再撤近似。这里不能将同样结论直接用于两楔的乘积。

## 联合态

任取 $R_i\to_\omega\infty$。在大尺度单位 $(u,v,y)/R_i$ 里设切线趋于 $Y$，物理真空空间记 $\mathcal H_Y$。在两相反楔中分别取紧含菱形局域元的有限和积 $A,B$，$A$ 在左楔，$B$ 在右楔。$A_i,B_i$ 表对应的共同有界提升，留固定宏观支撑余量。定义内积右线性。则存在唯一收缩 $K$ 使
$$
  \boxed{\begin{aligned}
       \lim_\omega\langle z_i,A_i B_i z_i\rangle
                       &=\langle A^*\Omega_Y,K B\Omega_Y\rangle,\\
          K\Omega_Y&=K^*\Omega_Y=\Omega_Y .
  \end{aligned}}                                                     \tag{3}
$$
两槽用任意一致有界的同侧**整楔**列也成立，只须 $A_i^*\Omega_i,B_i\Omega_i$ 在宏观单位有强极限。右侧相应换成两份强极限。尤其 $K$ 保持右楔的真空实空间，$K^*$ 保持左楔的真空实空间。

两边紧支测试的范数由 (2) 及宏观真空腿强收敛确定。例如
$\|A_i^*z_i\|\to_\omega\|A^*\Omega_Y\|$。故两楔各自的真空循环性给出 (3)，取一槽恒等检验真空值。为说明整楔推广，若 $D_i$ 在右楔，范数一致有界且 $\|D_i\Omega_i\|\to_\omega0$，则
$$
                            \|D_i z_i\|\to_\omega0 .
$$
确实在相反楔中取 $C_i$ 一致有界，使 $\lim_\omega\|z_i-C_i\Omega_i\|<\epsilon$。在 $C_i\Omega_i$ 上可对易，代价由 $\sup_i\|C_i\|$ 乘真空腿误差控制，最后撤 $\epsilon$。更一般地，对一列真空腿误差趋零的逼近，此论证要求被比较元的范数一致有界。对任一整楔列有宏观强极限时，可由两楔对偶及共同局域提升直接保证这样的逼近。具体地，若 $\xi=\lim D_i\Omega_i$ 且 $\|D_i\|\le C$，左楔中的局域 $L$ 有
$$
        \|L\xi\|\le C\|L\Omega_Y\|
$$
由 $L_i$ 与 $D_i$ 对易得到。这里 $L_i$ 在强收敛副本上的作用来自局域提升。故 $L\Omega_Y\mapsto L\xi$ 延为左楔交换子中的有界元，即某个 $\widetilde D\in\mathcal M_Y(W_+)$，$\widetilde D\Omega_Y=\xi$。以同一上盖的紧支有限和积强星逼近 $\widetilde D$，逐个提升时可取共同上盖，例如先在一个较大但仍紧含于楔内的菱形中采用局域提升。重取提升余量，或在有限和积上作收缩函数截断，均可保留上盖。因此可以先固定 $\epsilon$，再用这些逼近及 $C_i$ 给出整楔推广。左侧同理。自伴 $A,B$ 时 (3) 左边实，由实空间对偶即得所述实空间保持。

等价地，在宏观真空空间有从两个楔各自伸出的等距 $J_\pm$，在宏观测试真空腿上以 $A_i z_i,B_i z_i$ 给出，像在整个 Hilbert 超积内。则 $K=J_-^*J_+$。这两份像没有被预设为同一个空间。

## 全部横剖面的对易

用 $H_g^Y$ 表宏观实际切线的光线荷。对任意实紧支光滑 $g$，
$$
                   \boxed{\quad [K,H_g^Y]=0 .\quad}                 \tag{4}
$$
此处及下文均指与强连续群对易。因此 $K$ 还与该轴的 $b,G=bY_{\rm ext},Q=H_{y^2}$ 强对易。$Y_{\rm ext}$ 是外横坐标，和切线记号 $Y$ 区别。

先取 $g$ 的支撑离零。记宏观提升 $V_i(t)=e^{itH_{i,R_i g(\cdot/R_i)}}$。因
$$
          |H_{i,R_i g(\cdot/R_i)}|\le C_g Q_i/R_i ,
$$
在 $z_i$ 上对有界 $t$ 一致趋于恒等，先截到 $Q_i$ 紧带即可。对任意给定的两侧紧测试，$|t|<\epsilon(A,B,g)$ 时，$V_i(t)$ 的共轭仍把它们分别放在原来的左右楔。确实两份支撑在宏观单位均有严格的两向坐标余量，剖面位移模至多 $|t|\|g\|_\infty$，由 [08 几何包含及共轭][profile] 将稍内移的楔送入原楔。宏观单位的真空腿收敛到相应的 $e^{it H_g^Y}$ 像，由 [02 有界位置连续][operator] 及纵动量截断，真空处也成立。两槽用 (3) 的整楔版本，得到
$$
    \langle e^{itH_g^Y}A^*\Omega_Y,K e^{itH_g^Y}B\Omega_Y\rangle
                       =\langle A^*\Omega_Y,K B\Omega_Y\rangle .
$$
原点求导。两楔可各自先取平移光滑紧局域元，所得真空腿在 $b$ 图中稠密。确实先在稍小菱形用真空循环性，再用支撑足够小的光向平移平均，固定磨光送普通范数到 $b$ 图，最后撤磨光。$|H_g^Y|\le\|g\|_\infty b$，故两槽也分别是该算子的核，先在任意向量上截纵动量即可。于是 $K$ 保持 $H_g^Y$ 的域并在域上对易，得到群对易。

最后可去掉原点附近的任意小孔。宏观真空表示的有限纵动量带上，$H_{\mathbf1_{|y|\le\delta}}\to0$ 强。这只需把外波在 $Y_{\rm ext}$ 变量先取紧支有界，再用 Fubini 和普通 Lebesgue 点集零测，内部概率允许原子。穷尽纵动量即得所有紧支 $g$。用截断的 $1,y,y^2$ 再作有界相位的强极限，得到其余三项。

**边界。** (3)–(4) 对任一放大倍率都成立，没有给收敛率。$K=1$ 足以消掉这一倍率上的固定宏观联合测试差。这里尚未排除甚至是保持两楔实空间及上述荷的非恒等收缩，也没有把固定测试的等式升级为跨越多环的联合单位球界。对于 (1) 的核，当前整楔逼近不适用。

[support]: ../../20261211-ising-c4-07-radial-comparison/lattice/support.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[operator]: ../../20261211-ising-c4-02-entropy/infinite/operator.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/algebra.md
