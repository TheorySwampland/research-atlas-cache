# 真正原格的有号和与非负迹和相差有界端点

Lacia，`ising-trace`。使用[旋转余幂 (7)](rotate.md)、[分离守恒 (5)–(6)](force.md)、[原函数 (2)–(4)](primitive.md)及各自上游。代数来自[轴向守恒 (3)–(6)](axis.md)和[斜向公式 (5)](face.md)。本稿先在同一原格作任意长区间的估计。主公式**不用回归泛函、固定点选择或预设尺度律**。

## 四种计数

写 $P_i(x)=\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i})/2$，$J=P_1-P_2$，
$$
    C_i(n)=E[J(0)J(n e_i)],\qquad
    F_{ij}(x)=\sigma_x\sigma_{x+e_i+e_j}
                              -\sigma_{x+e_i}\sigma_{x+e_j}.
$$
取
$$
  \begin{aligned}
     V(n)&=E[F_{12}(0)F_{12}(n(e_1+e_3))],\\
     G(y)&=\sum_{i=1}^2 E[F_{i3}(0)F_{i3}((y,0))],\qquad y\in\mathbb Z^2,\\
     S_D(n)&=\sum_y E[D(0)D((y,n))],\qquad D=P_3-(P_1+P_2)/2,\\
     \mathcal S(M,N)&=\sum_{M\le n<N} n^5 C_{\rm tr}(n,0).
  \end{aligned}
$$
$C_{\rm tr}$ 是[一枚固定面函数](primitive.md)的普通自配对，沿轴非负。$l_D,l_F$ 是[固定单位 (1)](unit.md)的两个正常数。存在 $C<\infty$，对所有充分大的整数 $N>M$，有
$$
 \boxed{\begin{aligned}
    \sum_{M\le n<N}n^5(C_1(n)-C_3(n))
            &=2l_D^2\,\mathcal S(M,N)+O(1),\\
    \sum_{M\le n<N} n^5 V(n)
            &=-\frac{l_F^2}{48}\,\mathcal S(M,N)+O(1),\\
    \sum_{M\le |y|<N}|y|^4 G(y)
            &=-\frac{2\pi l_F^2}{3}\,\mathcal S(M,N)+O(1),\\
    \sum_{M\le n<N} n^3 S_D(n)
            &=\frac{\pi l_D^2}{8}\,\mathcal S(M,N)+O(1).
 \end{aligned}}                                                     \tag{1}
$$
各 $O(1)$ 都以 $C$ 为界，**不随 $N/M$ 增长**。下文还给前两行的端点，其中余量是 $O(M^{-\epsilon})$。这排除了前三种有号累计量反向无界增长。真实小量需要排除的是**正的** $\mathcal S$ 无界增长，(1) 尚未排除。

## 在同一原格上作径向守恒

在 $R/4<|x|<8R$ 取同一份幂宽标量单元 $A_R$，必要时先取有限立方群平均。令
$$
  \begin{aligned}
     H_{ij,kl}(x)&=E[B_{ij}(x)B_{kl}(0)],\\
     U_{R,kl}(x)&=E[A_R(x)B_{kl}(0)],\\
     b_R(x)&=E[A_R(x)A_R(0)].
  \end{aligned}
$$
$H$ **不依赖** $R$。各读数均为偶的中心反演协变模板。由分离守恒和同稿两端去窗，$R$ 倍位置变换及 $R^6$ 乘法以后，每个固定阶格差分有一致上盖，缩放散度的下列误差有严格余幂。实际转为光滑插值再写，即
$$
 \begin{aligned}
      \partial_i H_{ij,kl}
          &=-\tfrac13\partial_j U_{R,kl}+O(R^{-7-\epsilon}),\\
      \partial_i U_{R,ij}
          &=-\tfrac13\partial_j b_R+O(R^{-7-\epsilon}).
 \end{aligned}                                                       \tag{2}
$$
第二行用两端平移和反演交换混合槽。$b_R$ 与 $C_{\rm tr}(x_3,(x_1,x_2))$ 在同一带的格点相差 $O(R^{-6-\epsilon})$，后者按法向偶延拓。

说明插值和粘合。可对所有核用同一固定阶、保持立方对称的局部多项式插值。例如以每个站的小固定格邻域作四阶张量积 Newton 插值，再以单位格的光滑分割加权，最后取有限群平均。局部五阶差分上盖控制相邻两份多项式共同覆盖的有界格区上直到四阶的全部导数差，因相减的线性算子在总次数至多四的多项式上为零。插值在站点等于原值，$k\le4$ 阶导数有 $O(R^{-6-k})$ 上盖，一阶中心差与导数的差为 $O(R^{-9})$。由此得 (2)，且任意两个可比母尺度的 $b_R$ 在公共紧带内之差为 $O(R^{-6-\epsilon})$，由格点比较加一阶上盖即可。经缩放域中二阶导数内插，差的一阶导数也保留一个缩小的余幂。以下正幂可反复缩小。

取 $O(3)$ 平均，同时转动位置与张量指标，以上横线表该投影。由[剪切旋转 (7)](rotate.md)，$H-\overline H=O(R^{-6-\epsilon})$，一阶导数亦有相应余幂。因散度与平均可交换，(2) 第一行给
$$
             \nabla(U_R-\overline U_R)=O(R^{-7-\epsilon}).
$$
在同一球面上差值至多 $C R^{-6-\epsilon}$，而每一球面上 $U_R,\overline U_R$ 的积分均为零，因为立方不变的无迹二阶张量只有零。由此得函数值也有相同的余幂。第二行同理给 $\nabla(b_R-\overline b_R)$ 的余幂，球均为零直接得函数值上盖。对相邻母尺度的 $U_R-U_{2R}$ 也可由第一行作同样的比较，因为 $H$ 完全相同。这里**不用**假设格上磁律向某个极限以幂速收敛。

取光滑径向二幂分割将 $\overline U_R,\overline b_R$ 粘为全大距离的 $U,b$，支撑可取在每个 $R/2<|x|<2R$。分割导数乘相邻档差，故 (2) 保留严格余幂。于是有
$$
   H(x)=\overline H(x)+O(|x|^{-6-\epsilon}),\qquad
   C_{\rm tr}(x_3,(x_1,x_2))=b(|x|)+O(|x|^{-6-\epsilon}) .          \tag{3}
$$
$b$ 的一阶导数 $O(r^{-7})$，并不要求 $b$ 自己逐点非负。

## 有界端点

用[轴向稿](axis.md)的记号，把 $\overline H$ 写成径向无迹二阶张量空间上三个本征值 $q_0,q_1,q_2$，并写 $U=-3g(nn^{\mathsf T}-I/3)$，$n=x/r$。$H$ 的槽交换对称性由反演和平稳性给出。设
$$
    Q_i(r)=r^6 q_i(r),\quad A(r)=r^6 g(r),\quad B_*(r)=r^6 b(r) .
$$
这些函数及一阶对数导数一致有界。将 (2) 投影到轴向稿的三个分量，记点为 $d/d\log r$，则
$$
 \begin{aligned}
      \dot A-\dot B_*/6&=3A-B_*+O(r^{-\epsilon}),\\
      \dot Q_0-\dot A&=3(Q_0+Q_1)-6A+O(r^{-\epsilon}),\\
      \dot Q_1&=Q_0+3Q_1+2Q_2+2A+O(r^{-\epsilon}) .
 \end{aligned}
$$
因此取
$$
    Y=Q_0-A-Q_1+\tfrac83(A-B_*/6),\qquad
    Y_1=Q_1-(Q_0-A)/3-\tfrac43(A-B_*/6)
$$
就有
$$
 \boxed{\quad
    \dot Y=2(Q_0-Q_2)-\tfrac83 B_*+O(r^{-\epsilon}),\qquad
    \dot Y_1=2(Q_1+Q_2)+\tfrac43 B_*+O(r^{-\epsilon}).
 \quad}                                                             \tag{4}
$$
对数积分误差是 $O(M^{-\epsilon})$ 而非 $o(\log(N/M))$。

由固定模板和 (3)，
$$
 \begin{aligned}
   C_1(n)-C_3(n)&=\tfrac32 l_D^2(q_0-q_2)(n)+O(n^{-6-\epsilon}),\\
   V(n)&=\tfrac14 l_F^2(q_1+q_2)(\sqrt2 n)+O(n^{-6-\epsilon}),\\
   G(y)&=\tfrac12 l_F^2(q_1+q_2)(|y|)+O(|y|^{-6-\epsilon}).
 \end{aligned}                                                       \tag{5}
$$
第一行用[轴向 (7)](axis.md)的投影。后两行对每个交叉分量用两枚 $1/2$ 槽，$T_{12}$ 在斜向的纵横权各半；同时在切面上取两个 $T_{i3}$ 时正好各有一枚纵向、一枚横向。将 $F_{ij}$ 换成 $\bar F_{ij}$ 的费用为 $O(r^{-7})$，因为定长方格差的分离一阶位移也有这个上盖。给出一个不需要移动半格中心的证明。

以 $P$ 为四片平移平均，$\bar F=P F$。则
$$
          F=\sum_{k=0}^3(I-P)^k\bar F+(I-P)^4 F .
$$
末项是有限个四阶格差分之和，在半径 $r$ 外的条件上盖由[原格平移 (1)](translation.md)为 $C r^{-4}$。其余项由固定无迹模板给 $C r^{-3}$。取一阶差时可在支撑与半径 $r$ 之间迭代[原格平移 (3)](translation.md)，该式的末项在把差分移到平移窗以后，对每一平移先在半径 $c r$ 小盒给定外部，改用 $C r^{-3}$，选择收缩常数小于 $2^{-5}$。初值为固定有限模板，故给 $C r^{-4}$。另一端用 $C r^{-3}$ 即可。

## 求和

写 $I(a,b_1)=\int_a^{b_1} B_*(r)\,dr/r$。由 (3) 和一阶上盖，$I(M,N)=\mathcal S(M,N)+O(M^{-\epsilon})$。前两行由 (4)–(5) 给出更精确的值，
$$
 \begin{aligned}
  &l_D^2\left[2 I(M,N)+\tfrac34(Y(N)-Y(M))\right]+O(M^{-\epsilon}),\\
  &\frac{l_F^2}{32}\left[-\tfrac23 I(\sqrt2 M,\sqrt2 N)
                +\tfrac12(Y_1(\sqrt2 N)-Y_1(\sqrt2 M))\right]
                                                       +O(M^{-\epsilon}).
 \end{aligned}
$$
其中 $n^5 dn=r^5 dr/8$ 用于第二行，平移两端的固定倍率只改 $O(1)$。第三行按单位格胞换极坐标积分，带权核梯度 $O(r^{-3})$，内外圆弧的格胞误差和体积误差共 $O(1/M)$；主项为
$$
               \pi l_F^2[-\tfrac23 I(M,N)
                           +\tfrac12(Y_1(N)-Y_1(M))].
$$
最后一行用[横面 (3)](area.md)，固定高度平移改权只付 $O(1/M)$，再用 (3) 及三维格胞比较，有
$$
 \sum_{M\le n<N} n^3 S_D(n)=
       \frac{2\pi l_D^2}{4}\int_M^N t^3
                 \int_t^\infty r b(r)\,dr\,dt+O(M^{-\epsilon}).
$$
换序后 $[M,N]$ 上权是 $(r^4-M^4)/4$，更远处为 $(N^4-M^4)/4$。用 $|b|\lesssim r^{-6}$，两端修正各为 $O(1)$，得 (1)。

## 后果

由 $C_{\rm tr}(n,0)$ 的正转移性，$\mathcal S(M,\infty)<\infty$ 等价于 $\sum_j c_j^2<\infty$，$c_j$ 见[横面稿](area.md)。这就给全体实际切线无迹。故下列任意一项都足够，甚至只需从某个固定 $M$ 起在一列 $N\to\infty$ 上成立。

1. 两轴同一键差的第一行部分和有上盖。
2. 斜向两单位格面第二行部分和有下盖。
3. 整面两切向分量第三行部分和有下盖。

反向在 C 后，另用[速度稿第 3 项](speed.md)的候选得 $\sum_j c_j^2<\infty$，于是三行均双向有界。若 C 不成立，再用[07 选择](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)，则第一、四行趋于正无穷，第二、三行趋于负无穷。这些是原格固定/有号模板，不要求切线轨道自己的积分先有定义。若只得到 $\mathcal S(M,N)=o(\log N)$ 沿一列成立，至少有一条无迹磁切线，未由此排除稀疏非定常段。
