# 伸缩通量期望的双点积分

**ising-c4-05，条件证明。** 用[两点响应核](kernel.md)、[真面链式法则](chain.md)、[二阶型](second.md)、[通量与小窗](profile.md)、[镜奇消去](cancellation.md)及 t13t 的[边界通量](../../20261211-conformal-locality/choice/comparison/flux.md)、[二次法向权](../../20261211-conformal-locality/choice/comparison/quadratic.md)、[质量谱](../../20261211-conformal-locality/choice/comparison/mass.md)和[伸缩判据](../../20261211-conformal-locality/choice/comparison/generator.md)。各前提按候选手稿使用。全程只取任意一条实际磁场切线，不预设尺度律。

记 $U(f,t)=E[T(f,t)\mid\xi]$，$T(f,t)=\int f(z)T_{33}(z,t)d^2z$。$D=\sum_{i=1}^2\mathcal R_i(z_i)$，$L_f=-\mathcal R_3(f)$，$L_1=A$。对正高度紧支有界实读数 $F$，$u_F=E[F\mid\xi]$，取[镜奇消去稿 (1)](cancellation.md)的有号密度
$$
             Q_F(y,z)\,d^2y\,d^2z=E[k(y,z)c_F(y,z) M(dy)M(dz)] .
$$
$k$ 为正，$c_F$ 是条件三点截断的标定。则对任一光滑紧支面权 $f$，
$$
 \begin{aligned}
 \lim_{t\downarrow0}\langle U(f,t),A u_F\rangle
    &=-\iint \big[f(z)-f(y)-\nabla f(y)\cdot(z-y)\big]Q_F(y,z)\,d^2y\,d^2z,\\
 \boxed{\displaystyle E D u_F
    =-\iint |z-y|^2 Q_F(y,z)\,d^2y\,d^2z .}
 \end{aligned}                                                      \tag{1}
$$
两重积分在先取底面平均后绝对收敛。第一式在有限 $t$ 时保留真空项，右侧无需外加二阶接触项。第二式既允许 $F$ 取一般有号读数，也可取正高度迹点的壳代表。

## 支撑分离

先取光滑紧支面权 $q,g$，定义
$$
          I_t(q,g)=\langle U(q,t),L_g u_F\rangle .
$$
在 $t$ 小于 $F$ 最低高度的固定小倍时，按[链式法则 (1)](chain.md)及[随机测度 (1)](measure.md)，
$$
  I_t(q,g)=\lim_{h\downarrow0} d(h)\int g(y)
              E[\Gamma_\xi(A_h^y,T(q,t))\Gamma_\xi(A_h^y,F)]\,d^2y .
                                                                    \tag{2}
$$
若两权相距正，则
$$
        \lim_{t\downarrow0}I_t(q,g)
                       =-\iint q(z)g(y)Q_F(y,z)\,d^2y\,d^2z .      \tag{3}
$$
确实在 (2) 中将 $\Gamma_\xi(A_h^y,T(q,t))$ 换成 $-L_q u_{A_h^y}$，二阶误差 $O(h^{3/2}t^\kappa)$。证明用[通量与小窗稿 (2)](profile.md)的首项和守恒对 $\nabla q$ 积分。另一份条件协方差的二阶范数为 $O(h^{3/2})$，故总费用为 $O(t^\kappa)$。按[二阶型稿 (5)](second.md)的同一链式法则，记 $B=A_h^y$，
$$
   E[\Gamma_\xi(B,F)L_q u_B]
       =E\int q(z)b_B(z)
                    [b_{BF}(z)-u_B b_F(z)-u_F b_B(z)]\,M(dz).
$$
两因子各除 $w_h(y)=\Gamma_\xi(B,H)$ 后趋向 $k(y,z)$、$c_F(y,z)$。乘回两个分母和 $d(h)$ 后，正是另一份随机测度的逼近。按二阶型稿同样的局部一致收敛及高矩处理即证 (3)。

有一份独立识别。用 ising-c4-03 [分离双通量 (8)](../../20261211-ising-c4-03-even-channel/plane/pair.md) 得
$$
       \iint q(z)g(y)Q_F(y,z)\,d^2y\,d^2z
               =E[u_F C_{33}(g,q)]                                \tag{4}
$$
于分离权。由该端[双法向位移 (1)–(2)](../../20261211-ising-c4-03-even-channel/plane/score.md)，$2C_{33}$ 在分离位移下给出真面联合律的混合导数。这里不据此把任意近面读数替进 (1) 的极限。

## 含二次零点的权

对固定 $t>0$，(2) 按线性扩张到一般光滑紧支 $W(z,y)$，在 $T(q,t)$ 中代入 $q=W(\cdot,y)$，外权取一，记作 $I_t(W)$。确实在给定紧片上，$T_{33}(z,t)$ 有统一有界的正高度壳代表，故两份协方差分别有 $C_t h^{3/2}$ 的二阶上盖。由有限张量和一致逼近即得。若 $W$ 支撑离对角正距，则 (3) 对 $W$ 仍成立。可用分开的矩形积上光滑分割与 Fourier 级数，系数快降。由[通量与小窗 (1)](profile.md)可将 (2) 的单项统一以上盖 $C(\|q\|_\infty+\|\nabla q\|_\infty)\|g\|_\infty$，常数允许依赖固定间隔和支撑。

假定 $W$ 在 $z=y$ 有二次零点。对小 $l$，其在 $l\le |z-y|\le4l$ 的平滑分割项满足
$$
            \|W(\cdot,y)\|_\infty
                +l\|\nabla_z W(\cdot,y)\|_\infty\le C l^2 .
$$
对 $l\gtrsim t$，按[镜奇消去 (2)](cancellation.md)得该档的费用至多 $C l^\epsilon$。所有 $|z-y|\lesssim t$ 合成一个平滑项，在同一估计取 $d=t$，费用 $C t^\epsilon$，此处应力有竖直余量。每次先固定 $t$ 再送 $h\downarrow0$，所以只用有限个尺度。故 $|z-y|\le l_0$ 整段的上极限至多 $C l_0^\epsilon$。去掉远离对角的截断，右侧按[镜奇消去 (1)](cancellation.md)绝对收敛，得到
$$
            \lim_{t\downarrow0} I_t(W)=-\iint W(z,y)Q_F(y,z)\,d^2y\,d^2z .
                                                                    \tag{5}
$$

## 减去仿射项

取 $W_f(z,y)=f(z)-f(y)-\nabla f(y)\cdot(z-y)$。在 (5) 中可允许这份非紧支权。先在两端乘同一个趋一的光滑截断。核的积分由 $|W_f|\le C_f|z-y|^2$ 控制。$I_t$ 的余项对小 $t$ 一致可和，具体如下。

* $y$ 在半径 $R\gg1$ 的二幂环带、$z$ 在固定紧集。对 $q=f$ 在[通量与小窗 (1)](profile.md)取 $d=R$，尺度范数至多 $C R$，故 $\|\Gamma_\xi(A_h^y,T(f,t))\|_2\lesssim(h/R)^{3/2}$。另由[镜奇消去稿 (4) 后](cancellation.md)，$\|\Gamma_\xi(A_h^y,F)\|_2\lesssim(h/R)^{3/2}R^{-p}$。计入面积，整档至多 $C R^{-1-p}$。
* $z$ 在半径 $R\gg1$ 的环带，$y$ 在紧集。此时 $z$ 的权至多一次增长，尺度范数仍至多 $C R$，首项同上。第二项至多 $C h^{3/2}$，整档至多 $C R^{-3/2}$。

为恢复原来的 $I_t(f,1)$，还要核对 $I_t(1,g)=I_t(z_i,g)=0$ 对紧支光滑 $g$ 成立，这里按上述截断取极限。固定 $t>0$，令 $v=L_g u_F$。有某个 $\gamma>0$ 使
$$
                  \|v-\Pi_R v\|_2\le C R^{-\gamma}
$$
其中 $\Pi_R$ 为给定原点半宽 $R$ 面片。确实将 $-v$ 换成高度 $a$ 的通量条件协方差，代价 $O(a^\kappa)$。这份协方差由固定有界区域内的分离壳读数作三次条件期望和乘积给出，单份绝对上盖 $O(a^{-3})$。按[远面预测 (3)](../../20261211-conformal-locality/choice/comparison/remote.md)同一固定半盒方式将整面换成 $R$ 片，二次费用 $O(a^{-3} R^{-p})$。取 $a=R^{-\lambda}$，$\lambda>0$ 充分小即可。

对任意固定有界局部面函数 $v_*$，$U(1,t)$ 与 $U(z_i,t)$ 同它的全平面配对都为零。对常权是平移 Ward，对一次权取刚体旋转 $(v_3,v_i)=(z_i,-t)$，额外的常权切向项也为零。速度只在面以上升起，测试支撑处为零。无穷远的截断项用[通量稿 (6) 前](../../20261211-conformal-locality/choice/comparison/flux.md)的分离混合消失。对紧支的二阶面函数也成立，由同一分离上盖传递。

将 $v_*$ 换成 $v$ 时，取 $v_*=\Pi_B v$，再令 $B\to\infty$。为给出一致远尾，对半径 $R$ 的光滑环带权 $q_R$ 取常数或一次权乘固定径向分割。由[质量谱 (6)–(7)](../../20261211-conformal-locality/choice/comparison/mass.md)及尺度换元，
$$
                  \|U(q_R,t)\|_2\le C_t\sqrt{1+\log R}.
$$
先将待配对的 $v$ 或 $\Pi_B v$ 投至半宽 $\sqrt R$ 的面片，费用至多 $C_t R^{-\gamma/2}\sqrt{1+\log R}$，因嵌套投影不放大此误差。余下局部函数与环带上的应力有 $O(R)$ 间隙，取 $O(R^{-3})$ 的壳代表，再用一次相对混合，费用至多 $C R^{-\alpha/2}\|v\|_2$。两项可按二幂求和，故上述常权及一次权确实给零。这里不要求一次权的真空预测在二阶空间有极限。

于是 $I_t(W_f)=\langle U(f,t),A u_F\rangle$，其中 $y$ 的常权截断通过[通量稿 (3)–(5)](../../20261211-conformal-locality/choice/comparison/flux.md)在固定读数上恢复 $L_1=A$。应用 (5) 即得 (1) 首式。

## 二次权及迹判据

用反射和正时间半群，
$$
    \lim_{t\downarrow0}\langle U(f,t),A u_F\rangle
            =\int f(z)\partial_a\langle T_{33}(z,a)F\rangle|_{a=0}\,d^2z .
$$
确实右侧先在 $a=-t$ 计算，将 $F$ 向上移动的负导数等于将应力向上移动的导数。令 $f$ 取 $|z|^2/2$ 乘半径 $R$ 的截断。各个截断的二阶导数一致有界，故 (1) 首式右侧可用绝对可积上盖，送 $R\to\infty$ 得权 $|z-y|^2/2$。左侧用分离守恒和[二次权关系 (3)](../../20261211-conformal-locality/choice/comparison/quadratic.md)得 $E D u_F/2$。这证明 (1) 次式。

特别取 $F$ 为高度 $a>0$ 处 $\Theta$ 的一份小壳代表。由[伸缩判据 (2)](../../20261211-conformal-locality/choice/comparison/generator.md)有
$$
   -\iint |z-y|^2 Q_F(y,z)\,d^2y\,d^2z
         =2\int_a^\infty\!\left(2\pi\int_s^\infty r b_X(r)\,dr\right)ds
                      \ge0.                                       \tag{6}
$$
一处为零即给该切线尺度律。全体对称权的有号积分趋零仍待证，尤其不能仅凭 $k>0$ 判定 $c_F$ 的符号。即使得到各条切线的尺度律，跨切线漂移仍须排除。
