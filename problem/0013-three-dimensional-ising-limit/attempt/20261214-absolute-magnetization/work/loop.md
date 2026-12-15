# 两条平直边使圆帽处的首斜率完全抵消

接[单直边闭环](turning.md)。下面保留其平面原格和平均约定，改变前、后两端的构造。所有式子先在同一格距使用。设 $N$ 是长度单位，$R,r$ 与 $N$ 可比，$1/2\le R/r\le2$，选
$$
         0<l<\min(R,r)/32,\qquad B=R+2r .
$$
$R$ 是内圆半径，$r$ 是活动端帽的半径。此处**不**取 $B=r+\sqrt{(R+r)^2+l^2}$。为消掉整份直扫的首斜率，需要允许活动端略微伸出外圆。

## 从一端到另一端

置 $O=(0,R)$，在 $O$ 处取从向下射线逆时针量的极角 $\varphi$，半径为 $\rho$。给定 $0<t\le3\pi/2$，先画出
$$
               R<\rho<B,\qquad -t<\varphi<0.
$$
沿右端从 $(0,0)$ 至 $(0,-2r)$ 的线段，向右接长 $l$、宽 $2r$ 的水平矩形，并以 $C=(l,-r)$ 为心的右半盘封口。另一端接普通圆头，即将 $l=0$ 的右端关于向下射线反射，再转 $-t$。内部接缝填满。记成形区域为 $\Omega_t$，$F(t)=\mathbf E S(\Omega_t)$。也可在计算中固定后端、将前端转 $t$。前端的两条直线分别是 $z=0$ 和 $z=-2r$ 的 $0<x<l$，帽弧为
$$
           q_\theta=(l+r\sin\theta,-r+r\cos\theta),\quad
                                      0\le\theta\le\pi .
$$
每一接头相切。两个端均在各自射线的 $\pi/4$ 角邻域内，因 $\arcsin(r/(R+r))\le\arcsin(2/3)$，平移 $l$ 只须再计 $\arctan(l/(R+r))$。两个最坏角之和仍严格小于 $\pi/2$。前端与内盘不交。后端完全在闭环带内。

前端越出外圆的部分 $X$ 称为外片。为见其大小，若前端一点位于以 $(u,-r)$ 为心的盘中，$0\le u\le l$，写 $p$ 为该点相对 $O$ 的向量。若 $|p|>B$，则
$$
                 B<|p|\le (R+r)\cos\varphi+u\sin\varphi+r.
$$
故 $0<\varphi<2\arctan(l/(R+r))$。特别其角宽小于 $\pi/8$。帽弧与外圆横交一次，另一个接点是下直线的起点。这个起点处，在截回环带后露出的是外圆，截回的区域仍有普通的图边。对完整 $\Omega_t$ 则是切线接到外圆。

## 有外片时的闭环

任意公共区域 $H$ 和分别在两处分开变动的区域 $L_i,R_i$，$i=1,2$，设各处自己在初末两态都保留的部分先交给 $H$，其余各片不交。记
$$
   d(P:Q\mid H)=\mathbf E I(P:Q\mid H).
$$
有限格熵给如下有号式，
$$
\begin{split}
  &S(HR_1L_2)+S(HL_1R_2)-S(HL_1L_2)-S(HR_1R_2)\\
  &\qquad=d(R_1:R_2\mid H)+d(L_1:L_2\mid H)
              -d(R_1:L_2\mid H)-d(L_1:R_2\mid H).
\end{split}                                                        \tag{1}
$$
本页省略熵外面的平均。只有在同一套格上逐项展开才用此式。

取 $A=\pi/2$，$U=\Omega_A$、$V$ 为其半转。$U,V$ 有正距。取 $H$ 为二者截回环带后的并，$L_1,L_2$ 为各自的外片。将环带中剩余的两块作为 $R_1,R_2$，编号使 $R_i$ 紧随第 $i$ 个前端。右端的每个条件量两翼都正距。两处分別从 $L_i$ 换成 $R_i$，一次替换后恰为角长 $3A$ 的那只长环段，两次替换后正是圆环。令 $\Xi$ 为 (1) 右边，置
$$
             J=I(U:V)+I(D_R(O):D_B(O)^c)-\Xi
$$
其中普通互信息也取平均。故由纯性，
$$
          b(R)+b(B)=2[F(3A)-F(A)]-a(R+B)+J.                        \tag{2}
$$

令 $h=\pi/8$，
$$
       D_j=2F(jh)-F((j-1)h)-F((j+1)h),\qquad 4\le j<12 .
$$
从角长 $(j-1)h$ 的段起，一处令后端后退一格角 $h$，另一处令前端前进 $h$。后端只增不减，前端要先去掉旧的外片，再接入前区增量及新的外片。两外片不交。为见初态在环带内的前端全会保留，前端截回后沿每一半径都是从零角开始的区间。事实上在 $0\le\varphi<\pi/4$，圆头条横截的条件是
$$
  \big(\rho\sin\varphi-l\big)_+^2+
               \big(R+r-\rho\cos\varphi\big)^2<r^2 .
$$
在 $\rho\sin\varphi\le l$ 的一段，第二个平方可先减后增，但初值已经小于 $r^2$。其后两项和的导数为 $2\rho[(R+r)\sin\varphi-l\cos\varphi]$，至多先负后正。因此 $D_j$ 仍是 (1)，一处的旧片为空。这里不要求 $D_j$ 非负。差分求和给
$$
     b(R)+b(B)=16\int_{3h}^{4h}
              \left[F'(t)-\frac{a(R+B)}{2\pi}\right]dt
                                   +J-2\sum_{j=4}^{11}(12-j)D_j.   \tag{3}
$$
对所有 (1)，分隔圈在两处变动之间横过内外两条真圆弧，并在空域闭合。两个端的角宽有严格的余量。所用的 $H$ 与它加任一端及加两端的并，均由通常图边、正开角和相切接合构成。外片在下直线起点有零角尖端，这里只须在有 $H$ 的组合上用对偶，外片本身用内片逼近。

由[局部切断](../../20261214-fixed-point-subtraction/work/bridge.md)和[凹口反转](../../20261214-fixed-point-subtraction/work/reverse.md)，上述几何常数可在给定半径范围内统一。特别存在 $0<c<C<\infty$ 使
$$
       |J|+\sum_{j=4}^{11}|D_j|
              \le C\left(1+\int_c^C F_{Nu}(CN)\,du\right),
        \quad F_s(z)=f_s(z)-s_{\rm disk}(s)-z p(2s).               \tag{4}
$$
这里 $s_{\rm disk}$ 是盘熵。确实两轮切断只用宽度比例固定的有限多枚辅助直扫盘。格上每一次终端合并量是 $d_s(z,z)\le F_s(z)$，而 $z\le CN$。辅助半径可在固定物理小区间内积分。其余正距费用为常数。因而 (4) **不用首斜率**。在[完整直臂传递](../../20261214-fixed-point-subtraction/work/saturate.md)和[整份恢复](../../20261214-fixed-point-subtraction/work/restore.md)适用时代入同一固定场，也可逐项取极限。


## 法向速度的相减

令 $T_s=D_s+[0,l]e_x$，其平移位置由上下文给出。在一侧直边距左接点 $x$ 处，记其根熵增为 $g_s(x)=g_s(l-x)$。在 $T_r$ 右半圆上记其根熵增为 $h(r)-\delta_r(\theta)$。两者非负。$\delta_r$ 关于 $\pi/2$ 对称。令 $u_t(x),v_t(x)$ 分别是给定 $\Omega_t$ 后在上、下直边同一横坐标的根熵增，帽上记为 $k_t(\theta)$，置
$$
        e_t(\theta)=h(r)-\delta_r(\theta)-k_t(\theta).
$$
在 $3h\le t\le4h$，
$$
  \begin{split}
      D_r(0,-r)+[0,l]e_x&\subset\Omega_t
                              \subset D_B(O)+[0,l]e_x,\\
      D_R(O)+[0,l]e_x&\subset\Omega_t^c .
  \end{split}                                                       \tag{5}
$$
第一行左式只须检查左半盘，它在环带内且极角绝对值小于 $3h$。前端中每一小盘均被相应平移的大盘包含，后端及环心两侧在原外盘内。第二行中右移超出内圆的部分在 $x>0,\ z\ge0$，而后端和环带扇形都在 $x\le0$，前端在 $z\le0$。于是
$$
       -g_R(x)\le u_t(x)\le g_r(x),\qquad
           g_B(x)\le v_t(x)\le g_r(x),\qquad e_t\ge0 .             \tag{6}
$$
绕 $O$ 转动的法向速度在两条直边上分别为 $x,-x$，在帽上为
$$
              w(\theta)=(R+r)\sin\theta+l\cos\theta .
$$
与[单直边 (3)](turning.md)不同，此处允许有负速度，用[一阶有号换元](support.md)。下直边的速度不能取绝对值，帽末角的负速度也不能截成零。

右端整帽在参考圆头条上的积分恰为
$$
   r\int_0^\pi w(\theta)[h(r)-\delta_r(\theta)]\,d\theta
      =(R+r)\partial_l f_r(l).
$$
余弦项由反射为零，正弦项正是向右延长的斜率。因此不作任何近似即有
$$
\boxed{\begin{split}
 F'(t)-\frac{a(R+B)}{2\pi}
      &=(R+r)[\partial_l F_r(l)-i_{\rm lat}(2r)]\\
      &\quad+\int_0^l x[u_t(x)-v_t(x)]\,dx
                 -r\int_0^\pi w(\theta)e_t(\theta)\,d\theta .
\end{split}}                                                       \tag{7}
$$
第一行的绝对值至多 $C(1+N F_r(l)/l)$，只用直扫凹性。两端换半径时首斜率完全没有在这一行留下余数。

## 是哪两个首矩

取 $0<c\le l/2$，设
$$
           M_s(c,l)=\int_0^c xg_s(x)\,dx .
$$
将上侧近内圆取成补面上的 $-g_R$、下侧近外圆取成 $g_B$，右侧都取同一 $g_r$。相应的有号误差为
$$
\begin{aligned}
        V_c(t)={}&\int_0^c x\{[u_t(x)+g_R(x)]-[v_t(x)-g_B(x)]\}\,dx\\
             &+\int_c^l x\{[g_r(x)-v_t(x)]-[g_r(x)-u_t(x)]\}\,dx\\
             &-r\int_0^\pi w(\theta)e_t(\theta)\,d\theta .
\end{aligned}                                                       \tag{8}
$$
前两行中每个方括号单独非负。由 (3)、(7) 得
$$
\boxed{\begin{split}
   & b(R)+2\pi M_R(c,l)+b(B)+2\pi M_B(c,l)\\
   &\qquad=2\pi(R+r)[\partial_l F_r(l)-i_{\rm lat}(2r)]
        +16\int_{3h}^{4h} V_c(t)\,dt+J-2\sum_{j=4}^{11}(12-j)D_j .
\end{split}}                                                       \tag{9}
$$
右帽半径 $r$ 的首矩完全消失。这一点也可从 $c=l/2$ 的两边分别算。上直边的参考值是 $l\int_0^{l/2}g_r-M_r-M_R$，下直边在乘负号前是 $l\int_0^{l/2}g_r-M_r+M_B$。

在第一行的下侧，由 (6) 有简单的上盖
$$
             0\le\int_0^c x[v_t(x)-g_B(x)]\,dx
                           \le M_r(c,l)-M_B(c,l).                 \tag{10}
$$
当 $c=l/2$，所有尺寸为固定正倍率，在兼容的光滑参数平均下，后者可用[同尺度凸包正差 (Q)](arc.md)付 $C(1+\int_{c_1N}^{C_1N}L(s)\,ds)$。这个上盖仍有 $L$。对靠右半边用 (6) 直接估计会出现**无权**的 $g$，大于所需的首矩量级。

**限制。** (9) 对应 $b(R)+b(B)$ 加这两个相同半径的矩。交换 $r,R$ 后，首矩也随内外半径改变，不能按单直边的 $M_r+M_R$ 消去。即使 (4) 只需有限长度，在 (8) 的估计完成前还不能用 (9) 断言修正后的盘余项有界。


## 比平方根还短的直边

先取 $r,R$ 在 $N$ 的固定倍率段上，$t$ 仍为环角。若 $l\le N^{1/2-\epsilon}$，$\epsilon>0$ 固定，则两份首矩和 (7) 的直边积分都为 $O(l^2/N)$。因为半径 $s$ 的盘在给定根处内切，$0\le g_s\le h(s)\le C/s$。第三个不等式可由 $h(s)$ 非增、$s_{\rm disk}(s)\le Cs$ 和积分式直接得到。

在整只活动帽上还有
$$
                      0\le e_t(\theta)\le C/N .                   \tag{11}
$$
换用半径 $cN$ 的内外切盘即可。内侧取右端整盘。外侧的统一半径可由图形直接看，下面说明含 $l\to0$ 的量词。尺度除以 $N$ 后，前端在接头两侧是相切的圆弧或线段，弧长参数单位切向的 Lipschitz 常数有统一上盖。取固定短弧，在其中心的切线标架里是统一二次界的图，两侧足够小的相切盘在该弧处不穿边。去掉该固定短弧之后的边界与根有共同正距。否则将 $R/N,r/N,l/N,t$ 取参数聚点，得到极限简单闭曲线上两个有弧长间隔的同一点。$l=0$ 时两条直边各自缩为一个接点，保留的弧长间隔仍为正，最短环段角为 $3\pi/8$。于是可统一缩小切盘半径。用纯性及两边的条件包含得 $|k_t|\le C/N$。

定义非负的角量
$$
                P=\int_{3h}^{4h}r(R+r)
                              \int_0^\pi\sin\theta\, e_t(\theta)
                                                   d\theta\,dt .
$$
对 $0<\xi<1$，以 $\sin\theta=l/[\xi(R+r)]$ 分段，(11) 给
$$
        \int_{3h}^{4h} lr\int_0^\pi
                   |\cos\theta| e_t(\theta)\,d\theta\,dt
                 \le \xi P+C l^2/(N\xi).                           \tag{12}
$$
若门槛大于一，右侧第二项也足够。

在 $r/N,R/N$ 上按任意固定光滑紧支密度取平均，以 $\langle\cdot\rangle$ 表示。允许 $l$ 依半径变化，只须上述长度界及几乎处处的一阶换元。以 $\xi=1/2$ 先在 (7) 和 (3) 中吸收正弦项，用
$$
        |\partial_l F_r(l)-i_{\rm lat}(2r)|\le L(r)+C/r ,
        \qquad F_{Nu}(CN)\le CN L(Nu)
$$
及 (4)，得到 $\langle P\rangle\le C(1+\log N)$。再用 $\xi=(1+\log N)^{-2}$，(12) 的整个左侧平均为 $o(1)$。因此
$$
\boxed{\begin{split}
     \langle b(R)+b(B)\rangle
        &=2\pi\left\langle(R+r)
                     [\partial_l F_r(l)-i_{\rm lat}(2r)]\right\rangle\\
        &\quad-16\langle P\rangle
                   +\left\langle J-2\sum_{j=4}^{11}(12-j)D_j\right\rangle
                        +o(1).
\end{split}}                                                       \tag{13}
$$
$O(1+\log N)$ 是为丢掉余弦而作的粗上盖，不能当作正弦项已经传递。任何小角区 $\sin\theta\le N^{-1/2-\epsilon}$ 的正弦积分也可直接由 (11) 删除，代价 $O(N^{-2\epsilon})$。
