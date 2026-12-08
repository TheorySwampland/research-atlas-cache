# 穿源项与经过上磁点的整张格面

取原来的两个磁点 $y,z$，$y$ 在切口 $p_0$ 上方，且 $y_q>z_q$。下述不等式均按正接触方向书写。令 $\beta=\beta_c$，$x=\tanh\beta$，$t_2=\tanh(2\beta)$，$b=1-\operatorname{sech}(4\beta)$。参照[横向转矩公式 (4)](transverse-layer-torque.md)，定义
$$
 c_i=-\frac R{2G(y,z)}\langle (\sigma_{i+q}-\sigma_{i-q})\sigma_z\rangle ,
 \qquad E_i=\{\sigma_{i+t}=\sigma_{i-t}=\sigma_{i+n}=\sigma_{i-n}\},\quad
 h_i=(\sigma_{i+t}+\sigma_{i-t}){\bf1}_{E_i}.
$$
$c_y$ 是已固定的点对接触。令 $F_{\parallel}$ 为原通量 $F(p_0)$ 中显式穿源项及半空间 $i_n>p_0$ 中**全部** $i_q=y_q$ 锚点的合计。对原磁窗内每一对格点，一致有
$$
 2r\gamma F_{\parallel}
 \le r[\cosh(2\beta)-2\sinh(2\beta)]\,\chi^{(2)}_\beta c_y
             +O(R^{-1}) \le \frac{2r}{3}c_y+O(R^{-1}).                 \tag{1}
$$
这里 $\chi^{(2)}_\beta$ 是孤立方格上耦合取三维临界值的零场易感率。点对恢复 Ward 系数用 $2r\gamma$，$\gamma=\sinh(2\beta)/4$，$0<r<1$。因而若原 Ward 匹配成立，则 $i_q\ne y_q$ 的同号事件必须合计承担至少 $(1-2r/3)\mathcal C_R+o(1)$，超过固定正接触的三分之一。更精确地，以原磁权 $f(z/R)g(y/R)G(y,z)/A_R^2$ 对点对求和，记 $\mathcal F_{\rm off}$ 为 $F(p_0)-F_{\parallel}$ 的该平均。未假定 Ward 匹配时已有
$$
  \mathcal D_R+2r\gamma\mathcal F_{\rm off}
       \ge (1-2r/3)\mathcal C_R-O(R^{-1}),
  \qquad \mathcal D_R=\mathcal C_R-rN_1 .
$$
面外读数始终使用 $h_i$ 的原带符号权。整线求和为零的局部算符在去掉源面后会留下边界项。

## 源面上的二维下界

沿穿过 $y$ 的 $q$ 镜折叠，$i$ 限于该镜面。令 $d_i=\sigma_{i+q}-\sigma_{i-q}$，$D=(\sigma-\sigma^\theta)/2$。$d_i=2D_{i+q}$；在 $\sigma_z$ 中只有镜反射奇部分有贡献。由于 $z$ 在负半空间，整体取负号，故 $c_i\ge0$。固定所有镜对属于奇自旋或偶自旋的类型，分别对两类自旋求和。带两个奇标记的类型配置的权包含零场铁磁系统的一枚两点函数，故为非负。给定类型，偶自旋及镜上的自旋服从另一个零场铁磁 Ising 模型，原镜面上所有方格边的耦合仍为 $\beta$。这与[穿源项的折叠](transverse-layer-torque.md)相同，亦可先在对称自由边界盒中实施。

因此原归一化下，源面上一项恰为 $-c_i m_i$，其中 $m_i$ 是上述正磁点对权下偶系统的 $\langle h_i\sigma_y\rangle$ 的平均（此处暂不乘 $b$）。若 $c_i=0$，该项为零。设 $v_1,\ldots,v_4$ 为 $i$ 的四个镜面邻居的自旋值，则
$$
           h_i=\tfrac14\left(\sum_a v_a+\sum_{a<b<c}v_av_bv_c\right).
$$
格里菲斯第二不等式逐单项比较，去掉镜面以外的铁磁耦合给出
$$
  0\le g_2(i-y):=\langle h_i\sigma_y\rangle_{\mathbb Z^2,\beta}
          \le m_i\le 2.                                                \tag{2}
$$
$i=y$ 或 $y$ 为上述一个邻居时仍成立，自旋平方直接约去。等式使用的 $D$ 配置权可随 $i$ 改变，(2) 对每个配置均有效。

## 穿源系数的反向比较

穿源比 $\rho_y$ 是另一正奇标记权下的 $\langle\operatorname{sech}^2(\beta S)\rangle$，$S$ 为 $y$ 的四个镜面邻居之和。$y+q$ 的奇标记保证 $y$ 只有这四条耦合。给定类型，在偶系统的 FK 表示中考察去掉 $y$ 所有入射边后的外边配置。设与四邻相交的 $k$ 个分量分别含 $m_1,\ldots,m_k$ 个邻点，$\sum m_j=4$。条件于这些外边，求和中心边及中心自旋后，
$$
 \rho(m)=\frac{\mathbb E_\eta\operatorname{sech}(\beta\sum_jm_j\eta_j)}
                   {\prod_j\cosh(\beta m_j)},                         \tag{3}
$$
其中 $\eta_j$ 为独立等概率符号。这里外边的边缘分布来自完整系统，已含中心重插的权重。分子分母之比正是把原成簇符号按 $\cosh(\beta\sum_jm_j\eta_j)$ 倾斜后的期望。

两个分量合并只会减小 (3)。在独立符号计算中先区分这两符号相同或相反，两种情况下其带符号总重数的绝对值分别为 $m_u+m_v$ 或 $|m_u-m_v|$。其余符号的加权和记为对称变量 $A$（已乘 $\beta$）。对于绝对值给定为 $B/\beta$ 的一组，条件比值随 $B\ge0$ 下降，因为
$$
 \frac{\operatorname{sech}(A+B)+\operatorname{sech}(A-B)}{2\cosh B}
       =\frac{\cosh A}{\cosh^2 A+\sinh^2 B},
$$
而剩余的分母 $\mathbb E\cosh A$ 固定。原来的 (3) 是同号和异号两种条件比值的凸组合，合并后只留下较小的同号值。

偶系统的完整 FK 边配置随机支配只保留镜面方格的 FK 配置，这是 $q_{\rm FK}=2$ 铁磁随机簇测度的边单调性。先作这一耦合，再在两边同时忽略中心入射边；前者给出的四邻分割更粗。因此每个折叠类型上的穿源比都至多为
$$
                e_2=\langle\operatorname{sech}^2(\beta S)\rangle_{\mathbb Z^2,\beta}.
                                                                            \tag{4}
$$
有限盒比较先给自由边界方格的相应量，再令盒增长。$3\tanh\beta<1$ 保证二维模型处于指数衰减区域。

## 相同二维模型的精确求和

在二维方格上，邻和 $S\in\{0,\pm2,\pm4\}$ 逐值满足
$$
           b h_i=S-(2/t_2)\tanh(\beta S).
$$
乘 $\sigma_y$ 并条件化 $\sigma_i$；仅在 $i=y$ 时多出 $e_2$。整格面求和给
$$
       b\sum_{s\in\mathbb Z^2}g_2(s)=(4-2/t_2)\chi^{(2)}_\beta+(2/t_2)e_2.       \tag{5}
$$
绝对收敛可直接由高温图展开得到。三点乘积配远点时，从远点抽取通往一个近根的自避路，余下的偶数源矩至多一。每步除首步外至多三种选择，故 $g_2(s)$ 按 $|s|$ 指数衰减。

将 (2)、(4) 同时代入
$F_{\parallel}=(2/t_2)\rho_y c_y-b\sum_{i_n>p_0,\,i_q=y_q}c_i m_i$。
在 $|i-y|\le cR$ 上，分母 $G(y,z)\asymp a_R$ 固定，二点函数的混合二阶格差界 $C a_R/R^2$ 给 $|c_i-c_y|\le C|i-y|/R$。取 $c$ 充分小，此盘位于原半空间内。由二维指数尾与 $c_i\ge0$，下界总和可用 $c_y\sum g_2$ 代替，误差 $O(R^{-1})$。实际源面之和也绝对收敛：距源 $l\gg R$ 时，沿 $q$ 从 $z_q$ 的对称位置开始用二阶格差 $C a_l/l^2$ 求 $O(R)$ 次，给 $|\langle d_i\sigma_z\rangle|\le C R/l^3$，而 $m_i\le2$。[固定磁点的格差界](fixed-pair-full-layer.md)

式 (5) 消去 $e_2$，乘回 $2r\gamma$ 得 (1) 中的二维系数。为给出明确分数，使用 Qiu 定理 1.1 已有的临界耦合区间。它给 $213/1000<x<451/2000$，这是对 $e^{2\beta_c}$ 的有理数端点施以 $(s-1)/(s+1)$ 后的向外取整。[Qiu, Theorem 1.1](https://arxiv.org/abs/2611.31872)

在这个区间 $1-4x+x^2>0$。二维高温自避路计数给 $\chi^{(2)}_\beta\le W(x)$。记 $c_n$ 为从固定点出发的方格自避路数。到六步依次为 $1,4,12,36,100,284,780$，可从空路起向四邻延伸、丢弃已访问的顶点逐项复算。六步以后每步用三种选择上盖，于是
$$
 W(x)=\sum_{j=0}^5 c_j x^j+\frac{780x^6}{1-3x}.
$$
$W(x)$ 与无折返总数 $U(x)=(1+x)/(1-3x)$ 的比在 $0<x<1/3$ 上不增：同次系数比 $c_j/(4\cdot3^{j-1})$ 不增，从六步起保持常数，零次系数比取一。增大 $x$ 使由 $U$ 归一化的步数分布向较长步数移动。另外
$$
 \frac{1-4x+x^2}{1-x^2}U(x)=1-\frac{2x^2}{(1-x)(1-3x)}
$$
在目标区间为正并递减。因此只需在 $x_0=213/1000$ 算一次，
$$
 [\cosh(2\beta)-2\sinh(2\beta)]\chi^{(2)}_\beta
 \le\frac{1-4x_0+x_0^2}{1-x_0^2}W(x_0)
 =\frac{28589477559100289036711}{43077723875000000000000}<\frac23 .
$$
只用简单不回头路界 $x\ge1/5$ 及 $U$ 也给出 $3/4$。固定磁窗平均保留误差阶，因为归一化磁对权的总质量有界。这给出面外带符号总和的必要幅度；它与固定接触的精确匹配仍待证明。
