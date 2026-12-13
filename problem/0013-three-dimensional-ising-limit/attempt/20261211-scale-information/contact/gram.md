# 任意共同下表上全部正体标的虚协方差二次型双向比较

ising-max-04（t180），Lacia。与 09 合攻的候选。用本批[向外完整和 (1)–(5)](shadow.md)、[保留局部权处的算子 (3)–(4)](column.md)、[任意增删 (1)](transfer.md)（后两篇 629fcd23）、09 [协方差二次和 (1)–(4)](../../20261211-ising-c4-09/projection/average.md)（fa576d9b）。此处将可加量的一阶谱半径比较换成完整的谱平方和比较。没有给有号试验的半正定序。

## 结论

用任意增删稿的全部前提。真极值网格 $F_W(w)=F_Z(z)=1,\ z=w/\rho$。取任意 $0\le u\le w$，$u\ne w$ 按正质量区分。$u_W=u,\ u_Z=u/\rho$，两者均严格根前。对任意非负有界紧支体表 $b$，有
$$
     \boxed{\qquad
     \Gamma^Z_{bb}(u_Z)\asymp\Gamma^W_{bb}(u_W),\qquad
     \Gamma^U_{bb}(u_U)=-D_b^2\log M_U(u_U).
           \qquad}                                                  \tag{1}
$$
常数不读任何余量或支撑、体密度、标的尺度和排名数。测试方向可以和删去的部分无关，允许在宿主外。按 01 [方向分式 (1)](../../20261211-c4-01-dilation-order/rank/subtract.md)（6a323578）和[二窗 (4)–(5)](../../20261211-c4-01-dilation-order/rank/block.md)（8c96905c），每一侧正是 $t\mapsto M_U(u_U+t b)$ 的全部有号倒根平方和，含重数。固定实际体窗的谱平方和亦可由压强的次二次增长排除高斯因子，见末节。

## 留下足够多的平方和

记 $U$ 为任一侧，$V$ 为另一侧。取固定有限族相邻二进网，沿用向外完整和稿的 $\ell_P,B_P,W_P,\lambda_P$ 与 $G_P=G_P^U$，以 $h=h^U(u_U)$ 及 $\mu=h b$ 记。令
$$
        E=\sum_{\rm 网}\sum_P \ell_P B_P\,\mu(P)^2,\qquad
        E_*=\sum_{\rm 网}\sum_P \ell_P B_P\,\mu(G_P)^2 .
$$
则
$$
             \Gamma^U_{bb}(u_U)\asymp E\asymp E_* .                \tag{2}
$$
第一个比较可由平均 (4)，也可直接对其 (1) 求和。具体地，$\sqrt{\Gamma^U_{xy}/(h_xh_y)}$ 与 $\sum_{\rm 网}\sum_{P\ni x,y}\ell_P$ 可比，因为每个以标距起算的球都可放进同档附近的相邻胞，反过来以 $x$ 为心的固定倍球可含任意一枚这样的胞。对固定一张网及一对不同点，含两点的胞从第一枚起向上嵌套，若为空则贡献零，故这串和的平方与 $\sum_{P\ni x,y}\ell_P B_P$ 可比，按向外完整和稿中同心与祖先两个 $B_P$ 的比较即可。有限网之间用 Cauchy，积分给第一项。读数先在固定一行传递，近对角由 $g_{|x-y|}^2$ 的局部可积性及该行 $h$ 上盖，零测对角线不计。

为证第二个比较，在保留局部权稿 (4) 以后使用 Cauchy，保留其第二因子而不再估计算子范数，得
$$
           \mu(P\setminus G_P)^2
             \lesssim W_{C P}
                      \sum_{\rm 网}\sum_{E'\subset C P}
                         \lambda_{E'}\,\mu(G_{E'})^2,              \tag{3}
$$
这里 $C$ 是固定放大倍数，$E'$ 为任一目标网胞。此式对 $b$ 的大小没有条件，因当时的路径选择只用旧表的角损失。由向外完整和 (1)，$W_{C P} B_P\lesssim1$，将 (3) 乘 $\ell_P B_P$。先固定 $E'$，所有包含 $E'$ 的 $CP$ 所对应的 $P$ 在每一档至多为常数枚，且这些档的 $\ell_P$ 之和至多 $C'B_{E'}$，由同档邻盒可比。故
$$
          \sum_{\rm 网}\sum_P\ell_P B_P\,\mu(P\setminus G_P)^2
              \lesssim\sum_{\rm 网}\sum_{E'}B_{E'}\lambda_{E'}\,
                                  \mu(G_{E'})^2\le E_*
                                  \quad\text{至常数}.
$$
最后 $\lambda_{E'}\le\ell_{E'}$。加上已保留部分即为 (2)。这一步不以 $E-E_*$ 本身等于所丢平方和，交叉项用两倍平方和上盖。

## 逐对传到另一侧

对固定 $x\ne y$，在每一网中同时有 $x,y\in G_P$ 的胞可以有缺档。若非空，取最小的这枚 $P_*$。则
$$
     \sum_{P:\,x,y\in G_P}\ell_P B_P
           \le\sum_{P\supseteq P_*}\ell_P B_P
           \lesssim B_{P_*}^2
           \lesssim \Gamma^V_{xy}(u_V)/(h_x h_y).
$$
末项只在 $P_*$ 上用了向外完整和 (5)，此前反向求和不用把更大档的所有点逐个换过去。对 $d\mu(x)d\mu(y)$ 积分给 $E_*\lesssim\Gamma^V_{bb}(u_V)$。交换两场证明 (1)。

## 与全部谱相接

以方向 $b$ 非空为例。两窗表示在 $u_U$ 块可用 $I-D\succ0$ 消去，得到紧自伴 $C=E+Q^*(I-D)^{-1}Q$。正则化行列式的一次修正不进入二阶导数，因此 $\Gamma^U_{bb}(u_U)=\operatorname{Tr} C^2$。若采用仅保留有界方向极限的版本，也可直接对一元整函数。其全体根为实，见 09 [新标负向说明](../../20261211-ising-c4-09/projection/probe.md)（fcb7bd89）。在 $|t|\le L$ 上，$|M_U(u_U+t b)|$ 至多为 $E\exp(L X_U(b))$，因为 $u_U$ 是虚角；正体方向增长指数小于二，按 01 [体压证明 (3)–(4)](../../20261211-c4-01-dilation-order/covariance/shape.md)（其引用的体压及滑动幂）。对固定一行只需将 $b$ 用非负常数乘固定立方指标上盖，按伸缩使有效场强为一，尺度 $s$ 满足 $s^3/g_U(1/s)$ 与 $L$ 同阶，体压上盖 $O(s^3)$，由滑动上幂给 $O(L^{3/(3-\beta)})$，$\beta<3/4$。从而 Hadamard 分解至多有一次指数项，二阶对数导数等于平方和。$b=0$ 时两边为零。

特别取相同的 $0\le a\le w$，$u=t a$，$b=a$，$0\le t<1$，沿原单位积分 (1)，得到
$$
          -\log M_Z(t a/\rho)\asymp -\log M_W(t a)
$$
以及两侧一阶导数的双向常数，因 $\rho\asymp1$ 且两侧在零点的一阶量为零。此处仍是同一真格归一上的结论。
