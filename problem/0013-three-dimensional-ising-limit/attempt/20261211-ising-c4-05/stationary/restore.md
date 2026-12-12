# 临界磁荷在细盒重铺后的端点复原

**ising-05，Lacia，条件证明。** 使用本端[任意壁 (1)、(10)](../zero/wall.md)、[壁距传递 (1)–(2)](../zero/limit.md)、01 端[确定树 (1)–(10)](../../20261211-c4-01-dilation-order/rank/forest.md)、[去局部配分 (4)–(5)](../../20261211-c4-01-dilation-order/rank/removal.md)、[一层局部余量的单场部分](../../20261211-c4-01-dilation-order/walk/boundary.md#强源保留在本盒内)及[固定测度 (1)–(2)](../../20261211-c4-01-dilation-order/walk/charge.md)的原格输入。本稿容许原窗本身在任意细尺度接近首根。以真实局部磁荷作输入，附加条件只读细格极限的三点和。它比[一般摊平](../zero/carleson.md)要求多，结论可在端点同时复原所有子窗的磁荷。

## 试验和结果

$X_i\to X$ 是题定三维模型的实际无壁磁切线，允许正倍数，轴向二点平方根 $g_i(1)=1$，在固定正尺度上 $g_i\to g$。用 $F_i,J_i$ 表 $X_i$ 的首枚正根倒数及磁荷商，$DJ_i(0)[u]=\int u$。取同一固定立方的中心半盒中有界非负体窗 $v_i$，各窗的密度上界可无共同上盖，假设
$$
             F_i(v_i)<1,\qquad \sup_i J_i(v_i)<\infty .
                                                                    \tag{1}
$$
按下一节取一棵矩形树及共同子列。$C$ 的最长边记 $r_C$，记 $g_C=g(r_C)$。$D\preceq C$ 表示 $D$ 是 $C$ 或其后代。令
$$
                q_C=\lim_i J_i(v_i\mathbf1_C),\qquad b_C=g_C q_C .
$$
以下条件只须在某个固定代及更深各代成立。存在充分小的模型常数 $\epsilon>0$，要求
$$
     \boxed{\quad
       \sum_{D\preceq C}g_D^2 q_D^3\le\epsilon^2 q_C .
     \quad}                                                        \tag{2}
$$
这是对非可加的 $q_C$ 本身的条件。允许在深处仍有 $b_D$ 接近 $\epsilon$。若沿每一条链从某代起的 $\sum b_D^2$ 统一足够小，则已有 (2)，由 $q_C\ge\sum_{D\ {\rm 儿子}} q_D$ 或下一节的测度支配直接得到。无须对每一原窗一直到它自己的最细尺度施加 (2)。

令 $\mathcal D_k$ 是首次 $r_D\le 2^{-k}$ 的全体节点。对各 $D$ 在中心小立方放一枚固定形状的光滑概率密度 $\varphi_D$，边长为 $\rho r_D$，$0<\rho\le1/10$ 预取充分小，形状全程不变。对 $0\le u\le v_i$ 写
$$
                P_{i,k}(u)=\sum_{D\in\mathcal D_k}
                                  J_i(u\mathbf1_D)\,\varphi_D .
$$
则
$$
 \boxed{\begin{aligned}
      &\limsup_{k\to\infty}\limsup_{i\to\infty}
                              F_i(P_{i,k}(v_i))<1,\\
      &\lim_{k\to\infty}\limsup_{i\to\infty}
         \sup_{0\le u\le v_i}|J_i(P_{i,k}(u))-J_i(u)|=0 .
 \end{aligned}}                                                     \tag{3}
$$
第二行只在第一行保证的范围内读。设另给一列 $u_i\le v_i$，沿子列取各固定 $C$ 上 $p_C=\lim_i J_i(u_i\mathbf1_C)$。有一份非负测度 $\nu_u$ 满足
$$
     \nu_u(C)=\lim_{k\to\infty}\sum_{D\in\mathcal D_k,\ D\preceq C}p_D ,
          \qquad 0\le\nu_u\le\nu_v .
$$
用[固定测度](../../20261211-c4-01-dilation-order/walk/charge.md)的磨光定义，则
$$
      \boxed{\quad F_X(\nu_v)<1,\qquad
              \lim_i J_i(u_i)=J_X(\nu_u) .\quad}                   \tag{4}
$$
$u_i$ 可以是原窗本身、任意取决于 $i$ 的子窗，或从一组正窗的共同参数路径中选出的一枚。条件 (1) 没有要求 $F_i(v_i)$ 统一离一有正距。若只有 $F_i(v_i)<1$，则 (2) 本身没有规定根盒的磁荷有有限极限。

## 在选一次切面时保留上游磁荷

用 01 端[矩形树](../../20261211-c4-01-dilation-order/rank/forest.md#确定的几何)的最长边中间三分之一切法，固定 $0<a<1-\beta$，$\beta<1$ 为滑动上幂。对每一已得节点，定义正测度
$$
   \mu_{i,C}(E)=\int_0^1
          DJ_i(t v_i\mathbf1_C)[v_i\mathbf1_{E\cap C}]\,dt .
$$
它的总质量为 $J_i(v_i\mathbf1_C)$。混合系数非负给
$\mu_{i,D}\le\mu_{i,C}|_D$ 于 $D\preceq C$，换成任意子窗后亦受原窗同盒的测度支配。取子列使各已得节点上 $\mu_{i,C}\Rightarrow\mu_C$。以下各壁对根测度都为零，故有
$$
        \mu_C(C)=q_C,\qquad \mu_D\le\mu_C|_D.
$$
用 $d_C(x)$ 表到盒壁的最大范数距离，定义
$$
              H_C=\int_C g(d_C(x))(r_C/d_C(x))^a\,d\mu_C(x).
$$
选择新切面 $S_C$ 时要求
$$
 \begin{aligned}
     \int_C g(d(x,S_C))(r_C/d(x,S_C))^a\,d\mu_C(x)
                  &\le C_0 b_C,\\
      H_{i,C}:=\int_C g_i(d_C(x))(r_C/d_C(x))^a\,d\mu_{i,C}(x)
                  &\longrightarrow H_C .
 \end{aligned}                                                      \tag{5}
$$
第二行实为对以前切面的要求。以下说明能在一次对角子列保持全部这些条件。

初始壁离源有正距。对每个新切面，先用切面位置平均取得第一行，因 $\beta+a<1$，有正比例可选。另需对根测度控制该面两侧的窄条。固定树根的尺度，在有界盒上取一个 $p$ 满足 $\beta+a<p<1$。将 $\int |x_j-y|^{-p}\,d\mu_{i,\mathrm{root}}(x)$ 视作切面坐标 $y$ 的函数。截断奇性后由弱收敛传递，截掉的半宽 $\eta$ 部分在 $L^1(dy)$ 至多 $C\eta^{1-p}$。故可再取子列使几乎处处该积分收敛到有限值。任选同时满足第一行、这份有限性和收敛性的切面。各后代的测度皆由根测度支配，离任一已选面的 $\eta$ 窄条内，面权的积分至多为固定面常数乘 $\eta^{p-\beta-a}$。结合远处的截断和 $g_i$ 在正紧区间的一致收敛，即得第二行。有限步后作对角抽取保留每个已取极限。因切面属于根测度零集，半开端点约定不影响任何极限。

特别地，$p_C\le q_C$，且 $p_C$ 对儿子超可加。将细胞质量 $p_D$ 移到 $\varphi_D$ 上，各固定胞中未来各代的质量非增。任何弱极限均由 $\mu_{\rm root}$ 支配，因为 $p_D\le\mu_{\rm root}(D)$ 且移动距离趋零。于是边界均无质量，所有固定胞的质量确定弱极限，给出 (4) 中的 $\nu_u$。逐胞比较也给 $\nu_u\le\nu_v$。

下页[非可加权下的消息](restore-tree.md)证明粗胞内的一致上盖与收缩。[端点](restore-end.md)给出 (3)、(4)。
