# 真实格层插入和折叠的标定

本页及[原格判据](physical.md)改用真实格点位移，避免[任意插值给出的反例](alias.md)。沿用[原格四系数](lattice.md)、[三份中心化量](third.md)及其候选输入。所有格半径取整数。读数 $F$ 只作用在水平面 $\mathbb Z^2$ 上的离散差表 $\sigma-\tau$，这一节只需它局部、有限、翻号奇且在格正方形群下不变。没有指定差表各个标签之间的延拓。

## 格层操作

令 $e$ 遍历 $\{\pm e_1,\pm e_2\}$，$k\in\mathbb Z$。对自旋记录 $\xi$ 定义
$$
       (\rho_{e,k}^{s}\xi)_x
                    =\xi_{x+s e\mathbf1_{\{x\cdot e\ge k\}}},
                         \qquad s=1,-1 .
$$
正号在两组格层中间插入一层未读的间隔。负号将邻接的两层读成同一层，允许标签重合。$k=-\infty$ 表示整体平移。置
$$
 \begin{aligned}
 H_{e,k}(F)&=\tfrac12\sum_{s=\pm1}s\,[F(\rho_{e,k}^{s}\sigma-\tau)
                                  -F(\sigma-\rho_{e,k}^{s}\tau)],\\
 J_e(F)&=H_{e,-\infty}(F),\\
 B_*(F)&=\tfrac12\sum_e\sum_{k\in\mathbb Z}
                       [H_{e,k}(F)-\mathbf1_{\{k\le0\}}J_e(F)],\\
 b_*(F)&=\ell_\sigma E_\tau B_*(F).
 \end{aligned}                                                      \tag{1}
$$
其余系数 $p(F)=\ell_\sigma E_\tau F(\sigma-\tau)$ 用原有单位。$B_*$ 的和逐表只有有限项，$J_{-e}=-J_e$。在 $b_*$ 中整体平移项的磁荷为零，两层可各自平移。因此 $b_*$ 只比较真实读数的格层插入和折叠。若 $F$ 是递增函数，则 $p\ge0$。若 $F(d)=d_0$，则 $p=1,\ b_*=0$。

$B_*,J_e$ 都是整体翻号奇、交换偶。$J_{e_i}$ 关于第 $i$ 坐标镜为奇。由第二层平移不变，
$$
    E_\tau J_{e_i}(F)
                         =\tfrac12(\tau_{e_i}-\tau_{-e_i})E_\tau F,
       \qquad
    \mathcal D_i^{\rm lat} E_\tau J_{e_i}(F)=p(F) .                 \tag{2}
$$
$\tau_x$ 作用在函数上表示将全部读取位置平移 $x$。第二式由[原格偶极 (4)](lattice.md)，在此**精确**成立。另有
$$
 B_*(\tau_x F)=\tau_x B_*(F)
                          +\sum_{i=1}^2 x_i \tau_x J_{e_i}(F).
                                                                    \tag{3}
$$
这是逐式将 $k$ 换成 $k-x\cdot e$，两个半轴指示的和差为 $x\cdot e$。

## 复合结论

取 $p=p(F)>0$，$V(d)=\Psi(d(f_l):l\le m)$ 为一枚固定的光滑奇柱函数，按格正方形群对称化，窗紧支光滑，$\Psi$ 的各正次偏导有界。按[原格稿 (3)](lattice.md)相同方式选择归一磁场趋向 $U$ 的整数 $R\to\infty$，令
$$
    u_l=\frac1{p c_R R^2}\sum_x f_l(x/R)\tau_x F(D),
                 \qquad F_R=p c_R\,\Psi(u),\qquad D=\sigma-\tau .
$$
有
$$
 \boxed{\qquad
    p(F_R)\longrightarrow p\,p_U(V),\qquad
    b_*(F_R)\longrightarrow b_*(F)d_U(V)+p\,b_U(V).
       \qquad}                                                       \tag{4}
$$
这里 $d_U$ 是连续场的和场标记，虽在格上只用了离散标签的值。特别地，不需要给有限表定义一个场单位导数。

第一式已见[原格稿](lattice.md)。为证第二式，只须证明以下在 $\ell_\sigma E_\tau$ 下的链式公式。令
$$
   \mathcal K_R=\sum_l\Psi_l(u)\frac1{R^2}
       \sum_x f_l(x/R)\left[\tau_x B_*(F)
                         +\sum_{i=1}^2 x_i\tau_x J_{e_i}(F)\right].
$$
则
$$
                     b_*(F_R)=\ell_\sigma E_\tau\mathcal K_R+o(1).
                                                                    \tag{5}
$$
事实上 (5) 一旦成立，$\tau_x B_*(F)$ 是固定交换偶局部函数，其宏观平均取磁首项即给 $b_*(F)d_U(V)$。其余两项直接适用[原格稿 (5)](lattice.md)的证明，那里仅使用 $J_i$ 有固定支撑、镜奇、翻号奇和交换偶。由 (2)，校准系数为 $p$，再在格上分部求和，极限给 $p b_U(V)$。这里 $F$ 只在有限离散表取值，相应 $u$ 的投影和矩界全部照用。

## 一次切口的输入变化

固定 $e,k$，先只移动 $\sigma$ 层，记输入向量增量为
$$
         w_s=u(\rho_{e,k}^s\sigma,\tau)-u(\sigma,\tau).
$$
符号 $s=\pm1$。令 $T$ 在整层作 $\sigma\mapsto \rho_{e,-\infty}^+\sigma$，不动 $\tau$。记
$$
      A(\sigma)=E_\tau F(\sigma-\tau),\qquad
      Z_s=F(\rho_{e,-\infty}^s\sigma-\tau)-F(\sigma-\tau)
                                 -(\tau_{se}A-A).
$$
$Z_s$ 是整体翻号奇的固定局部函数，分别对每一层单独平均都为零。并有 $Z_-\circ T=-Z_+$。置
$$
     v_{s,l}=\frac{1}{p c_R R^2}\sum_{x\cdot e\ge k}
                                 f_l(x/R)\tau_x Z_s .
$$
由[三份中心化量 (1)](third.md)，以下界对 $k$ 一致，
$$
 \begin{aligned}
     &v_-\circ T=-v_+,\qquad \|v_s\|_4\le C a_R,\qquad
             a_R=(R c_R)^{-1},\\
     &\|w_s-v_s\|_4\le C t_R,\qquad
             t_R=R^{-1}+R^{-3/2}c_R^{-1}.                         \tag{6}
 \end{aligned}
$$
核对第二行。在离切口超过 $F$ 固定支撑宽度处，差项只剩半片上 $\tau_x(\tau_{se}A-A)$ 的加权和。分部求和后内区窗权为 $O(1/R)$，按[三份中心化量 (3)](third.md)的面片上盖，给 $O(1/R)$。跳变处留下宽度有界的条，读数是固定局部整体奇函数，长 $O(R)$。同稿 (3) 的条带上盖给 $O(R^{-3/2}/c_R)$。原切口穿过局部支撑的中心也只占同样窄条，其读数可从固定有限组形状中逐站选择，仍翻号奇，故费用相同。若 $k=-\infty$，无条带，第一行仍成立。这种情形的全平移输入增量记为 $w_{\rm all}=u\circ T-u$，分解为 $v_{\rm all}+O_{L^4}(t_R)$。

## 消去二阶项

写 $\mathbb L_R=c_R\ell_\sigma E_\tau$。在相关固定倍 $R$ 的大方片上，它可以用[原格稿](lattice.md)的外壳权 $\mathcal W$ 表示，其上确界一致有界。因此容许付普通绝对一阶矩。对任一有限表局部读数 $Q$ 还恰有
$$
                         \mathbb L_R(Q\circ T)=\mathbb L_R(Q).
$$
这里先用磁荷的平移不变性，不要将具体选出的壳权也当成平移不变。

对每个 $s$ 将 $\Psi(u+w_s)$ 在 $u$ 处展开三次，保留零次和一次。证明在差 $\Psi(u+w_+)-\Psi(u+w_-)$ 中，二次及以上的余项经 $\mathbb L_R$ 后为 $o(1/R)$，误差关于切口一致。首先，因 $\beta<3/4$，
$$
     t_R\lesssim a_R,\qquad
     R a_R^4\longrightarrow0,\qquad
     R a_R t_R\longrightarrow0 .
$$
故四次余项合格。二次、三次项中的 $w_s$ 可换成 $v_s$，所有含一次替换误差的项由 (6) 与 Hölder 支付。每个三次项单独由[三份中心化量 (1)](third.md)为 $o(1/R)$，以 $\psi$ 取 $\Psi$ 的相应三阶导数。

对二次项的任意一对输入槽 $l,m$，令 $\psi=\Psi_{lm}$，有
$$
 \begin{aligned}
  &\mathbb L_R\big[\psi(u)
                  (v_{+,l}v_{+,m}-v_{-,l}v_{-,m})\big]\\
  &\qquad=\mathbb L_R\big[(\psi(u)-\psi(u\circ T))v_{+,l}v_{+,m}\big].
 \end{aligned}                                                     \tag{7}
$$
这是将负向的整个读数作 $T$，使用 (6)。一次展开括号中差，余项至多 $C a_R^4$，因 $u\circ T-u=w_{\rm all}$ 也有 (6) 的四次界。主项把 $w_{\rm all}$ 换为 $v_{\rm all}$ 后，又是三份分别逐层中心化的量。仍按同一第三阶引理得到 $o(1/R)$。这就完成真正需要相减的二次项。$\tau$ 层的正负差同证，改用第二层整体平移不变性，或者交换两层证明相应的 $Z_s$ 估计。$\mathbb L_R$ 仍是一份外壳有界权。

## 收尾

在 (1) 中计算 $B_*(F_R)$，只有 $O(R)$ 枚切口的括号不逐表为零。对每一切口和其中减去的整体平移都采用上述估计。乘 $p c_R$ 及应用 $\ell_\sigma E_\tau$ 后的总余项趋零。零次项相消，一次项保留与所有切口无关的公共乘子 $\Psi_l(u)$。把该项在切口上相加，由 (3) 恰得 $\mathcal K_R$，证 (5) 和 (4)。

(7) 只对两种**相反的真实位移**作差。若只保留插一层而不取折叠，二次项的绝对值估计不够。
