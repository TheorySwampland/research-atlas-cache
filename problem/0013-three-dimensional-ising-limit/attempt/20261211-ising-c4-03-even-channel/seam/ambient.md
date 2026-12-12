# 原格标记半群在全部联合测试上的强极限

ising-03，Lacia。依赖[正扩张](extension.md)、[位置定位](position.md)、[记录方向](record.md)、[精确跳核](jump.md)、[最大域](maximum.md)和其中列出的同题候选输入。本页继续使用普通等速热浴和[两站方格 (3)](edge.md)的中点选择。这里不预设半群压缩后仍为半群。需要排除几何放大后仍能回到可见测试的额外状态。

## 结论

取任一实际切线及给出该切线的格距列 $1/R$。沿用[校正梯度](sample.md)的 $s_R=cR/2$、$\psi=\Pi1>0$、$x_i=D^R_i u_{H,R}$。$W_s=e^{-sK}$ 是[普通热浴的正梯度半群](edge.md)。$K_X$ 为 07 端[联合闭型 (2)](../../20261211-ising-c4-07-radial-comparison/shell/form.md)的非负自伴算子，在 $\mathcal H=L^2(\pi_X M)$ 上取其测试代数的指定闭包，即型为
\[
             \mathfrak h(a,b)=\mathfrak d(a,b)+\int Vab\,d\mu,
             \qquad V=D A h,\quad h=u_H .
\]
对全部 $t>0$ 有
\[
        \boxed{\quad [W_{s_R t}]\,\mathcal I a
                        =\mathcal I\,e^{-tK_X}a\quad (a\in\mathcal H).\quad}
 \tag{1}
\]
$\mathcal I$ 为[正扩张 (1)](extension.md)中的带校正嵌入，方括号先指任意固定非主超滤子的辅助空间。因极限与所选超滤子无关，(1) 也给普通二次强逼近。具体取有界光滑紧支位置权乘有界 Lipschitz 面柱的有限和 $a$，令同类 $b_j\to e^{-tK_X}a$ 于 $\mathcal H$。用该稿的连续环境乘子 $\psi_l\to\psi$，有
\[
 \lim_{j\to\infty}\limsup_{l\to\infty}\limsup_{R\to\infty}
       \|W_{s_R t}\mathcal I_{R,l} a-\mathcal I_{R,l}b_j\|_{\mathcal H_R}=0 .
 \tag{2}
\]
可对固定正时间紧区间作有限时间网格逼近。这里的 $a$ 无需为梯度，也无需只依赖位置。

证明将分辨两种时间。先在物理单位的有界正时间上取极限，又让固定原格时间趋无穷，使微观乘子投影到共同的一维空间。

## 辅助空间和有界函数

记原格边空间的上述二次极限为 $\widehat{\mathcal H}$，令 $S_t=[W_{s_Rt}]$。$S_t$ 在 $t>0$ 为自伴保正收缩半群。令
\[
 \widehat{\mathfrak h}(U,U)
       =\sup_{t>0} t^{-1}\langle U,(I-S_t)U\rangle,
       \qquad \widehat{\mathscr V}=\{U:\widehat{\mathfrak h}(U,U)<\infty\}.
\]
这是闭型，因括号除时间随 $t\downarrow0$ 单调增加。允许该域在整个辅助空间不稠密。精确地，取原格正压缩 $W_{s_R}$ 的极限算子 $S_1$，则 $S_t=S_1^t$，因为 $x^t$ 在 $[0,1]$ 连续，可一致用多项式逼近。故上述型就是 $-\log S_1$ 在 $\ker(S_1)^\perp$ 上的闭型。记算子为 $\widehat K$。由[最大域 (2)](maximum.md)，
\[
   \mathcal I a\in\widehat{\mathscr V}
        \ \Longleftrightarrow\ a\in\mathscr V,\qquad
     \widehat{\mathfrak h}(\mathcal I a,\mathcal I a)=\mathfrak h(a,a) .
 \tag{3}
\]
这只对已嵌入的向量给型值。对一般 $U$ 仍要研究其投影 $\bar U=\mathcal I^*U$。

写 $\widehat1=\mathcal I 1$，称 $|U|\le C\widehat1$ 的向量为有界。绝对值、上下确界由原格逐分量操作，二次空间取极限后依然相容。$\mathcal I$ 保绝对值，先对柱函数用非负的 $\psi_l$ 和嵌入公式，再由二次连续性通过。对有界向量的乘法以 $\widehat1$ 作单位。准确地，选非负 $\widehat1$ 的代表 $h_R^*$，将 $U$ 的代表截到 $[-C h_R^*,C h_R^*]$，可写成 $u_R h_R^*$，$|u_R|\le C$。令 $U U'=[u_R u'_R h_R^*]$。代表在二次范数的变化控制乘积的变化，因为在 $|x|,|y|\le C h$ 上 $xy/h$ 对 $(x,y,h)$ 有 Lipschitz 连续延拓，$h=0$ 时取零。对有界联合函数 $a,b$，$\mathcal I(ab)=(\mathcal I a)(\mathcal I b)$。由此 $\overline{U\mathcal I a}=a\bar U$，且 $|\bar U|\le C$。下文常省略已嵌入的函数前的 $\mathcal I$。

对非负有界向量，使用二端配对记号
\[
   \widehat q_t(U(e)U'(e'))=\langle U,S_t U'\rangle .
\]
此处不需在辅助空间另造样本点。有限个有界变量可按值分割成阶梯函数，同时对两端取有限张表，表项非负，质量至多 $\|\widehat1\|^2$。一致逼近给出任意有限个变量的连续函数测试、Cauchy 及乘积恒等式。也可直接在每个格上用非负边半群配对和上述 $u_R,h_R^*$ 写法。凡只读嵌入变量的配对，等于[正扩张](extension.md)的 $q_t$。由 $S_t\widehat1=\mathcal I(D P_t h)$，两端边际相同，且对有界向量给
\[
 \widehat{\mathcal E}(U,U')
      :=\widehat{\mathfrak h}(U,U')-\langle U,V U'\rangle
       =\lim_{t\downarrow0}\frac1{2t}\widehat q_t(\Delta U\,\Delta U').
 \tag{4}
\]
用到 $D P_t h=1-tV+O_\infty(t^2)$。有界有限域向量成代数，由各 $t$ 的乘积差上盖立即得到。位置与记录的交叉估计、记录四次估计仍可在配对中另乘任意一致有界的辅助变量。

## 固定原格时间消去微观乘子

另记 $\mathcal I^0$ 为不带校正的嵌入，即用 $\sqrt{s_R}x_i$ 代替 $\sqrt{s_R}\psi_{l;i}x_i$，其范数比为 $(\nu(1)/\nu(\psi^2))^{1/2}$。对任意 $a\in\mathcal H$，
\[
       \lim_{s\to\infty}[W_s]\mathcal I^0 a=\mathcal I a
                       \quad\text{于 }\widehat{\mathcal H}.
 \tag{5}
\]
先固定 $s$。在[热浴 (4)](heat.md)中各边另乘有界光滑位置权及有界 Lipschitz 面磁柱读数 $\rho_R$，该读数把当前根固定为正。固定根环境半群与这些乘法的对易误差在二次算子范数趋零。确实 $\sum_j\|\operatorname{osc}_j\rho_R\|_\infty^2\lesssim R^{-2}/g_R^2=o(1)$，用[可逆梯度 (6)](edge.md)的对易估计。有限距离换站时位置误差 $O_s(1/R)$，改动面磁读数至多 $O(1/(R^2g_R))$，余下跳转用统一算子尾。于是固定原格时间的扰动展开仍传递同一微观乘子 $\mathcal W_s 1$。以固定连续柱乘子逼近该函数，按[单站标记 (1)](sample.md)得到乘上原来位置和记录函数的二次表示。最后用 $\mathcal W_s 1\to\psi$，证 (5)。对一般 $a$ 用两种嵌入及半群的范数界。

若 $U\in\widehat{\mathscr V}$，则对每个固定原格时间 $s$，有 $[W_s]U=U$。因为对任意固定物理时间 $t>0$，充分大 $R$ 时 $s\le s_R t$，谱序上界给 $\|(I-[W_s])U\|^2\le t\widehat{\mathfrak h}(U,U)$。故
\[
           \langle U,\mathcal I^0 a\rangle
              =\langle U,\mathcal I a\rangle=\langle\bar U,a\rangle .
 \tag{6}
\]
这一步的投影只对固定原格时间使用，未把物理时间的半群律当作压缩后的已知结论。

## 带辅助权的单跳

取有界 $0\le U\le C\widehat1$，$U\in\widehat{\mathscr V}$，及互隔紧片上的非负有界 $f,g$。断言
\[
     \lim_*\frac1{2t}\widehat q_t(U(e) f(e)g(e'))
       = E\iint \bar U(\xi,y) f(\xi,y) g(\xi,z) k(y,z)\,M(dy)M(dz).
 \tag{7}
\]
先让 $f,g$ 是光滑紧支位置权乘有界 Lipschitz 面柱的非负函数，此时只需 $U f,g$ 属于 $\overline{\widehat{\mathscr V}}=\ker(S_1)^\perp$。确实 $\mathcal I\mathscr V$ 已在辅助有限域，$\mathscr V$ 在 $\mathcal H$ 稠密。将 $f$ 以有界普通测试二次逼近，再乘有界的 $U$，所得是辅助有限域中的逼近。这个闭包上 $S_t$ 在零处强连续，且 (6) 也成立，因 $[W_s]$ 有界。这里没有假设原始面磁窗已在型域。沿用[精确跳核](jump.md)中对称 $\chi$、$D$，取 $\chi=1$ 于所需两片之积及其转置。将该稿 $S_R$ 的质量截断取成下述连续形式，本页记为 $J_R^B$ 以区别半群。设 $\Lambda_R=\lambda_R(\tau)$，$\tau$ 是在 $D$ 上恒一的非负光滑紧支窗。对 $i,j$ 的四种填法取
\[
        \min_{a,b=\pm1}\beta_B(\Lambda_R(\eta^{i,a;j,b})),
\]
其中 $0\le\beta_B\le1$ 光滑，在 $[0,B]$ 为一，$[2B,\infty)$ 为零。仍有一致算子范数界 $C_\chi B$ 和保正删跳展开。

在辅助空间有更强的单端向量公式
\[
 \boxed{\qquad
 [J_R^B]\mathcal I g=\mathcal I^0 G_B,\qquad
 G_B(\xi,y)=2\beta_B(M(\tau)/\nu(\psi^2))
              \int\chi(y,z)k(y,z)g(\xi,z)\,M(dz).
 \qquad}
 \tag{8}
\]
为证，先固定一枚连续局部微观乘子 $\psi_l$。两处分离时各跳转输入可换到同一张记录上计算，按[跳核 (3)](jump.md)的总率。两份固定位置以外的面柱误差和 $\psi_l$ 的换站处理同该稿。还要说明质量截断在改动一站时的统一小量。对固定紧片所含的站，按[有号标定 (4)](../../20261211-ising-c4-07-radial-comparison/shell/calibration.md)及[同层比值 (3)](../../20261211-ising-c4-05/evolution/ratio.md)，翻站 $i$ 后 $m_j x_j^2$ 的相对变化至多 $C[(1+|i-j|)^{-p}+R^{-p}]$，$x_j\lesssim R^{-p}$，$1<p<3/2$。这里用正窗的轴站参考下盖，所有位置只需在固定紧片。乘 $s_R$ 并对 $j$ 求和得
$|\operatorname{osc}_i\Lambda_R|\le C R^{3-3p}=o(1)$。改变两站同理。

因此 $J_R^B\mathcal I_{R,l}g$ 可换成第 $i$ 坐标为
\[
 \sqrt{s_R}x_i\left[
      2\beta_B(\Lambda_R)
       \sum_j \chi(y_i,y_j) k_R(i,j)
                  g(\xi_R,y_j)\psi_{l;j}\lambda_R(\{y_j\})\right]
\]
的向量，误差在二次范数趋零。括号可统一把第 $i$ 站填正，或直接计算在整图样上的误差。$k_R$ 的分离版本也满足改动本根的相对小量，因为 (3) 中 $d_{ij}$ 与两处符号无关，$m_j,x_j$ 在改动 $i$ 时仅差相对小量，$x_i$ 不读 $i$。固定 $B,l$ 时括号有确定上盖，且仅在位置紧片非零。按[单站标记 (1)–(2)](sample.md)在位置紧集上的一致收敛及有限网格，括号一致依概率趋于
$\nu(\psi_l)G_B/\nu(\psi^2)$。乘 $\lambda_R$ 控制的二次误差也趋零，因为紧集质量有一致高矩。对随机连续 $G_B$ 的嵌入，可先以有限位置网格、再以有界面柱逼近。位置连续性来自分离核，系数在紧片二次范数的逼近用 $\lambda_R$ 的二次收敛和有界面乘子。送 $l\to\infty$ 用 $\nu(\psi)=\nu(\psi^2)$ 和有界算子范数，即证 (8)。

按[精确跳核 (4)](jump.md)的有界删跳证明，用 $U f$ 和 $g$ 代替两端，因两向量都在上述闭包，短时误差仍消失。于是 (7) 左端至少为
\[
            \tfrac12\langle U f,[J_R^B]\mathcal I g\rangle
               = \tfrac12\langle\bar U f,G_B\rangle
\]
由 (6)、(8)。送 $B\to\infty$ 得下盖。再用 $C\widehat1-U$ 作同一比较，两者的和已由[跳核 (1)](jump.md)精确给出，所以是等式。一般有界位置和记录权用支在稍大互隔片内的同界柱逼近。误差由 $C$ 乘无辅助权的正配对控制，先取 $\lim_*$ 再用跳核 (1) 及两端边际绝对连续性。因同一无权跳核已排除无穷远损失，(7) 也允许一端紧支、另一端在距它固定正距外。对有号 $U$ 以加减常数处理。

## 带辅助权的记录导数

对有界 $U\in\widehat{\mathscr V}$ 和预测光滑函数 $X,Y$，有
\[
 \lim_*\frac1{2t}\widehat q_t(U(e)\Delta X\Delta Y)
                =\int\bar U\,\Gamma(X,Y)\,d\mu .
 \tag{9}
\]
确实在[正扩张 (4)](extension.md)的交替和中，把 $a$ 换成 $U$。每一项
$\widehat{\mathfrak h}(X^j U,D(X^{n-j+1}/(n-j+1)))$
只读 $\bar U$，因为第二向量的整个物理时间轨道都由梯度交织确定，且该多项式在 $\operatorname{Dom} A^{3/2}$。其值是 $X^j\bar U$ 配 $D A(X^{n-j+1}/(n-j+1))$，所以可直接用真面链式计算，不需先知 $\bar U\in\mathscr V$。在 $n=2$ 时，置 $b=D X$，则
\[
 D A(X^3/3)-2X D A(X^2/2)+X^2 D A X=-2b\,\Gamma(X,X).
\]
第四次差只读记录，可直接沿用原稿。若 $b\ge c>0$，可将 $U/b$ 作测试，因为 $b$ 有界且在有限域。其余极化及光滑复合同该稿。由此得 (9)。

特别，若 $F=\sum f_i(y)\rho_i(\xi)$ 为普通测试，$X$ 为真面预测，
\[
 \lim_*\frac1{2t}\widehat q_t(U(e)\Delta X\Delta F)
                  =E\iint \bar U_y b_X(z)D_z F_y\,M(dy)M(dz).
 \tag{10}
\]
位置交叉用[位置定位 (5)](position.md)，只需 $U$ 的一致上界。对任一 $F\in\mathscr V$，由 (3) 及 Cauchy 对 $F$ 作型逼近，(10) 仍成立。特别可取 $F=b_Y$。于是
\[
       \widehat{\mathcal E}(Y,U)
                 =\int\bar U[AY-2 C_Y]\,d\mu,\qquad
                 C_Y(y)=\int c_H(y,z)b_Y(z) M(dz).
 \tag{11}
\]
核对如下。用 $Y=D(Yh)-h b_Y$ 和[记录方向 (3) 的证明](record.md)中的乘积恒等式，得到
\[
 \widehat{\mathcal E}(Y,U)
  =\int\bar U\left[
       D A(Yh)-h D A Y-b_Y D A(h^2/2)
          +2\int D_z b_Y(y)\,M(dz)-VY+Vh b_Y\right]d\mu .
\]
这里取 $D_z h=1$，两份交叉项按 (10) 相同。对 $D A(Yh)$ 和 $D A(h^2/2)$ 用真面链式和[正扩张 (5)](extension.md)，有
\[
 \begin{aligned}
 D A(Yh)-h D A Y-b_Y D A(h^2/2)-VY+Vh b_Y
    &= AY-2D\Gamma(Y,h)+b_Y D\Gamma(h,h).
 \end{aligned}
\]
代入 $D_z b_Y(y)=c_Y(y,z)-b_Y(y)c_H(y,z)$，用两个 $c$ 的对称性，便得 (11)。全局绝对一次积分由记录方向 (1)、正扩张 (5) 的绝对积分上盖及 $M(P)$ 的高矩保证。

## 投影进入原型域

令 $U$ 仍为有界有限域向量。先看位置相隔的跳部分。任取非负连续对称 $\chi\le1$ 有紧支且离开对角。对任意有界普通联合函数 $b$，在 (4) 的双端正表中使用
\[
              \chi|\Delta U|^2\ge
                   \chi(2\Delta U\,\Delta b-|\Delta b|^2).
\]
右侧按 (7) 计算，$b$ 可取 $\bar U$，得其极限是
$E\iint\chi|\bar U_y-\bar U_z|^2 k\,M M$。$\chi$ 的使用可先按分离矩形及连续乘积和逼近，绝对费用由无权分离配对控制。故 $\mathfrak j(\bar U)\le\widehat{\mathcal E}(U,U)<\infty$。

对记录部分，按[记录方向 (2) 后的 Riesz 证明](record.md)取 $\Delta U$ 代替 $\Delta b_X$，得到某个 $T\in L^2(\pi M M)$，使对 $a=f(y)\rho(\xi)$ 和 $Y\in\mathcal P$，
\[
 \lim_*\frac1{2t}\widehat q_t(a(e)\Delta Y\Delta U)
       =E\iint f(y)\rho\,b_Y(z) T_z(y) M(dy)M(dz).
\]
确实测试平方只含嵌入的记录和位置，可用正扩张 (4)。按 (9)、(11) 及乘积差，左端又等于
\[
 \widehat{\mathcal E}(Y,aU)-\int f\bar U\,\Gamma(Y,\rho)\,d\mu
       =\int f\bar U\,[\rho A Y-\Gamma(Y,\rho)-2\rho C_Y]\,d\mu .
\]
故 $\bar U$ 满足[最大域 (1)](maximum.md)，从而 $\bar U\in\mathscr V$ 且 $D_z\bar U_y=T_z(y)$。

于是对任意 $v=f\rho$ 的普通测试，
\[
       \widehat{\mathcal E}(U,\mathcal I v)=\mathfrak d(\bar U,v).
\]
展开 $\Delta(f\rho)=f\Delta\rho+\rho'\Delta f$。第一项用刚才的 $T$，光滑复合按记录四次界。第二项在近对由位置定位 (3) 和 Cauchy 消失，远对用 (7) 及无穷远尾。加上势并用 (3) 取型闭包，得到
\[
        \boxed{\quad
           \widehat{\mathfrak h}(U,\mathcal I v)
                       =\mathfrak h(\bar U,v)
                        \qquad (v\in\mathscr V).
         \quad}
 \tag{12}
\]
目前只要求 $U$ 为有界有限域向量，这已经足够。

## 预解式

取有界 $a\in\mathcal H$。由 $S_t\widehat1=\mathcal I(D P_t h)$ 和[正扩张 (1)](extension.md)，在小时间 $0\le S_t\widehat1\le e^{C t}\widehat1$，再由辅助空间的半群律推广到全部 $t$。因此 $\alpha>C$ 时
\[
       U=(\alpha+\widehat K)^{-1}\mathcal I a
                =\int_0^\infty e^{-\alpha t} S_t\mathcal I a\,dt
\]
有界，且 $U\in\widehat{\mathscr V}$。$S_t$ 在 $t>0$ 强连续，谱表达式已足够取此积分。由 (12) 及预解式的变分式，
\[
              \bar U=(\alpha+K_X)^{-1} a .
\]
再对 $U-\mathcal I\bar U$ 用同一变分式和 (12)，有
\[
 \widehat{\mathfrak h}(U-\mathcal I\bar U,U-\mathcal I\bar U)
               +\alpha\|U-\mathcal I\bar U\|^2=0 .
\]
故预解式保持嵌入空间，且在其中就是所需预解式。由有界函数二次稠密和谱函数逼近，得到 (1)。

若 (2) 不成立，可先用三角不等式和[校正梯度 (1)](sample.md)的范数公式控制固定测试的任意两份充分好微观逼近之差。然后对固定可数集 $a,b_j$ 及每份 $\psi_l$ 的相关内积从反例格距中抽取共同极限，便与 (1) 矛盾。等价地，对固定 $j$，每个超滤子下令 $l\to\infty$ 后的范数就是 $\|e^{-tK_X}a-b_j\|$。在格距上取上极限后，相邻两份 $l$ 的差受 $C_{a,b_j}\|\psi_l-\psi_{l'}\|_{L^2(\nu)}$ 控制，故这个等式对所有超滤子一致。最后送 $j\to\infty$ 便得 (2)。

本页没有把校正因子从嵌入中删去。即使已知该正半群在所有实际切线上由同一原格过程给出，其几何放大的不同子列极限仍待选定。
