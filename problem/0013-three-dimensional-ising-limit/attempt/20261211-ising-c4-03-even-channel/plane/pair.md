# 分离面片上两枚边界通量的条件协方差

这里考察 [弱接触稿](contact.md) 留下的真空乘法项。与单端结论不同，两个插入都趋向同一张面。采用 t13t 的 [两试验符号表 (3)–(6)](../../20261211-conformal-locality/choice/comparison/sign.md)、[单端偶块 (1)–(2)](../../20261211-conformal-locality/choice/comparison/block.md)、[边界通量](../../20261211-conformal-locality/choice/comparison/flux.md) 与其中的候选输入。状态为条件证明。

## 结论

$F,G$ 为平面上的实光滑紧支权，两者闭支撑相距严格正。$t,s>0$，记
$$
 \begin{split}
       U_i(F,t)&=\int F(x)E[T_{3i}(x,t)\mid \xi]\,d^2x,\\
       C_{ij}(F,G;t,s)&=\iint F(x)G(y)
          \Gamma_\xi(T_{3i}(x,t),T_{3j}(y,s))\,d^2x\,d^2y ,
 \end{split}
$$
其中 $i,j\in\{1,2,3\}$。$\xi$ 是实际磁切线的一张水平真面迹。所有配对用分离壳代表，$\Gamma_\xi$ 为给定整面后的条件协方差。则有 $C_{ij}(F,G)\in L^2(\pi)$ 使
$$
 \boxed{\qquad
      \|C_{ij}(F,G;t,s)-C_{ij}(F,G)\|_2
                            \le C_{F,G}(t^\kappa+s^\kappa) .
      \qquad}                                                       \tag{1}
$$
正幂 $\kappa$ 可取 [偶块稿](../../20261211-conformal-locality/choice/comparison/block.md) 的指数。取 $i=3$ 时还可在第一端先作一次 $\partial_t$，取 $j=3$ 时可在第二端先作一次 $\partial_s$，允许同时使用。所得边界值由各端的分离守恒式确定。尤其
$$
 \boxed{\quad
   \lim_{s\downarrow0}\mathcal R_i(F) U_j(G,s)
       = C_{ij}(F,G)
       = \lim_{t\downarrow0}\mathcal R_j(G) U_i(F,t)
                  \quad\text{于 }L^2(\pi).\quad}                    \tag{2}
$$
两侧误差分别为 $O_{F,G}(s^\kappa)$、$O_{F,G}(t^\kappa)$。式 (2) 的两个算子在正高度真空预测上有定义。它不要求先对 $U_j(G,s)$ 取二次极限。法向分量本身可能有对数方差发散，见 [质量谱 (1)–(2)](../../20261211-conformal-locality/choice/comparison/mass.md)。

## 两端大小可以不同的偶块

先在三维临界原格证明。平面上的两组点 $v\in I$ 和 $w\in J$ 各在直径至多 $C_0 L$ 的区域内，两组相距至少 $L$。第一组内部 $r$ 分离，第二组内部 $q$ 分离。$A_v,B_w$ 为上确界至多一的全翻号偶函数，分别读相应点为中心、半宽 $C_1 r,C_1 q$ 的闭上半盒，$1\le r,q\le c L$，$c$ 足够小。任取确定性 $|a_{vw}|\le1$，有
$$
    \left\|\sum_{v,w}a_{vw}\Gamma_\xi(A_v,B_w)\right\|_2
                       \le C(r/L)^\kappa(q/L)^\kappa.               \tag{3}
$$
这是 [符号稿](../../20261211-conformal-locality/choice/comparison/sign.md) 两端单站和 [偶块稿](../../20261211-conformal-locality/choice/comparison/block.md) 任意一端小块的合用。以下给出所用的多端步骤，特别注意不能把给定面的一阶界平方来证明 (3)。

设 $v,v'\in I,w,w'\in J$，记 $d=r\vee\min(L,|v-v'|_\infty)$，$e=q\vee\min(L,|w-w'|_\infty)$，$p=1+\kappa$。我们使用
$$
 \begin{split}
   &\left|E_\pi[\Gamma_\xi(A_v,B_w)
                              \Gamma_\xi(A_{v'},B_{w'})]\right|\\
   &\hspace{8mm}\le C(r/L)^{2p}(q/L)^{2p}
                             (r/d)^{2+\kappa}(q/e)^{2+\kappa}.       \tag{4}
 \end{split}
$$

给定面后独立做两个试验，各取两份上半空间样本。第一份试验读 $v,w$，第二份读 $v',w'$。每枚协方差等于
$$
       \tfrac12 E_\xi\big[A_v^- B_w^-
               {\bf1}_{\{Q_{C_1r}^+(v)\leftrightarrow_D Q_{C_1q}^+(w)\}}\big],
$$
另一试验同理。$A^-$ 表两样本读数之差，$D$ 为分歧域的实簇。无连通时交换碰第一盒的全部分歧簇只改变 $A^-$ 的符号。给定面后两试验的配分仍是 [符号稿 (3)](../../20261211-conformal-locality/choice/comparison/sign.md) 的同一权。

就每枚标签写 $a=r$ 或 $q$，对应的邻距写 $l=d$ 或 $e$。在另一试验对该标签作孔半径 $\rho$ 的避让望远镜，半径从 $C_2a$ 到 $l/100$ 按二幂取值，最小档为无限制。对本端试验在半宽 $\rho/4$ 的小盒中再作 $D,E$ 折叠，按与起始盒相交的所有 $E$ 实簇达到的最大距离分成 $b$ 档，从 $C_2a$ 到 $\rho$ 的固定小倍。两档取舍与 [偶块稿](../../20261211-conformal-locality/choice/comparison/block.md) 相同。过短区段只取一档，不作翻号。$C_2$ 取决于 $C_1$。

当所用 $E$ 簇全在本端孔内时，同时翻转全部这些簇。起始块内两样本变成 $(-\tau,-\sigma)$，平面也反号，故由偶性，差读数只改变符号。另一端读数不变，另一试验的有号连接指标在该孔内不读资料。四个标签上可用的翻号小盒两两分离。各盒积分掉另一试验的内部自旋，给出实键与剩余记录。由 [符号稿 (4)–(6)](../../20261211-conformal-locality/choice/comparison/sign.md) 的混合配分差，所有可翻标签**同时**得到 $\prod (b/\rho)^p$ 费用。这里每次改变的平面区域在半径 $O(b)$ 内，局部配分比只依赖该区域，故该稿对任意子集翻号后的乘积公式仍适用。各 $A^-,B^-$ 的绝对值不变，末档用常数。

余下必要事件逐标签支付。
* 本端在 $b$ 内的 $D,E$ 两臂费用至多 $C(a/b)(g_b/g_a)^2$，这是 [偶块稿](../../20261211-conformal-locality/choice/comparison/block.md) 的双域反向关联步骤。四枚这样的事件可用局部面记录的非负上盖，按分离相对表逐个支付。邻距过小时不设两臂事件，$b\asymp a$。
* 本端 $D$ 从 $b$ 到 $l$ 再到 $L$，分别支付 $C(b/l)^p$ 和 $C(l/L)^p$。另一试验的避让差非零时，须在本标签由 $\rho$ 到 $l$ 有另一条 $D$ 臂，支付 $C(\rho/l)^p$。固定倍数以下的环带取平凡界。这些是给定共同平面、分离环带的必要穿越。若 $l\ll L$，同一试验在两枚近邻标签处的短环带限于各自 $l/10$ 以内，自身的长环带从 $4l$ 到 $L/8$，故不会重复计费。两组之间离开 $L$，一组内至多两枚标签，两个不同的邻距 $d,e$ 无须比较。

故每枚标签的费用至多
$$
        C\left(\frac b\rho\frac b l\frac l L\frac\rho l\right)^p
            \frac a b\left(\frac{g_b}{g_a}\right)^2
       \le C(a/L)^p(a/l)^p(b/a)^{2p-1-2\alpha}.
$$
因 $2p-1-2\alpha<0$，先求 $b$ 的二幂和，再将 $\rho$ 的对数档数吸入 $(l/a)^{\kappa/2}$，得 (4)。固定 $v,w$ 时对 $v',w'$ 求和只付常数，因 $2+\kappa>2$。再付 $C(L/r)^2(L/q)^2$ 枚 $v,w$ 的计数，开平方即得 (3)。

## 到达边界

固定支撑后所有小高度都远小于两端的间距，缩放固定长度令 $L$ 为常数量级。按 [整面强收敛](../../20261211-tangent-uniqueness/fk/sharp.md) 将 (3) 传到同一切线，只需每次固定有限位置表，先对有界连续柱函数，再以等上界二次逼近。两组可取略小于各自分离距离的格距阈值，使取整后还满足所需间距。点插入用正高度分离壳，局部代表取全翻号偶部。

以 $D_{ab,cd}(F,G;t,s)$ 表 $C_{ij}$ 的两个应力分量换为 $T_{ab},T_{cd}$ 的版本。将水平支撑分成边长为各自高度固定小倍的格，按 [点插入](../../20261211-conformal-locality/local/point.md) 在每格外作共同壳代表。乘权并积分后单格上界为 $C_F/t,C_G/s$，可按固定颜色分为间距足够的组。由 (3) 得
$$
             \|D_{ab,cd}(F,G;t,s)\|_2
                          \le C_{F,G}\, t^{\kappa-1}s^{\kappa-1}.
                                                                    \tag{5}
$$
每一项均按两个独立壳取条件均值，只有算协方差的联合项使用同一份上半空间记录。这样定义与点插入配对一致，因为两壳分离且离面正距。任何固定正高度区间内，各高度导数可按同一壳预测求得。

守恒逐项适用。对条件矩的线性项，将其与任意有界面测试配对即可。对两个条件均值的乘积，另一个因子本身也是面测试。因此
$$
 \begin{split}
     \partial_t C_{ij}
       &=\sum_{a=1}^2 D_{ai,3j}(\partial_a F,G;t,s),\\
     \partial_t\partial_s C_{ij}
       &=\sum_{a,b=1}^2 D_{ai,bj}(\partial_a F,\partial_b G;t,s).
 \end{split}                                                       \tag{6}
$$
以一对固定的充分小高度 $t_0,s_0$ 为起点。$C_{ij}(t,s)$ 是起点值、两条边上的单次导数积分与整个矩形上的混合导数积分之和。按 (5)，这些二次空间积分均绝对收敛至坐标轴，差额至多 $C_{F,G}(t^\kappa+s^\kappa)$，即 (1)。若 $i=3$，对第一端先求导，$D_{a3,3j}=C_{aj}$ 仍满足同一结论。第二端相同。特别有
$$
     \partial_t C_{3j}|_{(0,0)}
             =\sum_a C_{aj}(\partial_a F,G),\qquad
     \partial_t\partial_s C_{33}|_{(0,0)}
             =\sum_{a,b} C_{ab}(\partial_a F,\partial_b G).
$$
固定 $s>0$ 后，第二端点先用离面正距的共同壳积分，第一端直接适用 [法向与切向通量 (1)](../../20261211-conformal-locality/choice/comparison/flux.md)。固定高度下有限和逼近及同一壳上界保证这是一枚有界正高度读数。交换两端得到 (2)。

## 均值及真空乘法项

$\eta_3=1,\eta_1=\eta_2=-1$。由反射，先在正高度取期望，两个真空预测的配对就是将第二个应力插入反射到负侧后的配对。两端水平分离，故
$$
 E C_{ij}(F,G)
  =(1-\eta_j)\iint F(x)G(y)
         \langle T_{3i}(x,0)T_{3j}(y,0)\rangle\,d^2x\,d^2y .        \tag{7}
$$
因此只要有一个法向分量，均值即为零，混合时这是镜像奇性。对任一固定正高度有界读数 $K$，法向对称性还给
$$
 \lim_{s\downarrow0}\langle U_j(G,s),\mathcal R_3(F)u_K\rangle
               =E[u_K C_{3j}(F,G)] .
                                                                    \tag{8}
$$
其绝对值由 $C_{F,G}\|u_K\|_2$ 上盖，且收敛误差也有同样的 $\|u_K\|_2$ 因子。对 $i=3$ 而言，$\mathcal R_3(F)$ 的作用因而能先用于一枚远处的真空扣项。

这里处理的是两个闭支撑互隔正距的面权。靠近对角时 (5) 的常数依赖间距。即使 (7) 在分离域为零，(1) 给出的随机变量可以非零。尚未从这种边界交换推出迹消失。
