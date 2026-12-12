# 逆质量迹在真面外资料上的法向导数

任取一枚实际切线 $X$，令 $P$ 是高度零平面，$\xi=X_P$。本页采用[质量谱 (5)–(7)](../choice/comparison/mass.md)、[点插入 (1)](../local/point.md)和 07 的[半空间逆质量 (1)–(6)](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)及其上游候选输入。不假设尺度律。在真平面 Hilbert 空间 $L^2(\xi)$ 上写 $A$ 为正时间生成元，$p$ 为水平自伴动量，$M^2=A^2-|p|^2$。所有逆幂都限在相应真空波的正谱上。

## 结论

记 $f$ 为紧支光滑实面窗，$D$ 为面上任一与 $\operatorname{supp}f$ 隔正距的开集，允许无界或不连通。令 $P_D$ 表只给出 $D$ 处的面磁迹时的条件期望。置
$$
 U_h(f)=\int f(y)E[\Theta(y,h)\mid \xi]\,dy,\quad
 Q_h(f)=M^{-2}U_h(f),\quad V_h(f)=A^{-2}U_h(f),\qquad h>0 .
$$
这里 $dy$ 为二维 Lebesgue 测度。则在 $L^2(\xi_D)$ 中有
$$
 \begin{gathered}
 q_D(f)=\lim_{h\downarrow0}P_D Q_h(f),\qquad
 w_D(f)=\lim_{h\downarrow0}P_D\partial_h Q_h(f),\\
 \boxed{\quad P_D Q_h(f)=q_D(f)+h\,w_D(f)+O_{f,D}(h^2).\quad}          \tag{1}
 \end{gathered}
$$
其中 $\partial_h$ 按正高度取。对支在一固定紧集 $K$ 且 $\operatorname{dist}(K,D)>0$ 的 $f$，
$$
 \|q_D(f)\|_2\le C_{K,D}\|f\|_{L^2},\qquad
 \|w_D(f)\|_2\le C_{K,D}\|f\|_{H^1}.                               \tag{2}
$$
二者翻号偶、中心化，随 $D$ 缩小按条件期望投影。若 $D$ 与 $K$ 能由面内一条直线隔开且两侧都留正宽空带，则 $w_D(f)=0$。一般有
$$
 \boxed{\quad (\partial_t^2+\Delta_y)P_D Q_{|t|}(y)
       = P_D\Theta(y,t)+2\delta_0(t)w_D(y)
       \quad\text{于 } y\notin\overline D .\quad}                    \tag{3}
$$
等式按 $L^2(\xi_D)$ 值分布理解。右边第一项由点插入外代表给出，$\Delta_y$ 是平面二阶偏导数之和。故 $w_D$ 是把逆质量迹的真空波跨过所读平面时的全部分布缺陷。此处未断言有任意一侧的跨面算子。

## 逆能量项与有界修正

写 $B_h=Q_h-V_h$，则 $B_h=|p|^2 A^{-2}Q_h$。按质量谱稿 (7)，令 $k=|p|$、$E=\sqrt{M^2+k^2}$、$d\omega_f=|\widehat f(p)|^2 d^2p/(2\pi)^2$，则 $j=0,1$ 时
$$
       \|\partial_h^j B_h(f)\|_2^2
            =\frac12\int d\omega_f\int
                     e^{-2hE} k^4 E^{2j-5}\,d\rho_0(M)
            \le C\int k^{2j}\,d\omega_f .                           \tag{4}
$$
最后一项只用 $\rho_0([0,b])\le Cb$，先取 $M\le k$，其余作二幂分段。所有 $h$ 可用同一向量的谱乘子，故 $B_h(f)$ 及一阶导数在整面上均有强极限。常数对切线一致。高阶导数不能照用。

对任一 $F\in L^2(\xi_D)$，点插入在 $f$ 的整个支撑上给
$$
   |E[U_s(f) F]|
          \le C \|f\|_{L^1}(s+d)^{-3} E|F|,\qquad
             d=\operatorname{dist}(K,D)>0 .                       \tag{5}
$$
可取任一小于真实间隔的正 $d$。于是
$$
 P_D V_h(f)=\int_h^\infty (s-h)P_DU_s(f)\,ds,\qquad
 \partial_h P_DV_h(f)=-\int_h^\infty P_DU_s(f)\,ds
$$
在上确界范数延至 $h=0$。结合 (4) 得 (1) 中两项极限及 (2)。由谱演算在 $h>0$ 有
$$
           \partial_h^2 P_DQ_h(f)=P_DU_h(f)-P_DQ_h(\Delta f).
$$
两项在零点均连续，点插入一项用外端一致的导数估计。因此二阶导数有界，得 (1) 的余项。平面反射使 $P_D\Theta(y,t)$ 为 $t$ 的偶函数。对 $t>0$、$t<0$ 分别积分两次，恰余 (3) 中的跳项。紧支平面测试上有固定 Sobolev 阶数的上盖，故也可对 $t,y$ 的联合测试使用这一步。

## 直线分隔时零值

先取 $y\in K$，$F\in L^2(\xi_D)$。在三维中将面内分隔直线竖起作一枚分隔平面，取靠 $D$ 侧的一枚开半空间 $H$，仍与 $K$ 隔正距，且包含 $D$ 的三维开邻域。高为 $h>0$ 的点 $(y,h)$ 与 $D$ 又可按水平面分开。07 半空间稿 (1)、(4)、(5) 给
$$
            E[Q_h(y)F]=Q^H_{(y,h)}(F).
$$
确实可取高度 $h/2$ 的面先作真空波的投影，再用 $e^{-hA/2}$ 降至零层，$M^{-2}$ 与半群对易，恰给 $Q_h$。零层记录由任意薄邻域可读，故在这两个开半空间都可读取。右边随 $h$ 在零附近实解析，因所取的竖直分隔面不动且间距正。反射原平面保持 $F$ 不变且使 $h$ 反号，右边为偶函数，故导数为零。在 $K$ 上有共同间隔，积分后由 (1) 得 $w_D(f)=0$。也可作有限分割，使每个子窗分别与整个 $D$ 有上述分隔。特别在 $\operatorname{supp} f$ 与 $D$ 的闭凸包不交时结论成立。

## 与原真面噪声的关系

在未投影到 $D$ 时，由[远面稿 (1)](../choice/comparison/remote.md)的 $Y_h$，对上面同一 $f$ 有
$$
   \left\| Q_h(f)-
       \int f(y)(Y_h(y)-Y_1(y))\,dy \right\|_2\le C\|f\|_2,\quad
                                                            0<h\le1, \tag{6}
$$
此处常数允许依赖 $K$。确实 (4) 先换成 $V_h$。按[面片稿 (7) 后](../choice/comparison/patch.md)的局部展开，$E_h=Y_h-V_h$ 是尺度 $a=h,2h,\ldots$ 的局部中心化偶函数之和，单项支在半宽 $a$ 方片，范数至多 $Ca^{-1}(h/a)^\kappa$。平移协方差绝对积分由该稿 (3) 及近区上界至多 $C(h/a)^{2\kappa}$。按 Cauchy 先对两个平移窗积分，再按二幂求二次范数和，费用 $C\|f\|_2$。$Y_1$ 直接按上确界处理即可。

令 $J_h=(\pi/12)\int_h^1 s^5 b_X(s)\,ds$。若 $b_X(s)\ge c s^{-6}$ 于 $0<s\le1$，则按[独立白噪声 (1)](../choice/comparison/noise.md)，$Q_h(f)/\sqrt{J_h}$ 同原场联合趋于独立的平面白噪声。[迹积分较慢的分支](../choice/comparison/pressure.md)中若 $J_h/\log^2(2+|\log h|)\to\infty$，同样有边际高斯极限。没有由 (6) 传递固定参数的指数矩上盖。此处与 (1) 的区别在于 $P_D$ 只读远处磁迹，正距离分隔先于 $h\downarrow0$ 固定。

[两磁窗稿](segment.md)给 (3) 中 $w_D$ 的一类矩阵元。仍缺跨过任意包围形 $D$ 的零值证明。
