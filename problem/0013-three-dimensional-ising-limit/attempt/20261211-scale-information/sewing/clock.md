# 用公平时钟读取反向的单轴伸缩

ising-04，Lacia。研究[题设模型](../../../problem.md)的两份独立样本。场始终是三维最近邻单位耦合、精确临界、零场、无限体积自由态，读数只取坐标平面。时钟独立于原场，只改变取样位置。此页沿用[全尺度磁幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[清洁小盒 (6) 与面迹](../../20261211-tangent-uniqueness/fk/trace.md)、[平稳层转移](../../20261211-c4-01-dilation-order/gauge/layer.md)及其所列候选输入。相邻层全部走一步时的插入与折叠见 10 端[真实格层](../../20261211-ising-c4-10-replica-coupling/boundary/cut.md)。这里用另一种未改变温度的抽样，**导数的每一项只需在同一个概率律下乘一枚取值为零或正负一的变量**。

## 有偏时钟

以 $x_1$ 为时间，$P=\{x_3=0\}$。在整数 $R\to\infty$ 的任意实际切线列上，固定体窗方差一的磁单位为 $1/c_R$，$c_R\asymp g_R$，其中 $g_r^2$ 是轴距 $\lfloor r\rfloor$ 的原二点。用 $1/2<a\le b<3/4$ 表滑动幂，即 $c(r/R)^b\le g_R/g_r\le C(r/R)^a$。$X,Y$ 为该切线的两份独立面迹，$X_R,Y_R$ 为原格上的两份面磁窗，
$$
       X_R(f)=\frac{1}{c_R R^2}\sum_{i,k} f(i/R,k/R)\sigma_{i,k,0}.
$$
取紧支光滑实窗 $q$ 支在 $x_1<0$，其余有限个同类窗 $f_l$ 支在 $0<x_1<T$。根为 $H_R=(X_R(q)+Y_R(q))/2$，相应极限为 $H$。取 $m=\lceil RT\rceil$，让 $\xi_1,\ldots,\xi_m$ 独立且
$$
 P_t\{\xi_j=0\}=1/2,\quad P_t\{\xi_j=\pm1\}=(1\pm t)/4,\qquad
       n_\pm(i)=4\sum_{j=1}^i\mathbf1_{\{\xi_j=\pm1\}}\quad(0\le i\le m).
$$
半数概率两层都停。否则选一个副本前进四格，另一个不动。每层每步平均前进 $1\pm t$ 格。记
$$
 X_R^*(f_l)=\frac{1}{c_R R^2}\sum_{i,k} f_l(i/R,k/R)
                                  \sigma_{n_+(i),k,0},
$$
$Y_R^*$ 用另一份样本及 $n_-$。定义 $D_R^*=X_R^*-Y_R^*$，$S_R^*=X_R^*+Y_R^*$。星号不施于根。对一枚面磁柱多项式 $G(D)=\Phi(D(f_1),\ldots,D(f_l))$，写 $F_R=G(D_R^*)$。固定任何一次有限组这样的窗和多项式，不要求对次数取一致界。

## 结论

只用 $P_0$ 取期望。写 $D=X-Y$，$S=X+Y$。全部原读数的固定阶混合矩趋于相应面迹的矩，包括 $H_R,D_R^*,S_R^*$ 及其固定多项式。另有
$$
 \boxed{\quad
      E_0\left[H_R F_R\sum_{j=1}^m\xi_j\right]
         \longrightarrow
      \left.\frac{d}{dt}\right|_0 E\big[H G(D_t^{(1)})\big],
 \quad
   D_t^{(1)}(z)=X((1+t)z_1,z_2)-Y((1-t)z_1,z_2).
 \quad}                                                        \tag{1}
$$
$G$ 在紧支撑窗上对分布取值，右边用窗换元求导。若 $G,q$ 都在交换两个面坐标下不变，则右边等于
$$
           \tfrac12\left.\frac{d}{ds}\right|_0
                    E\big[H G(X(e^s\cdot)-Y(e^{-s}\cdot))\big].     \tag{2}
$$
这里只对**导数**取半，不将单轴的有限变动当成各向同性运动。证明 (2) 在两个坐标方向分别对窗求导后相加，使用面坐标交换对称性。

## 实时钟的误差幂

对 $r\in[1/2,3/2]$ 记 $f^{[r]}(z)=r^{-1}f(z_1/r,z_2)$。对所有 $|t|\le1/2$，有某个 $\epsilon>0$ 使
$$
       \|X_R^*(f)-X_R(f^{[1+t]})\|_{L^2(P_t)}
                                 \le C_f R^{-\epsilon}.             \tag{3}
$$
另一层同理，$t$ 改成 $-t$。以下都对有限组固定窗取共同幂。

先在原格给出远处的协方差差分。若 $|u-v|_\infty=\ell$，$|u'-u|_\infty+|v'-v|_\infty\le\ell/16$，则
$$
 |E(\sigma_u\sigma_v-\sigma_{u'}\sigma_{v'})|
 \le C g_\ell^2
   \left(\frac{1+|u'-u|_\infty+|v'-v|_\infty}{\ell}\right)^\eta .    \tag{4}
$$
可先只移动一端。将两端分别置于相隔、半宽为 $\ell$ 的固定小比例的两盒，给定盒外后条件独立。移动端用[面迹 (6)](../../20261211-tangent-uniqueness/fk/trace.md)，另一端条件均值至多为全正盒壁臂 $C g_\ell$。若位移与 $\ell$ 之比过大直接用两点上界。重复一次得 (4)。

给每个足够大的 $A$，选 $K_A$ 充分大。除去 $P_t$ 概率 $O_A(R^{-A})$ 的事件，同时有
$$
 \begin{aligned}
  \max_{0\le i\le m}|n_\pm(i)-(1\pm t)i|&\le R^{2/3},\\
  n_\pm(i')-n_\pm(i)&\ge (i'-i)/4
                                \qquad(i'-i\ge K_A\log R).
 \end{aligned}
$$
用独立有界增量的指数估计对各端和区间求和即可。特别每格的重数为 $O_A(\log R)$。在好事件上固定时钟，改将 $X_R(f^{[1+t]})$ 写成对 $f(u)$ 积分后在 $\big(\lfloor R(1+t)u_1\rfloor,\lfloor Ru_2\rfloor\big)$ 取样的读数。格胞求积误差在二次范数为 $O(1/R)$，由原二点行和得到。$X_R^*(f)$ 同样用 $u$ 积分、坐标 $\big(n_+(\lfloor Ru_1\rfloor),\lfloor Ru_2\rfloor\big)$。其代价至多 $C_A\sqrt{\log R}/R$，因为重数至多 $O_A(\log R)$，由
$$
        \sum_{k\in\mathbb Z^2,\ |k|_\infty\le L}
                        G_{\rm lat}(k)\le C L^2 g_L^2 ,
                            \qquad G_{\rm lat}(k)=E\sigma_0\sigma_{(k,0)}
$$
对一端求和即可。

在两个积分读数之差的二阶矩中取 $L=R^{5/6}$。对 $R|u-v|_\infty\le L$，四个非负二点分别作绝对值上盖，在任一已固定的一端附近，各项至多付
$$
            C_A\log R\,\frac{L^2g_{\lfloor L\rfloor}^2}{R^2c_R^2}
                      \le C_A\log R\,(L/R)^{2-2b}.
$$
较远时任一端的两种格坐标相差 $O(R^{2/3})$，由 (4) 给额外因子 $O(R^{-\eta/6})$，未作差的行和只需 $O_A(\log R)$。坏事件上读数绝对值至多 $C R^b$，故 (3) 成立。条件在时钟上对单窗的绝对权用 Wick，即得任一固定阶矩一致有界。具体地，在好事件对绝对窗的二阶矩也可用上述近远分割，或先选一个光滑大窗压住绝对窗，用 (3) 的**逐好时钟**证明。坏事件按所需矩次预选 $A$。于是 (3) 对任一固定有限阶的范数也有正幂，允许缩小之。并用有限乘积差公式得到
$$
 \begin{aligned}
      U_R(t)&=E_t[H_R F_R],\\
      V_R(t)&=E\left[ H_R\,
            \Phi\left((X_R(f_l^{[1+t]})-Y_R(f_l^{[1-t]}))_l\right)\right],\\
      \sup_{|t|\le1/2}|U_R(t)-V_R(t)|&\le C_G R^{-\epsilon_G}.
 \end{aligned}                                             \tag{5}
$$
零处的全部混合矩收敛也由上述估计和面迹输入得到。

## 复参数控制导数

在实区间上的 (5) 自身不能给出导数。令 $T_0$ 为单层平稳可逆转移，先在横截面有限且侧面自由的双向无限柱上取。其构造见[平稳层](../../20261211-c4-01-dilation-order/gauge/layer.md#平稳格层)。两层边际乘积二次空间中，任意相邻两次取样的平均转移为
$$
      K_t=\tfrac12 I+\tfrac14\big((1+t)T_0^4\otimes I
                                    +(1-t)I\otimes T_0^4\big) .
$$
对于所有复数 $|t|\le1$，有 $\|K_t\|\le1$。确实在共同谱点 $a,b\in[0,1]$ 上，
$$
           \left|\tfrac12+\tfrac14 (a+b+t(a-b))\right|\le\tfrac12+\tfrac12\max(a,b).
$$
给每个单项式选定所有被读格站，按时间排序，相同时间的乘法算子合并。各乘法算子的范数不超过一，其间的 $K_t$ 各次幂也如此。根是负时间的读数，可先在时间零条件化，按各站处理仍有一的上盖。故
$$
       |U_R(t)|\le C_G R^{b(1+\deg\Phi)}\qquad (|t|\le1).             \tag{6}
$$
先对固定 $R$ 把有限柱横截面增至全格，任一偏差的多项式系数只用有限个格矩，(6) 不变。$V_R(t)$ 在实邻域内的每个固定阶导数有一致上盖，因为只改变光滑窗。

于是 $U_R-V_R$ 的每个固定阶导数在 $[-1/4,1/4]$ 至多 $C_{G,l}R^B$，**同一个** $B=b(1+\deg\Phi)$ 足够。取步长 $R^{-\epsilon_G/2}$ 的 $l$ 点一阶差分，精确到次数 $l-1$，用 (5) 控制样本、用该导数界控制余项，得
$$
             |U_R'(0)-V_R'(0)|
                \le C_{G,l}(R^{-\epsilon_G/2}
                                 + R^{B-(l-1)\epsilon_G/2}) .
$$
先选 $l>1+2B/\epsilon_G$ 即可。$V_R'(0)$ 只读固定光滑窗和相应的一阶变换，传面迹后即 (1) 右边。$U_R'(0)$ 在原格上直接对独立时钟的密度乘积求导，给左边。此处没有对随机路径作样本导数。
