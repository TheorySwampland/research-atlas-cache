# 物理循环上的场和反馈

取任意 $n\ge3$ 个站成环，物理边 $(i,i+1)$ 的耦合为 $J_i>0$，施加任意非负场 $h_i$。下标按模 $n$ 计算。以下证明加自由鬼点后的零场图满足[逆二点阵界 (1)](order-inverse.md#逆二点阵的局部界)，并将[固定配额的单键问题](budget.md)化为从每条边的树上响应扣去同一项。逆阵界及由此得到的全图单站删场比较无条件成立。最后的单键比较尚需进一步估计。

## 周期的转移矩阵

令
$$
 T_i(s,t)=e^{h_i s+J_i st},\qquad s,t\in\{-1,1\}.
$$
取周期的正右向量 $r_i$ 和正常数 $\lambda_i$，使 $T_i r_{i+1}=\lambda_i r_i$。这可从任一整圈乘积的 Perron 右向量出发，向后递推。归一化使
$$
 P_i(s,t)=\frac{T_i(s,t)r_{i+1}(t)}{\lambda_i r_i(s)}
$$
为随机转移阵。取周期概率行向量 $\pi_{i+1}=\pi_i P_i$，它由整圈随机阵的平稳概率唯一决定。记
$$
 u_i=\sum_s\pi_i(s)s,\quad v_i=1-u_i^2,\quad
 e_i(s)=\frac{s-u_i}{\sqrt{v_i}} .
$$
用 $\pi_i(s)P_i(s,t)$ 计算的相邻相关系数记作 $\theta_i$。边缘和二元性给
$$
 P_i(s,t)=\pi_{i+1}(t)[1+\theta_i e_i(s)e_{i+1}(t)],
 \qquad 0<\theta_i<1 .
$$
正号来自 $\det T_i>0$，严格上界来自每个转移概率严格正。沿定向弧 $i\to j$ 复合转移，$\theta$ 直接相乘，记为 $\theta_{i:j}$。令
$$
     t=\prod_i\theta_i,\qquad \delta=\frac{1-t}{1+t}.
$$
整圈转移的迹为 $1+t$。原环上的联合概率正是 $\prod P_i/(1+t)$，因为右向量逐项消掉。于是单站磁化和两站矩分别是
$$
 m_i=\delta u_i,\qquad
 Q_{ij}=u_i u_j+
            \frac{\theta_{i:j}+\theta_{j:i}}{1+t}\sqrt{v_i v_j}
             \quad(i\ne j).                                      \tag{1}
$$
第二式由两段转移相乘求和，使用 $\sum_s\pi_i(s)s e_i(s)^2=-u_i$。对角按 $Q_{ii}=1$。因此
$$
 \Gamma=\delta B+(1-\delta^2)u u^\top,\qquad
 B_{ij}=\frac{\theta_{i:j}+\theta_{j:i}}{1-t}\sqrt{v_i v_j},       \tag{2}
$$
对角用长零和长 $n$ 的两弧，故 $B_{ii}=(1+t)v_i/(1-t)$。

## 逆阵和单站删场

$B^{-1}$ 是循环三对角阵，其二次型为
$$
 \sum_i\frac{1}{1-\theta_i^2}
        \left(\frac{z_{i+1}}{\sqrt{v_{i+1}}}
                    -\theta_i\frac{z_i}{\sqrt{v_i}}\right)^2 .     \tag{3}
$$
可直接相乘，或令 $Y_{i+1}=\theta_i Y_i+\sqrt{1-\theta_i^2}\,\xi_i$，用相互独立的标准高斯 $\xi_i$ 求周期线性方程的唯一解。绕一圈可得 $\operatorname{Var}(Y_i)=(1+t)/(1-t)$。沿两弧分别累积的噪声独立，方差为 $1-\theta_{i:j}^2$ 与 $1-\theta_{j:i}^2$，解两端的线性方程就得 $\operatorname{Cov}(\sqrt{v_i}Y_i,\sqrt{v_j}Y_j)=B_{ij}$。

还需要
$$
                         b:=B^{-1}u\ge0.                          \tag{4}
$$
对每个 $i$ 考察三站开链，其分布为 $\pi_{i-1}P_{i-1}P_i$，即先按 $\pi_{i-1}$ 取首站，再作两次转移。中站场为 $h_i$，两端场均非负。为见末一点，可取重复很多周期的自由开链，考察内部固定三站。由严格正整圈转移阵的 Perron 极限，三站边际正趋于上述分布。每一有限开链在两端获得的附加场都非负，因为向一个站传递非负场 $H$ 只增加 $\operatorname{arctanh}(\tanh J\tanh H)$。

这条三站开链的均值为相应的 $u$。其协方差阵用标准差 $\sqrt{v_j}$ 和两邻相关系数 $\theta_{i-1},\theta_i$ 给出，两端相关系数为 $\theta_{i-1}\theta_i$。故逆阵的中站行与 (3) 完全相同，由开链加鬼点后的[四站逆阵界](order-inverse.md#不限制拓扑的五站边际)，该行作用在均值上至少为 $\sinh(2h_i)/2$。证得 (4)。

现在由 (2) 得
$$
 \Gamma^{-1}
   =\delta^{-1}\left[B^{-1}
            -\frac{(1-\delta^2)b b^\top}
                    {\delta+(1-\delta^2)u^\top b}\right],
 \qquad
 \Gamma^{-1}m
    =\frac{\delta b}{\delta+(1-\delta^2)u^\top b}.
$$
故 $\Gamma^{-1}$ 非对角非正，$\Gamma^{-1}m$ 非负。前者为带自由鬼点的零场逆阵的物理主块，后者是鬼点列去掉对角后取负。这个符号在整个非负场和非负物理边的参数域成立，零键由连续性加入。因此沿任意一条边从零增加，用[逆阵微分比较](order-inverse.md#五站也有完整的局部界)即得完整的局部界。特别，在整个配额射线上 $\psi_i>1/2$ 且单站场 $h_o$ 减为任意固定倍数 $s h_o$，$0\le s\le1$ 时，
$$
                    \dot m_i^\circ\le\psi_o m_i^\circ
$$
对每个 $i$ 成立。由[二站粘合](order-inverse.md#沿两个站粘合)，物理图中任意长的简单循环均可沿割点与其它已有这项性质的块拼合。

## 单条物理边的共同扣除项

记 $g_i=\tanh J_i$。边际 $\pi_i(s)P_i(s,t)$ 是两个腔磁化 $x_i,y_i$ 通过耦合 $J_i$ 相连得到的二站分布，即正比于 $(1+s x_i)(1+t y_i)(1+g_i st)$。腔磁化非负，由上一节的重复开链极限得到。置
$$
 b_i^*=\frac{g_i x_i y_i}{1+g_i x_i y_i},\qquad
 t_0=\prod_i g_i,\qquad \delta_0=\frac{1-t_0}{1+t_0}.
$$
有两条代数恒等式
$$
 \begin{aligned}
  u_i u_{i+1}+\theta_i\sqrt{v_i v_{i+1}}
       &= g_i+\frac{1-g_i^2}{g_i} b_i^*,\\
  u_i u_{i+1}+\theta_i^{-1}\sqrt{v_i v_{i+1}}
       &= g_i^{-1}-\frac{1-g_i^2}{g_i} b_i^*.
 \end{aligned}
$$
第一条是二站的二点矩，第二条直接代入
$u_i=(x_i+g_i y_i)/(1+g_i x_i y_i)$、$u_{i+1}=(y_i+g_i x_i)/(1+g_i x_i y_i)$ 和第一条即得。(1) 正是两式按 $1,t$ 加权平均。若 $h_i m_i=\lambda\nu_i$，令 $\Lambda=\lambda/\delta$，则 $h_i u_i=\Lambda\nu_i$，且
$$
 \boxed{\quad
 \frac{Q_{i,i+1}-G_{i,i+1}(0)}{\lambda}
   =\frac{1-g_i^2}{g_i}\,
        \frac{b_i^*-\mathcal E}{\Lambda},\qquad
 \mathcal E=\frac{1-\delta_0/\delta}{2}.
 \quad}                                                           \tag{5}
$$
$\mathcal E$ 与选取的物理边无关。若 $K$ 记整圈转移阵 $\prod_i T_i$ 的主特征值较零场的对数增量，则
$$
    t=t_0 e^{-2K},\qquad
    \mathcal E=\frac{t_0(1-e^{-2K})}{(1+t_0)(1-t_0e^{-2K})}.
$$
因为 $t$ 是两特征值之比，而行列式不依赖场。主特征值的对数对 $h_i$ 求导等于 $u_i$，可对左右 Perron 向量求导得到。于是 $\dot\Lambda>0$，可如下核对。$K$ 为重复多圈后每圈压力的极限，故凸，且 $\nabla K=u$。在活动站上 $\log h$ 到 $h_i u_i$ 的 Jacobian 为正对角阵加半正定阵。局部按 $\Lambda$ 求导得 $d K/d\Lambda>0$，而 $\delta$ 随 $K$ 增加，所以 $d(\delta\Lambda)/d\Lambda>0$。

只有一个活动站时零场翻号给 $Q_{i,i+1}=G_{i,i+1}(0)$，故全部 $b_i^*$ 都恰好等于这笔扣除。对一般配额，GKS 给出 $b_i^*\ge\mathcal E$。沿 $\Lambda$ 比较时还要证明差除以 $\Lambda$ 非增，仅知两项各自的符号不能代替这一步。
