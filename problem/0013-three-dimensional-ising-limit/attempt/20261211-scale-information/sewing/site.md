# 在没有外场的站上比较两份等大小的自旋和

ising-04，Lacia。采用[双格距比较](comparison.md)及其中所列同题候选输入，另用[一格梯度 (2)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md)和[远磁荷传递与恢复 (2)–(5)](../../20261211-tangent-uniqueness/transport/charge.md)。本页只在辅助实场的**零场站**测量。所读自旋数两边相同、系数的绝对值全部相同。各被测站与其最近的非零场之间有整块原格上的无场区。使用很大的宏观半径以使单站噪声可忽略。没有实际运行这些阵列。C 仍待证。

## 指定原格表

$E,c_L,X_L$ 同[比较稿](comparison.md)，原模型始终取三维最近邻、单位耦合、精确临界、零场、无限体积自由态。给 $R\le S$ 两个正整数，令
$$
     H=\lceil e^S\rceil,\quad D=S,\quad
     n=\max(1,\lfloor(S/c_H^2)^{1/3}\rfloor),\quad
     N=n^3,\quad t=1/(2Nc_H).
$$
用[比较稿的非负模板表](comparison.md#一次指定几何和模板)，基本项只留支撑与原点相隔正距的项，仍以 $f_j,r_j$ 记重新枚举后的模板与半径。该表可在任意离原点有正距的固定紧区域上，用非负组合逼近任意非负光滑紧支窗，逼近支撑可稍放大且仍离开原点。

把 $B=(0,1)^3$ 等分成 $N$ 个立方，以 $i\in\{0,\ldots,n-1\}^3$ 编号。每个立方按中心的第一坐标查原条带 $B_j$。若
$$
       r_j\le\sqrt D,\qquad
        \operatorname{dist}_\infty(0,\operatorname{supp}f_j)
                                           \ge R^{-1/2},
$$
则取 $f^{(i)}=f_j$，其余取零。每个立方同一模板作两次。对 $\lambda=1,2$ 取格半径 $L_1=R,L_2=S$，置
$$
  \begin{aligned}
      p_{i,\lambda}&=(i+\theta_\lambda\mathbf1)/n,\qquad
                          \theta_1=1/4,\quad\theta_2=3/4,\\
      y_{i,\lambda}&=\lfloor H p_{i,\lambda}\rfloor,\qquad
             y_{i,\lambda}^{\pm}=y_{i,\lambda}\pm D L_\lambda e_1 .
  \end{aligned}
$$
$\theta$ 仍单独表示第一坐标反射。放入辅助背景
$$
 T=\sum_{i,\lambda}\frac{1}{c_{L_\lambda} L_\lambda^3}
    \sum_{x\in\mathbb Z^3}
   \left[
      f^{(i)}\!\left(\frac{x-y_{i,\lambda}^+}{L_\lambda}\right)
     -f^{(i)}\!\left(\theta\frac{x-y_{i,\lambda}^-}{L_\lambda}\right)
   \right]\sigma_x .
$$
两份正统计量可取
$$
        N_\lambda^+=\sum_i
          \left(\mathbf1_{\sigma_{y_{i,\lambda}^+}=1}
                       +\mathbf1_{\sigma_{y_{i,\lambda}^-}=1}\right).
$$
定义 $Y=2t(N_1^+-N_2^+)$。即分别取两类中心处共 $2N$ 个原自旋的和，作差再乘 $t$。$H/n$ 以 $S$ 的指数速度增长，所有小胞的支撑半宽至多 $2S^2$。故对所有充分大的 $R$，每个被读站周围半径 $\sqrt R/2$ 至少是无场的。特别，改变 $T$ 为 $T+Y$ 只在这两份站上新加极弱反向场，不再动任何已放入的场。记 $E_T F=E[e^T F]/E e^T$。有
$$
 \boxed{\quad
  \text{完整 C}
      \quad\Longleftrightarrow\quad
    \lim_{R\to\infty}\sup_{S\ge R}\operatorname{Var}_T Y=0
      \quad\Longleftrightarrow\quad
    \limsup_{R\to\infty}\sup_{S\ge R}\frac{E e^{T+Y}}{E e^T}\le1 .
       \quad}                                                       \tag{1}
$$
两个右边同样可改用 $S\ge R^2$。没有辅助背景时，$E Y^2\to0$。这里 $4N t^2\asymp 1/S$ 也趋零。上盖中缺的正是辅助背景的影响。

## 分离窗上的一站导数

对任一实际体切线 $Z$ 和支撑离开原点的固定光滑实窗 $f$，置
$$
            b_Z^{\rm site}(f)=\lim_{\delta\downarrow0}
                         DL_Z(f)[\varphi_\delta],
$$
其中 $\varphi_\delta$ 为原点附近半径 $\delta$ 的光滑概率窗。这个 $b_Z^{\rm site}$ 只是源导数，不是[实窗稿](molecule.md)的伸缩量。若 $X_L\Rightarrow Z$，写 $Q_L(f)$ 为 $L$ 单位的原点格磁窗，$E e^{Q_L(f)}=M_L(f)$。则
$$
 \begin{aligned}
       b_Z^{\rm site}(f)=\lim_{L\to\infty}
      \frac{\ell_{\rm lat}((\sigma_0-m_L)e^{Q_L(f)})}{M_L(f)},
              \qquad m_L=\frac{E[\sigma_0e^{Q_L(f)}]}{M_L(f)} .
 \end{aligned}                                                       \tag{2}
$$
格远磁泛函取 $\ell_{\rm lat}(\sigma_x)=1$。公式中的格站不另乘 $1/c_L$，因为磁荷单位正好乘回 $c_L$。

核对 (2)。取固定小比例 $r$，令 $f$ 支在 $Q_{4r}^c$。给定原格 $Q_{rL}$ 外部，将 $\sigma_0$ 换成上面概率窗的站平均，条件均值误差至多 $C_r c_L(\delta+1/L)$，由[一格梯度 (2)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md)逐站求和。局部条件预测只用盒壁，故在 (2) 分子第一项有远磁泛函时也可先如此替换。确实先插一枚远端磁站再条件化，支撑在固定倍 $L$ 的局部窗和盒壁上的远磁范数至多 $C_f/c_L$ 乘一次范数，故归一后误差 $O_f(\delta+1/L)$。减去均值项也满足同一估计。固定 $\delta$ 时取格限用[远磁荷传递](../../20261211-tangent-uniqueness/transport/charge.md)，再送 $\delta$ 至零即得存在性与 (2)。在与源分离的任何紧集内，对移动的站有同样估计，故该导数给源外的一份连续密度。

## 在每一对端点只读两个自旋

沿 $X_R\Rightarrow Z_1,\ X_S\Rightarrow Z_2,\ X_H\Rightarrow X$ 的任意联合子列，令
$$
     w|_{B_j}= b^{\rm site}_{Z_1}(f_j)- b^{\rm site}_{Z_2}(f_j),
                              \qquad w|_{B^c}=0 .
$$
则
$$
                E_T e^{uY}\longrightarrow E_X e^{u X(w)}
                                      \quad(u\in\mathbb R).         \tag{3}
$$
证明与[比较稿 (7)–(10)](comparison.md)有三项区别。

第一，单处的背景记为 $A_i$，本段省去类别。令 $J_i=\sigma_{y_i^+}+\sigma_{y_i^-}$，$E[J_i e^{A_i}]=0$ 精确成立。用格远磁单位定义
$$
               \alpha_i=\ell_{\rm lat}(J_i e^{A_i})/E e^{A_i}.
$$
系数一致有界，且在每个固定条带及类别上有
$$
                   \alpha_i=2 b^{\rm site}_{Z_\lambda}(f_j)+o(1).
                                                                    \tag{4}
$$
为核对，单枚未归一站与任一半窗的绝对二点积分至多 $C c_L$。在距离 $L$ 内用二点行和，其外用 $C c_L^2$ 的上盖，窗单位含 $1/c_L$。跨两个半窗还可多付 $D^{-2a}$。在远端归一的 Wick 展开中，若远腿配到未归一站，只花一。若配到某枚窗，所付 $C/c_L$ 由未归一站到另一枚窗的 $C c_L$ 抵消。其余各对费用一致有界，因模板的格绝对质量和上确界一致有界。故上述系数有统一上界。两半的相加沿用[跨边 Wick (3)](molecule.md)，任一非平凡跨项仍可多付 $D^{-2a}$。两半各自的 $\ell_{\rm lat}(e^{A_i^\pm})/E e^{A_i^\pm}$ 互为相反数。故相加时每半的乘积项正好扣去 (2) 中该半的均值，剩余两份导数同号。普通分母也有跨边误差 $O(D^{-2a})$，得到 (4)。

第二，给 $A_i$ 加 $u\zeta_\lambda t J_i$，$\zeta_1=1,\zeta_2=-1$。作单处归一，再以同样归一的 $u\zeta_\lambda t \alpha_i\sigma_{y_i}$ 为参照。两处的一阶格远磁荷相同。二阶余项按整个支撑半径 $2DL$ 上的远磁范数上盖，至多 $C_u t^2/g_{DL}$，因为 $J_i$ 有界。按[镜像对 (4)–(5)](paired.md)，给定宏观半径 $\rho$ 的小比例缓冲外，记 $\tau=DL/(H\rho)$，$d_\rho=g_{H\rho}/g_{DL}$。原乘子与参照乘子的条件期望之差至多
$$
       C_u\left[\tau^\eta d_\rho^2+t\tau^\eta d_\rho+t^2 d_\rho\right].
$$
参照的条件期望减一另由 $C_u t g_{H\rho}$ 上盖，直接用全正臂。这里 $\rho\gtrsim1/n$，$DL\le S^2$，$c_H\asymp g_H$。$N\asymp S/c_H^2$，$\tau\lesssim S^2 n/H$ 在 $S$ 上指数小。将差的上盖乘 $N\rho^{2b}$，前两项至多
$$
           C_u \tau^\eta\left[S/g_{DL}^2+1/g_{DL}\right]=o(1)
$$
因为 $1/g_{DL}\lesssim S^{2b}$。最后一项直接用 $d_\rho\le C,\ Nt^2=O(1/S)$。故有[比较稿 (8)](comparison.md)的相同结论，两类点数都是 $N$。最近距离求和、乘积展开和单处二阶配分费用照旧适用。

第三，参考指数直接在 $H$ 单位的站上各给 $u\zeta_\lambda\alpha_i/(2N)$ 的质量，每个同站配对费用合计 $O(1/(N c_H^2))=O(1/S)$。异处近距离估计不变，故传递到 $u X(w)$。条带尾用均匀有界性，每个固定条带终会满足选窗的两个条件。这证明 (3)，也给固定阶矩收敛。零背景时每类正负半窗站分别给相同均匀宏观密度，两个类别的符号正好相反，同样的二点计算给 $E Y^2\to0$。

## 为什么站导数足够

若两条切线的上述站导数在全表相同，先沿每个枚举实方向由实解析延拓，再用非负模板逼近。实解析性和连续性可在[远磁公式](../../20261211-tangent-uniqueness/transport/charge.md)中把一枚分离站替换为固定小壳的有界条件代表。或者在原格用 (2) 的同一替换，对固定数目源导数仍有 $O_f(\delta+1/L)$，实指数级数在小复邻域内一致收敛。于是两者对所有非负光滑紧支 $f$ 在支撑外任意 $x$，均有 $DL_Z(f)[\delta_x]$ 相同。

取任意 $k$ 枚支撑互离的非负光滑紧支窗，以前 $k-1$ 枚的非负线性组合作源。将站导数按最后一枚积分，再对前 $k-1$ 枚取零点的混合导数，得到两条切线的 $D^k L_Z(0)$ 在分离窗上一致。各阶远磁矩均由一枚远腿的 Wick 上盖控制，剩下配对局部可积，累积量分解也如此。因此没有碰撞质量。分离窗上的一致延至所有窗，再由实轴解析性知 $L_Z$ 一致。按[远磁荷恢复](../../20261211-tangent-uniqueness/transport/charge.md)两条切线同律。

至此 (3) 与真体谱下盖给出 (1)，末步的整数列、任意正实格距、全部混合矩及任意正归一化的非零弱切线比较同[双格距稿](comparison.md#回到-c)。这个方式允许在固定背景下只考察两组未加场站的磁化率。它依然需要比较两种局部半径造成的相对预测大小。
