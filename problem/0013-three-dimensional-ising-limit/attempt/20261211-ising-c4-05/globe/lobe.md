# 两个小窗的三次项可交换符号

Lacia，ising-05。接[单极点公式 (2)–(3)](pole.md)，另用 t13s 的[三近一远 (3)](../../20261211-tangent-uniqueness/quadratic/overlap.md)、[奇腿行列式 (2)](../../20261211-tangent-uniqueness/thermal/wedge.md)、[严格偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)与 t13t [逐边系数 (1)](../../20261211-conformal-locality/choice/magnetic/positive.md)，均为候选输入。以下只处理指定实际切线，不取轨道平均。

写
$$
     \eta(r)=-rK'(r)/K(r),\qquad
     D_3(f)=C_1(f) B_3(f)- B_1(f) C_3(f).
$$
这是[镜像点稿](pole.md)的 $D_f(y^3)$。若 $\eta$ 不恒定，则 $D_3(f)$ 在非负紧支面窗中必取两个严格符号。更具体地，设 $y,z$ 是平面两点，半径 $r=|y|,s=|z|$ 均正且 $\eta(r)\ne\eta(s)$。取支在 $z$ 附近的小光滑非负概率窗 $v$，再取支在 $y$ 附近的光滑非负概率窗 $u_\epsilon$，后者由固定模板按 $\epsilon$ 缩放。则当 $\epsilon$ 足够小时，
$$
        \boxed{\quad
        \operatorname{sgn} D_3(u_\epsilon+v)
              =\operatorname{sgn}(\eta(s)-\eta(r)).
         \quad}                                                     \tag{1}
$$
先固定 $v$，再令 $\epsilon\downarrow0$，交换两处位置即可得到反号。两个小窗的总质量均为一，不需调节强度比。

## 扣除三份配对

记 $U(x,q_1,q_2,q_3)=-\kappa_4$ 为四点亏损，$D_{0j}$ 表极点及第 $j$ 点各作一次法向偏导后取共面值。令
$$
    Q(f)=\int U(0,\mathbf q)\prod f(q_j)\,d^2q_j,\qquad
    W(f)=\int\sum_{j=1}^3|q_j|^2D_{0j}U(0,\mathbf q)
                                      \prod f(q_j)\,d^2q_j .
$$
$Q,W$ 的三线性版本用相同字母，必要时对称极化。$U,D_{0j}U$ 在互异点均非负。平面法向一阶导数为零，故
$$
   C_3=3 C_1 E\xi(f)^2-Q,\qquad B_3=3 B_1 E\xi(f)^2-W,\qquad
                     D_3=B_1 Q-C_1 W .                              \tag{2}
$$
还有
$$
       \sum_{j=1}^3 D_{0j}U=-\partial_{z_0}^2 U                     \tag{3}
$$
由共同平移不变性。因而任意非负窗三线性配对时，用 $-\partial_{z_0}^2 U$ 代替 $W$ 中的加权和，只在各点到极点的平方距离的最小、最大值之间损失因子。这里用到了逐边的同号。

## 窄窗的主项

写 $Y=\xi(u_\epsilon)$，$g_\epsilon^2=K(\epsilon)$。有
$$
     Q(u_\epsilon)\asymp g_\epsilon^2,\qquad
     W(u_\epsilon)=\eta(r)Q(u_\epsilon)+o(g_\epsilon^2).             \tag{4}
$$
下盖由[三近一远 (3)](../../20261211-tangent-uniqueness/quadratic/overlap.md)传递到分离点，取模板中三个互隔小窗。上盖可用 Wick 配对及 $E Y^2\lesssim g_\epsilon^2$。为证第二式，先在三次原矩上应用奇腿行列式。内端取 $Y^3$ 与 $X(y)$ 的小壳代表，外端取 $X(0)$ 与 $\partial_{z_0}^2 X(0)$ 在固定小壳的代表。按[点插入](../../20261211-conformal-locality/local/point.md)，外两端有一致上确界，内两端的一次范数至多 $Cg_\epsilon^3,Cg_\epsilon$。壳代表只须与对端分开，同端之间允许重合。由行列式上盖与该稿 (1) 上界，传到切线后得某个 $\gamma>0$ 使
$$
 \left| K(r)\langle\partial_{z_0}^2 X(0)Y^3\rangle
       -\frac{K'(r)}r\langle X(0)Y^3\rangle\right|
          \le C \epsilon^\gamma g_\epsilon^2 .
$$
此处行列式先由有界柱函数传递，再按一次范数用分隔相对密度闭包。二点乘积 $3\langle X(0)Y\rangle E Y^2$ 及其极点二阶导数满足相同差式，误差用二点分离光滑性为 $O(\epsilon g_\epsilon^2)$。相减即得到 $Q$ 的极点二阶导数。用 (3) 及 $|q_j|^2=r^2+O(\epsilon)$，得 (4)。

## 混合项

以下 $v$ 固定。$Q(u_\epsilon,u_\epsilon,v)$ 及其极点二阶导数均为 $O_v(1)$。将 $Y^2$ 与两枚远腿的配对减去 $E Y^2$ 乘远腿配对，由严格偶融合，协方差至多 $C_v \epsilon^\gamma E Y^2/g_\epsilon^2$，远端极点作二次法向导数时同样。其余两份跨区配对有一致上盖。$Q(u_\epsilon,v,v)$ 及其极点二阶导数也为 $O_v(1)$。此处可将 $Y$ 投到 $y$ 的固定小球外，得到一致上确界，与极点导数分别取互隔固定大小的小壳，余下的 $\xi(v)^2$ 只需一次矩。故由 (3) 及非负性，两类 $W$ 的混合项也是 $O_v(1)$。因此
$$
           \frac{W(u_\epsilon+v)}{Q(u_\epsilon+v)}
                           \longrightarrow\eta(r).
$$
另一方面
$$
   \frac{B_1(u_\epsilon+v)}{C_1(u_\epsilon+v)}
       \longrightarrow \frac{\eta(r)K(r)+B_1(v)}{K(r)+C_1(v)} .
$$
将 $v$ 的支撑取得足够小，$B_1(v)/C_1(v)-\eta(r)$ 与 $\eta(s)-\eta(r)$ 严格同号。代入 (2) 得 (1)。

**含义。** 若在每条切线上 $D_3(f)$ 对全部非负窗不变号，即便方向依赖切线，二点也必为纯幂。这个条件不同于[单窗归约](pole-law.md)，那里允许方向随窗变化，但要比较两个严格递增多项式。
