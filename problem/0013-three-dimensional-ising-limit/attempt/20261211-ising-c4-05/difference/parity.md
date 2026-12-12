# 固定奇度集下的根边与一条随机远边

**候选，待复核。** 用[单格键 (1)–(4)](bond.md)、[短证明](balance.md)及所引上游。这里把比较放在同一个半径 $R$。一次只需根边和随机抽出的一条远边。也有只读普通自旋积的等价形式。没有证明所需的符号。

## 固定半径

按[显式整数表 (1)](bond.md#一次比较)取 $n,m,b,a_i$。$y_i=Ra_i$，$A_R=\{0,y_1,\ldots,y_n\}$ 为偶数枚站。记
$$
        f=\{0,e_1\},\qquad g_{ij}=\{y_i,y_i+e_j\},\qquad
        K=\sum_{i=1}^n\sum_{j=1}^3 a_{i,j}.
$$
从 $3n$ 条远边中独立选一条 $g$，各条概率为 $a_{i,j}/K$。取 $t=\tanh\beta_c$，$p=t/(1+t)$，$c=t^{-1}-t$。先在包含全部所用边的有限自由盒内令各边按概率 $p$ 独立打开，再给定奇度站集恰为 $A_R$。对此条件律的有限条边取自由耗尽，记 $B_h$ 为边 $h$ 的开指标，$D_h=c(B_h-p)$，期望和协方差也包含对远边的随机选择。全格上没有对零概率的整份奇度事件直接条件化。

在 07 端强版不变测度等候选输入下，完整 C 等价于对任意大的固定奇数 $n$、各自任意大的固定整数 $m$、最终所有整数 $R$，有
$$
       \boxed{\qquad
          (1+b^{-1})E D_f+ RK\,\operatorname{Cov}(D_f,D_g)>0 .
       \qquad}                                                       \tag{1}
$$
等价地，令 $p_f,p_g,p_{fg}$ 为相应的根边开、远边开及同时开的概率，要求
$$
                 cRK(p_f p_g-p_{fg}) < (1+b^{-1})(p_f-p).
$$
亦可将 (1) 改成 $1-b^{-1}$ 及小于零。双边同时要求时无需强版。右侧 $p_f-p$ 对每个固定 $n,m$ 均与 $R^{-1}$ 同阶且严格为正，左侧的协方差本身为 $O_{n,m}(R^{-2})$，故单有量级控制不足。

## 原格恒等式

以 $C(A)=E\prod_{i\in A}\sigma_i$ 表未改动的临界自旋积期望。有限图高温展开给 $C(A)$ 等于奇度集为 $A$ 与空集两类边集的 $t^{\#\text{开边}}$ 权重和之比。确实每条边提出 $\cosh\beta_c$，余因子 $1+t\sigma_x\sigma_y$，对公平独立自旋求和后只剩相应奇度集。因为
$$
                  1+D_h=t^{1-2B_h},
$$
给定 $A$ 后翻转任意互异边组成的有限集 $I$，有
$$
             E_A\prod_{h\in I}(1+D_h)
                            =\frac{C(A\triangle\partial I)}{C(A)} .  \tag{2}
$$
右侧的分母由 GKS 为正，对给定有限 $A$ 有正的全格极限，故 (2) 的各个有限乘积矩都收敛，确定全部有限边际。以下取 $A=A_R$。

记 $\Delta_0,\Delta_{ij}$ 为把根向 $e_1$、第 $i$ 枚远站向 $e_j$ 各移一步的前向差分。取 $R$ 充分大使所有点分离。按 (2) 单边及双边版本，
$$
 \begin{aligned}
   E D_f&=\frac{\Delta_0 C(A_R)}{C(A_R)}=q_R,\\
   E D_{g_{ij}}&=\frac{\Delta_{ij} C(A_R)}{C(A_R)},\\
   \operatorname{Cov}(D_f,D_{g_{ij}})
      &=\frac{\Delta_0\Delta_{ij} C(A_R)}{C(A_R)}
          -\frac{\Delta_0 C(A_R)\,\Delta_{ij} C(A_R)}{C(A_R)^2}.
 \end{aligned}                                                       \tag{3}
$$
这里 $q_R$ 为[格键稿](bond.md)的相关之比减一。

令 $l=bR,\ x_i=a_i/b$，沿 $l$ 的实际切线 $X$ 取极限。用[混合格差 (7)–(8)](diagonal.md#格上多坐标差分)，各坐标投影都有正间隔，故
$$
 \begin{aligned}
       l E D_f&\to P_X(\mathbf x)>0,\qquad E D_{g_{ij}}=O(l^{-1}),\\
       l^2\operatorname{Cov}(D_f,D_{g_{ij}})
                             &\to\partial_{x_{i,j}}P_X(\mathbf x).
 \end{aligned}
$$
$P_X(\mathbf x)=\partial_u\log C_X(ue_1,\mathbf x)|_{u=0}$。正下盖见[格键稿](bond.md#格键的严格下盖)。按 $P_{\sigma_s X}(\mathbf x)=e^s P_X(e^s\mathbf x)$，有
$$
 \boxed{\quad
      l\left[(1\pm b^{-1})E D_f+RK\,\operatorname{Cov}(D_f,D_g)\right]
                  \longrightarrow G_X(\mathbf x)\pm b^{-1}P_X(\mathbf x).
       \quad}                                                       \tag{4}
$$
其中 $G_X=\partial_s P_{\sigma_s X}|_{s=0}$。这与[格键稿 (3)](bond.md#相邻站响应)的严格极限相同。故 C 成立时方向正确，C 失败时沿该稿选出的两列切线给严格反向。没有在极限值为零时推断格上严格符号。

## 只移动一枚远站一格

令 $H_R=\prod_i\sigma_{y_i}$，$\widetilde H_R$ 把选中 $g_{ij}$ 的起点 $y_i$ 改成 $y_i+e_j$，其余站不动。下式的期望包括独立选边，使用题设普通自旋律，
$$
        \widetilde q_R
              =\frac{E[(\sigma_{e_1}-\sigma_0)\widetilde H_R]}
                        {E[\sigma_0\widetilde H_R]} .
$$
则在 (1) 同样量词下，也可只要求
$$
                \boxed{\qquad
                       (bRK+b+1)\,\widetilde q_R>bRK\,q_R .
                \qquad}                                             \tag{5}
$$
这是两个有确定整数系数的自旋积比较。选边也可改成每个站按各坐标整数重数重复的有限和，无须额外的物理随机数。由 (2)，
$$
     \widetilde q_R=
          \frac{E[D_f(1+D_g)]}{E[1+D_g]}
          =q_R+\frac{\operatorname{Cov}(D_f,D_g)}{1+E D_g}.
$$
所以将 (5) 两边之差乘 $l/b$，由 (3) 的上盖和 (4) 得同一极限 $G_X+b^{-1}P_X$。亦可把 (5) 改用 $bRK+b-1$ 和小于号。两种格上检验只在是否足以选出 C 的意义上等价，它们在每个有限 $R$ 的符号未必相同。
