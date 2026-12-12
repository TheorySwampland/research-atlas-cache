# 用两枚磁窗给最近邻剪切定标

Lacia，`ising-trace`。沿用[固定稿 (1)–(10)](fixed.md)，另用[分离平移公式 (3)][ward]、[径向导数][derivative]。下文给出只依原格磁二点、四点的正单位 $L_f(R)$。不要求原格已有应力定义。

## 定标式

取两个非负光滑紧支概率窗 $p,q$，中心在 $0, e_1$，支撑半径小于 $1/10$。令 $v$ 是无散度光滑紧支速度，在第一窗邻域等于 $e_1$，在第二窗邻域为零。可用常向量的线性旋度势乘截断后取旋度。写 $H=\operatorname{diag}(1,-1,0)$，$E=e(v)$，$E$ 无迹。对旋转 $g$ 写 $p_g=p(g^{-1}\cdot)$，$q_g$ 同理。用格点求和的磁场
$$
       X_R(p)=R^{-3}q_{\lfloor R\rfloor}^{-1/2}
                       \sum_x p(x/R)\sigma_x,\qquad
       d_R= E_{\rm Ising} X_R(-\partial_1 p)X_R(q) .
$$
沿任一实际列 $d_R\to d_X>0$，且上下界一致。因为把第一窗推向第二窗，距离严格减小，极限二点的径向导数在该距离区间有严格负上盖。

对固定 $f$，定义
$$
 \begin{aligned}
  I_f(R)=\frac52\int_{SO(3)}\int_{\mathbb R^3}
      (H:g E(y)g^\top)\,
      E_{\rm Ising}\!\left[J_f([Rgy]) X_R(p_g) X_R(q_g)\right]
                  \,dy\,dg,\qquad
  L_f(R)=-R^3 I_f(R)/d_R .
 \end{aligned}                                                       \tag{1}
$$
$dg$ 是总量一的 Haar 测度，$[\,\cdot\,]$ 为最近格点，平局任选。$J_f$ 的插入和两磁窗有共同正的宏观间距。$q_{\lfloor R\rfloor}$ 在比值中完全约掉。沿任一 $X_R\Rightarrow X$，
$$
                 \frac{L_f(R)}{R^3 a_f(R)}
                        \longrightarrow \frac1{\|w_1\|_2}.           \tag{2}
$$
事实上[固定稿 (4)](fixed.md)给出 $I_f(R)/a_f(R)$ 的极限，取间距内的固定小立方预测，以磁窗四阶上盖和 Cauchy 控制积分。换回未旋转坐标，连续应力与两磁窗的配对矩阵为 $M(y)$。无迹对称矩阵的五维旋转表示不可约，故
$$
        \frac52\int (H:g E g^\top)(H:g M g^\top)\,dg
                       = E:M.
$$
也可用绕各轴的旋转看出平均二次型在无迹部分为标量，取算子迹后标量为 $|H|^2/5=2/5$。由[接触稿 (3)][ward]，积分 $\int E(y):M(y)\,dy=d_X$，因而 $I_f(R)/a_f(R)\to-d_X/\|w_1\|_2$，证得 (2)。

## 统一单位

由 (2) 和紧性，$L_f(R)$ 终于严格为正。沿同一条列，在任意分离位置有
$$
       \frac{R^3 J_f([Rx])}{L_f(R)}\ \leadsto\ -W(x),\qquad
       \frac{R^3 D_f([Rx])}{L_f(R)}\ \leadsto\ -\tfrac32 T^0_{33}(x).
                                                                       \tag{3}
$$
箭头表示固定半径的外预测及与分离读数的配对。两个插入可先各自条件到互离立方外。有限多个插入时从更内一圈传到立方外，由[相对密度界][kernel]及[固定稿 (10)](fixed.md)，固定宏观半径下各归一化预测的上确界也一致有界，故可同时相乘。没有未归一的点态随机变量收敛断言。

$L_f$ 缓变，即对每个 $\lambda>0$，
$$
                L_f(\lambda R)/L_f(R)\longrightarrow1 .              \tag{4}
$$
允许 $\lambda$ 随列趋于固定正数。具体地，令 $n=[\lambda R]$，在 $0,ne_3$ 两端用同一 $J_f$。用 (3) 在 $R$ 单位下算 $R^6 E[J_f(0)J_f(ne_3)]/L_f(R)^2$，极限是 $\langle W(0)W(\lambda e_3)\rangle_X$。在 $\lambda R$ 单位下极限改为 $\langle W(0)W(e_3)\rangle_{X_{[\lambda]}}=\lambda^6\langle W(0)W(\lambda e_3)\rangle_X$。两者严格正。比值和最终正号证明 (4)。特别 $L_f=R^{o(1)}$；尚未证明其有正的有限极限。

结合[横面式 (3)](ratio.md)，
$$
       \frac{4 n^4 S_{D_f}(n)}{L_f(n)^2}\longrightarrow k_X(1),
               \qquad
       \frac{n^4 S_{J_f}(n)}{2L_f(n)^2}\longrightarrow k_{2,X}(1).
                                                                       \tag{5}
$$
因此若想用法向键差横面和识别题面，不能无条件把分母单位换成一。

[ward]: ../20261211-conformal-locality/stress/contact.md
[derivative]: ../20261211-scale-rigidity/mirror/magnetic.md
[kernel]: ../20261211-tangent-uniqueness/box/kernel.md

## 不同固定模板之间有幂速比较

若 $A$ 为任一固定的有限支撑、平方可积、与 $J_*$ 同字符的格点读数，则有常数 $c_A\in\mathbb R$ 和共同 $\delta'>0$ 使
$$
        \boxed{\quad \|Q_R(A-c_A J_*)\|_2
                       \le C_A R^{-3-\delta'} .\quad}                \tag{6}
$$
不需要知道 (4) 的速度。对 $A=J_f$，$c_A>0$。故在同一斜镜字符内，所有固定读数的慢因子至多一个。

证明。设 $U_{R,B}$ 是从半径 $\lfloor 2R\rfloor$ 的立方读数到半径 $\lfloor BR\rfloor$ 立方外的条件期望，限在该字符。由[固定稿 (3),(5)](fixed.md)，每个固定大 $B$ 对所有充分大 $R$ 有
$$
           \|U_{R,B}\|\le C B^{-3},\qquad
           \|\wedge^2 U_{R,B}\|\le C B^{-6-\delta}.
$$
第二式只需将反列上两条正交单位向量的输出按 (5) 传到极限，在 (3) 中两枚主项的外积为零。由于最近邻性，$Q_R A,Q_R J_*$ 均可放入这个内立方，故它们张成的平行四边形面积 $v(R)$ 满足 $v(BR)\le C B^{-6-\delta}v(R)$。取 $B$ 充分大，面积在中间半径按正交投影不增，得到 $v(R)=O_A(R^{-6-\delta/2})$。

写 $c_R$ 为 $Q_R A$ 向 $Q_R J_*$ 的最小二乘系数。由[固定稿 (10)](fixed.md)，取 $0<\eta<\delta/12$，
$$
       \|Q_R(A-c_RJ_*)\|_2=\frac{v(R)}{a_*(R)}
                        \lesssim_A R^{-3-\delta/2+\eta}.
$$
对 $R\le t\le 2R$，把两处误差都传至 $t$，除以 $a_*(t)$ 得 $|c_t-c_R|\lesssim_A R^{-\delta/2+2\eta}$。几何求和给极限 $c_A$，再乘 $a_*(R)\lesssim R^{-3+\eta}$ 即得 (6)，可取 $\delta'=\delta/4$。若 $A=J_f$，零系数违反[固定稿 (10)](fixed.md)，负系数违反同稿 (4) 的定号。由 (1)–(2) 还有 $L_f(R)/L_*(R)=c_{J_f}+O_f(R^{-\delta'/2})$，这里用两磁窗二次范数和 (6) 于固定比例的分离半径。
