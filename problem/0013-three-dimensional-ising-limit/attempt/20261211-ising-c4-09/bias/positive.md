# 两个非负实源的一侧比较

Lacia，`ising-c4-09/bias`。依[原站稿 (1)–(3)](station.md)、[逐腿稿 (2)–(3)](mark.md)、10 端[单面磁荷 (1)–(4)](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)及[首次退出 (1)](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md)的候选前提。双法向的一个短对另用 t13s [镜奇首项 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)、[热严格上幂](../../20261211-tangent-uniqueness/thermal/wedge.md)和[短对 (3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)。与[两环互换](cycle.md)不同，此处**交换两枚窗不翻转不等号**。还未证明题定模型上的单向比较。

## 只取正实场

固定任一实际切线，以面二点 $K(1)=1$ 归一。磁荷仍按 $\mathcal L_X X(f)=\int f$ 标定。$h$ 为真面上的光滑非负非零紧支窗，先要求支撑与原点分离。$Z_h=E e^{X(h)}$，$Q_h=\mathcal L_X(e^{X(h)})/Z_h$。记单层原点的三个数
$$
     m_h=E_h X(0),\qquad b_h=D_0 Q_h,\qquad
               n_h=\frac{M_0(e^{\Sigma(h)})}{Z_h},
$$
$M_0$ 为上引原站稿的单端法向删图标记，$b_h$ 是原点对远端的连通二点除原二点。写 $T_z$ 为分离插入中的法向一阶导数，定义
$$
 \begin{aligned}
   C_h(z)&= E_h[T_0 T_z],\\
   v_h&=\tfrac12\int |z|^2 h(z) C_h(z)\,d^2z,\\
   u_h&=\tfrac12\int |z|^2 h(z)
                  \left[Q_h C_h(z)-
                     \mathcal L_X(T_0T_z e^{X(h)})/Z_h\right]d^2z,\\
   q_h&=n_h-b_h,\qquad
   s_h=2Q_h m_h-q_h,\qquad w_h=2Q_h v_h-u_h .
 \end{aligned}                                                       \tag{1}
$$
按 t13v [正面源 (2)](../../20261211-ising-kac-fold/generator/profile.md)，$v_h$ 就是 $E_h V_X(0)$ 的密度。各式中的远腿及其分母均按**无源**长距二点标定。由 GKS、单流删除及完整图 Wick，
$$
  n_h\le1,\quad b_h\ge1-Q_h m_h,\quad
     s_h\ge Q_h m_h>0,\qquad 0\le u_h\le Q_h v_h,\quad w_h>0 .
                                                                    \tag{2}
$$
确实 $Z_h$ 在删图时不增，每个删图的非负场磁化不大于完整图，故 $0\le\mathcal L_X(T_0 T_z e^{X(h)})/Z_h\le Q_h C_h(z)$。磁化、磁荷和双法向核的严格性只须在未除配分的正展开中保留最低项。两枚真实面点在非负场下的原矩不小于其零场二点，得 $b_h$ 下盖。

有以下判据。只需存在一个固定 $\epsilon>0$，在全部实际切线上对**任意位置和支撑大小**的非负源 $h,k$ 都成立，允许将质量和一致范数都限制为小于 $\epsilon$。
$$
 \boxed{\qquad
             \text{Comparator C}
       \quad\Longleftrightarrow\quad
                  u_h s_k\ \le\ q_h w_k .
       \qquad}                                                       \tag{3}
$$
也可以把所有 $\le$ 比较方向统一改成 $\ge$，即在 (3) 右端只要求反方向。没有对 $q_h$ 预设正下界。$k$ 甚至只须取任意位置的极弱小圆盘窗，见 (6)。

## 两张正的副本权

在面上令
$$
          H_h^-=\cosh (X-Y)(h)/Z_h^2,\qquad
          H_h^+=\cosh (X+Y)(h)/Z_h^2 .
$$
上引原站稿的 $O_X,M_X,N_X,B_X$ 在这两个测试上照用，$B_X$ 中的导数始终对**第一层**取。独立性和翻号直接给
$$
 \begin{array}{c|cccc}
        &O_X & M_X & N_X & B_X\\ \hline
 H_h^-  & 1 & b_h & n_h & u_h\\
 H_h^+  & 1 & b_h+2Q_h m_h & n_h & -w_h
 \end{array}                                                         \tag{4}
$$
例如 $M_X=\mathcal L_X E_Y[S(0)\,\cdot\,]$。第一层远磁荷落在原点和指数的乘积上给 $b_h+Q_h m_h$，第二层原点给 $\pm Q_h m_h$。$B_X$ 的两种符号来自第二层远磁荷的正负。所有展开只需固定窗的 Wick 与删图上盖。原格的单圈式用实指数同样成立，因[原站稿 (7)](station.md#去掉双腿碰撞)的上盖对任意固定实强度绝对可和。若 $q_h>0$，则 $s_k H_h^-+q_h H_k^+$ 为正读数，$N_X=M_X$，所需的 (3) 恰为该读数的 $B_X\le0$。若 $q_h\le0$，仍按乘积不等式 (3) 检验。

若 C 成立，逐腿稿的反向论证给 $V_X=\Delta X$，$-rK'(r)/(2K(r))=\Delta$。用[逐腿稿 (2)](mark.md)在 $H^\pm$ 上的同一分槽法，得 $u_h=\Delta q_h,\ w_h=\Delta s_h$。此处只须交换两层不变，求导在第一层。原点固定可先用位置磨光再取极限，指数下碰撞只付可积二点。于是 (3) 取等。

## 接近一枚源点

写 $\alpha(r)=-r K'(r)/(2K(r))$。取 $y\ne0$，$r=|y|$，$\rho_{\delta,y}$ 为以 $y$ 为心的宽 $\delta$ 光滑非负面概率窗。对 $h=t\rho_{\delta,y}$，先送 $t\downarrow0$ 再送 $\delta\downarrow0$，有
$$
 \boxed{\quad
      \lim_{\delta\downarrow0}\lim_{t\downarrow0}
           t^{-2}(q_h,s_h,u_h,w_h)
           = K(r)\big(1,1,\alpha(r),\alpha(r)\big).
        \quad}                                                       \tag{5}
$$
一次项直接给 $Q_h/t\to1$、$m_h/t\to K(r)$、$v_h/t\to -rK'(r)/2$，后两项指顺次极限。$b_h$ 的二次项为
$$
       \tfrac12\mathcal L_X\big[X(0)
                        (X(\rho)^2-E X(\rho)^2)\big]-E X(0) X(\rho)
                   \longrightarrow -K(r)
$$
其中 $\rho=\rho_{\delta,y}$。$n_h$ 的二次项为 $M_0(\Sigma(\rho)^2-E X(\rho)^2)/2$，趋零。两项的中心化平方都用上引短对稿 (3)。对于 $M_0$ 的配对，可在原格先把法向远端泛函放到固定大外壳上，用[原站稿 (4)](station.md#单格法向差分)把 $T_0$ 投到自己不碰 $y$ 的小壳。两份壳权的单位相消，故对 $y$ 的小邻域外测试有固定上界。格距先送零，所得结论一致于短对距离。面积积分对碰撞带用完整图 Wick 上盖。

$u_h$ 的二次项第一部分趋于 $-rK'(r)/2$，另一部分要用
$$
                 \mathcal L_X[T_0T_z X(x)]
                         =O_y(|x-z|^\eta),\qquad \eta>0,
                         \quad z,x\to y,\ z\ne x .
$$
在原格上取 $d=|x-z|$，两枚近腿分投到半径约 $d/8$ 的壳。以切线磁单位和物理长度计，$T_z$ 的上界为 $C g(d)/d$，$X(x)$ 为 $C g(d)$，$g(d)^2=K(d)$。乘积为翻号偶、镜奇，按[镜奇首项 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)的热行，投到不碰原点的固定尺度 $d_0$ 的壳时，多一个 $C_y d P(dR,d_0R)$。这里 $P$ 为热双臂比，用[热准乘 (2)](../../20261211-tangent-uniqueness/thermal/product.md)将热行两端的单位之比换出。按[短对稿 (3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)证明中同一严格上幂，$g(d)^2 P(dR,d_0R)\le C_y d^\eta$，可先取格上极限。$T_0$ 和磁远端照前段用固定壳。故该配对在 $x,z$ 对两份 $\rho$ 积分后也趋零，得 (5)。这里并未把某个删图的逐点磁化直接设为零。

## 分离斜率与实际选择

在 (3) 中仅令 $k=t\rho_{\delta,y}$ 逐次趋于一枚点源，得
$$
              \boxed{\quad u_h\le \alpha(r) q_h
                             \qquad(r>0).\quad}                     \tag{6}
$$
再令 $h$ 逐次趋于距离 $s$ 的点源，得 $\alpha(s)\le\alpha(r)$ 对全部 $s,r>0$。交换半径后每条切线的二点都是 $K(r)=r^{-2\Delta_X}$。逆向比较同样强制这一点。因此甚至单独 (6) 亦与 C 等价。$\Delta_X$ 对切线连续，因为可由 $K(2)$ 读取。沿每条轨道，二点单位下的伸缩恰为
$$
                    T_s X=e^{\Delta_X s}X(e^s\,\cdot).
$$

取质量与一致范数均小于 $\epsilon$ 的非负光滑窗 $h$。在 (6) 里平移根到 $z$，以 $h(z)$ 积分。虽然先要求根与支撑分离，但可对每个 $z$ 在源上挖去半径 $\delta$ 小盘再送零，窗口大小及质量上界不增。$O_X,M_X,N_X,B_X$ 各位置配对的传递由[两环稿](cycle.md)所用的可积包络及指数绝对和保证。对 $G(D)=\sinh D(h)$，$\nabla_zG=h(z)\cosh D(h)$，由 (4) 和[精确梯度 (3)](mark.md)，得
$$
         b_X(G)\le\Delta_X[p_X(G)-d_X(G)] .
$$
因此对这样一枚固定 $h$，在每条轨道上
$$
             \left.\frac d{ds}\right|_{0} Q_{T_sX}(h)
                 =\frac{b_X(G)-\Delta_X(p_X(G)-d_X(G))}{Z_h^2}
                 \le0 .                                             \tag{7}
$$
这里 $Q_{T_sX}(h)$ 表新场律的远磁荷。由[单面磁荷 (3)](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)及换单位公式即得。每一时刻都直接对新场律和同一枚小窗检验，故不需要把变形后的源范数控制在原场的小球。

取这些小窗的可数稠密表 $h_i$，令 $d_0(X)=-\sum_{i\ge1}2^{-i}Q_X(h_i)$。按非负源 GHS 和零点一阶系数，$0\le Q_X(h_i)\le\int h_i<\epsilon$，所以 $d_0$ 连续。可按固定紧支逐次取稠密表，另可用 $0\le D_z Q\le1$ 给 $L^1$ 连续性。由 (7)，$d_0$ 沿每条轨道非减。若其在一条完整轨道上恒定，则各个 $Q(h_i)$ 均恒定，单面磁荷稿的小源恢复给出整条轨道固定。紧性和完整轨道不变性使每个正负向聚点都是固定点，因为 $d_0$ 在两端聚点集上分别恒定。每条非固定轨道两端的 $d_0$ 值严格分离。现在可按[首次退出判据 (1)](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md)得 C，归一化从轴距一换回参考体窗方差一是连续共轭。若 (3) 或 (6) 统一反向，改取 $-d_0$ 即可。

综上，C 失败迫使两侧都各有实际切线和小正窗产生严格反向例，允许两侧的切线不同。该结论还没有提供任何一侧的普遍比较。
