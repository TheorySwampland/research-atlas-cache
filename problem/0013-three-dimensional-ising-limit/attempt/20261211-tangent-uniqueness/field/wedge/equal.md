# 等高磁点绕中垂线转动

用[两枚磁点的光滑核 (4)–(5)](magnetic.md)、06 [线段分布 (1)](../../../20261211-c4-06-exterior-response/filter/segment.md)、t16w [内段解析 (1)](../../../20261211-conformal-locality/light/single.md)的候选输入。以下只在一枚真实切线上作局部计算。没有预设换面强导数存在。

## 判据

如两磁点稿，$H(s,t;Y,Z)=\ell(0)[u_s^Y u_t^Z]$ 是两枚正高度真面磁预测与逆质量迹的配对，按水平共同平移后的光滑核读。定义
$$
     A(s,r,b,c)=H\big(s,s;(-r,b),(r,c)\big),
          \qquad s,r>0,\quad b,c\in\mathbb R .
$$
在题定模型中，
$$
 \boxed{\quad
     \text{完整 C}\quad\Longleftrightarrow\quad
       (r\partial_s-s\partial_r)A(s,r,b,c)=0
       \quad\text{在每条实际切线上}.
 \quad}                                                            \tag{1}
$$
这里 $\partial_s$ 同时变化两槽。等式就是两磁点稿 (5) 仅在给定构形上的值，绕过原点的第二根横轴转动。它对高度与分离距离作一次比较。在 $b+c=0$ 处可以不作测试。**(1) 右边仍属待证。** 下面单独给出不依赖全体磁点换面的一条推导。

## 两端贴面

取装配点 $(0,w)$，真面上的两个磁点 $(0,Y),(0,Z)$，其中 $w\notin[Y,Z]$ 且 $Y\ne Z$。在这个开集内有分布极限
$$
     H(\epsilon,\epsilon;Y-w,Z-w)
       \longrightarrow Q\big((0,w);(0,Y),(0,Z)\big).
                                                                    \tag{2}
$$
$Q$ 是 06 稿的分离核。这里必须先在自由的平面参数上取分布极限。固定一点附近可取三份小横窗 $g,h,k$，使装配窗与两磁窗的凸包严格分开，两磁窗也彼此分开。左边的张量测试为
$$
           \ell(g)[u_\epsilon(h)u_\epsilon(k)],
              \qquad u_\epsilon(h)=P_\epsilon\xi_0(h).
$$
用[单面稿 (5)–(6)](current.md)及[两磁点稿 (3)](magnetic.md#由分离预测回到整个体窗)的八次矩插值。取 $0<\gamma<1/6$，以 $\ell_{\epsilon^2}(g)$ 代 $\ell(g)$ 的代价为 $O(\epsilon^\gamma)$。预测的四次范数与真面磁读数之差按某个正幂趋零，因条件期望缩短范数，锐面增量有该界。故改乘真面磁读数 $\xi_0(h)\xi_0(k)$ 只再多同一正幂乘 $O(\sqrt{\log(2/\epsilon)})$。

最后的配对是把装配点移到时间 $-\epsilon^2$ 后对两份真面磁读数作半空间取值。由 07 [半空间一致性 (1)–(5)](../../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)，可以固定一张法线沿水平的分界面，此时装配点到该面有共同正距。对磁窗先取沿时间的窄平均再以锐面增量收回，故极限恰是 (2) 右端的配对。以上上盖只用固定有限阶的窗半范数，固定小盒上对一般联合窗由加截断的 Fourier 张量级数得到。两边在 $w,Y,Z$ 同时平移下不变，故亦可先改用相对变量 $Y-w,Z-w$，对 $w$ 积一枚积分为一的小窗。由此 (2) 在 $w=0$ 时对两份自由横坐标成立。

## 从转动得到中垂线上的核

假定 (1) 右端。任取 $R>0$，$b+c\ne0$。转动守恒给
$$
       A(s,r,b,c)
            =A\big(\epsilon,\sqrt{R^2-\epsilon^2},b,c\big),
            \qquad s^2+r^2=R^2,\quad 0<\epsilon<R .
$$
对两份横向坐标同时施以角 $\varphi$ 的二维转动 $U_\varphi$。映射
$$
 (R,b,c,\varphi)\longmapsto
  \left(
     U_\varphi(-\sqrt{R^2-\epsilon^2},b),
     U_\varphi( \sqrt{R^2-\epsilon^2},c)
  \right)
$$
在 $\epsilon=0$ 的 Jacobian 绝对值为 $|b+c|$，故在任意指定参数的小邻域为局部微分同胚，且局部逆随 $\epsilon$ 光滑。原点不在线段上。用 (2) 作变量替换，测试的变化在光滑拓扑中趋零，所需共同阶上盖见上一节。水平转动不改变 $H$ 或 $Q$。因此得到的是两个光滑函数的相等
$$
    A(s,r,b,c)=Q\big(0;(0,-R,b),(0,R,c)\big),
         \qquad R=\sqrt{s^2+r^2},\quad b+c\ne0 .                    \tag{3}
$$
在这一步之前不能把 $c=b$ 代入 (2)，因为少了一维自由测试。

在 (3) 中取 $s=r=R/\sqrt2$ 和 $c=b$。沿垂直于线段的单位向量 $n$，用 $e$ 表示线段方向，得
$$
         b\longmapsto Q(bn;-Re,Re)
           \quad (b\ne0)
         \quad\text{有关于 }(R,b)\text{ 的光滑偶延拓}.                 \tag{4}
$$
这里平移及一次反射都保持分离核。延拓直接取 (3) 左端。只在中点用到了正高度核的光滑性。

## 中垂线消去所有内段系数

在线段中点的轴坐标 $v$ 写
$$
           L(R,v)=\Lambda_a(2R,R+v).
$$
它在 $|v|<R$ 实解析且为 $v$ 的偶函数，分别由 t16w 内段公式和交换二磁点。06 稿 (1) 在位置 $x$ 的小球内给
$$
         \Delta_x Q(x;-Re,Re)
            = S(x,R)+\int L(R,v)\delta_{ve}(x)\,dv,                \tag{5}
$$
$S$ 为分离的迹插入，光滑。此式对 $R$ 仍按分布读。由同时平移和转动不变性，可将 06 的联合测试先改到中心、长度和方向，在一片光滑方向标架中转回同一 $e$。体积因子在两端相同，$R>0$ 处可除去。

固定任意小长度紧段 $I\Subset(0,\infty)$，用 $\psi\in C_c^\infty(I^\circ)$ 对 $R$ 平均。取 $v$ 上光滑偶截断 $\eta$，支在 $|v|<\inf I$，在零附近为一。按三维 Newton 基本解，平均的 $Q$ 扣去
$$
       -\frac1{4\pi}\int
           \frac{\eta(v)\int\psi(R)L(R,v)\,dR}{|x-ve|}\,dv
                                                                    \tag{6}
$$
在零附近只有光滑的 Laplace 源，由局部椭圆正则性为光滑函数。这里先作长度平均，使正则性只关于 $x$ 即可。由 (4)，(6) 在 $x=bn$ 上也必须有光滑偶延拓。

若 $F(v)=\int\psi(R)L(R,v)\,dR$ 在零的首个非零导数为 $2m$ 阶，令 $q=b^2>0$。把 (6) 限制到中垂线，再对 $q$ 作 $m$ 次微分，得到非零常数乘
$$
                    \int\frac{\eta(v)F(v)}{(v^2+q)^{m+1/2}}\,dv .
$$
它在 $q\downarrow0$ 时对数发散，因为 $F(v)=c v^{2m}+O(v^{2m+2})$，$c\ne0$。但光滑偶函数改用 $q=b^2$ 后的每个固定阶导数在零附近有界，由带余项的 Taylor 展开即见。这也包括 $m=0$。故任意 $\psi$ 平均后的各阶导数全零。由连续性，对每个 $R$ 都有 $\partial_v^jL(R,0)=0$，解析性使 $L(R,v)$ 在整条开线段上消失。

对所有实际切线使用 t16w [内段选择 (1)](../../../20261211-conformal-locality/light/selection.md)即得完整 C。反向若 C 成立，各切线有尺度律，逆质量迹为零，从而 (1) 右端成立。
