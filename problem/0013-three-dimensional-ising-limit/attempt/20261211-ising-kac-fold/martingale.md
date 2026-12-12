# 磁响应的正鞅与两份差观测的重叠

最近邻临界三维零场自由原格。前两节只用有限份自旋记录、铁磁正关联和[单层创新表示][innovation]，不要求观测站独立。后两节采用[两点弱键 (5)–(7)](contact.md)所引的原格历史估计。这里用两个**相互独立**的滤过，末端才给定差值。t13s 的[配平时钟][clock]则在每一步自适应地维持同一报告概率。

## 一个正鞅

取 $X\in\mathbb R^m$，每个坐标是某个原格自旋乘正数，允许同站重复。另取一枚原格自旋 $S$。允许初始共同实场。写 $q=\|X\|^2$，这是常数。给定外源 $h$，令
$$
       L_h(y)=E e^{X\cdot y+h S},\qquad
       m_h=\nabla\log L_h,\quad C_h=\nabla^2\log L_h,\quad
       c_h=\partial_h m_h,\quad b_h=\partial_h\log L_h .
$$
省略下标时 $h=0$。$C_h,c_h$ 是后验中的 $X$ 协方差与 $X,S$ 交叉协方差，逐项非负。用同一布朗运动解
$$
         dY_t^h=dB_t+m_h(Y_t^h)\,dt,\qquad Y_0^h=0 .
$$
给定 $h$ 的路径与先按 $e^{hS}$ 倾斜抽信号再观察 $tX+W_t$ 同律，因 $q$ 固定。有限表上漂移及全部正阶导数有界，允许逐路径取参数导数。记 $Y=Y^0$。有
$$
 \begin{aligned}
       H_t&=\partial_h Y_t^h\big|_0,\qquad H_0=0,\\
       \dot H_t&=U_t=c(Y_t)+C(Y_t)H_t,\\
       \boxed{\qquad U_t\text{ 是逐坐标非负的连续鞅},\qquad
                                  E U_t=c(0)=\operatorname{Cov}(X,S).\qquad}
 \end{aligned}                                                       \tag{1}
$$
非负性由常微分方程正系数得到。对每个 $h$，$m_h(Y_t^h)$ 是同一 $B$ 过滤下的后验均值鞅，
$$
           d m_h(Y_t^h)=C_h(Y_t^h)\,dB_t .
$$
对 $h$ 微分即得 (1)。任意有限时间内导数有确定上盖，故可在二次均方下作差商。显式写作 $C_t=C(Y_t)$、$c_t=c(Y_t)$，其漂移分别为 $-C_t^2dt$ 和 $-C_t c_tdt$，与 $C_t\dot H_tdt$ 恰好抵消。这里的鞅是速度，下面出现的位移是它的时间积分。

对任一有界导数的光滑 $F$ 有
$$
      E[F(Y_t/t)(S-ES)]
                =E[\nabla F(Y_t/t)\cdot H_t/t].                      \tag{2}
$$
左边采用信号加噪声生成律，右边采用创新生成律。两边都是同一均值的源导数。因而 $H_t/t$ 是一份逐坐标正的输运表示。将 $S$ 换成非负自旋线性组合，(1)–(2) 不变。

## 只算一张格的热方程

$\phi_t$ 为方差 $tI$ 的标准热核。令
$$
  p_t(y)=\phi_t(y)e^{-tq/2}L_0(y),\qquad
  V_t(y)=\phi_t(y)E[H_t\mid Y_t=y],\qquad
  W_t(y)=e^{-tq/2}L_0(y)V_t(y).
$$
$W_t$ 这里表示向量密度，和上节的生成噪声分开。则
$$
 \boxed{\quad
   \partial_t V_t=\tfrac12\Delta V_t+C V_t+c\phi_t,\qquad V_0=0,
          \qquad W_t=p_t E[H_t\mid Y_t=\cdot].
 \quad}                                                             \tag{3}
$$
给出末值 $y$ 时，整个观测路径是从零到 $y$ 的普通布朗桥。确实，在 $sX+W_s$ 中，$W_s-(s/t)W_t$ 与信号和末值均独立。故 $V_t$ 可直接用普通布朗运动路径及 (1) 的常微分方程计算，取末点带权密度。对光滑紧支检验用乘积公式即得 (3)。有限维的有界系数下也可将 (3) 按热核迭代，每一项非负。等价地
$$
 \begin{aligned}
 \partial_t W_t
     &=\tfrac12\Delta W_t-\operatorname{div}(m W_t)+C W_t+c p_t,\\
                 -\operatorname{div}W_t&=p_t(b-ES),\qquad
                        \int W_t\,dy=t\,c(0).
 \end{aligned}                                                       \tag{4}
$$
首式的散度逐分量作用于速度场 $m$ 乘向量的各分量，用 $\Delta L_0=qL_0$。第二行分别由 (2) 和 (1)。这给出单格上显式的正密度，未要求某个热方程最优。

## 最后给定两份独立报告之差

现取独立两层 $X,Y$，在同一个坐标表上观察，外站各记 $S_X,S_Y$，初始零场。为避免观测路径名与场名混淆，观测末值改记 $A_t,B_t$，创新和噪声在两层间独立。设
$$
         D_t=(A_t-B_t)/t,\qquad
         L(z)=\sum_i w_i z_i,\quad w_i\ge0,\qquad
         h_j=w^{\mathsf T}c^j(0)>0\quad(j=X,Y).
$$
在“位置 $i$、差末值 $u=A_t-B_t$”上定义两个概率
$$
      P_{t,i}(u)=\frac{w_i}{t h_X}
                        (W^X_{t,i}*\check p^Y_t)(u),\qquad
      Q_{t,i}(u)=\frac{w_i}{t h_Y}
                        (p^X_t*\check W^Y_{t,i})(u),                 \tag{5}
$$
$\check f(u)=f(-u)$。两者逐项非负且归一，由 (4)。只需解两份单层线性方程。写
$$
              J_t=\sum_i\int \min(P_{t,i},Q_{t,i})\,du .
$$
若 $T$ 是奇的且 $T,L-T$ 均非减，则
$$
 \boxed{\quad
 \left|\frac{E[T(D_t) S_X]}{h_X}
         +\frac{E[T(D_t) S_Y]}{h_Y}\right|\le 1-J_t .
 \quad}                                                             \tag{6}
$$
确实，(2) 作用于第一层和第二层，第二层多一个负号，得到左边为 $\left|\sum_i\int r_i(u)(P_{t,i}-Q_{t,i})\,du\right|$，其中 $r_i(u)=\partial_iT(u/t)/w_i\in[0,1]$。零权项省去。光滑逼近或 Lipschitz 函数的几乎处处可微性处理一般 $T$。注意积分中仍保留位置标签，两个卷积只在差末值坐标上作。这里用的是可行梯度的上确界不超过任意 $[0,1]$ 表的上确界，未声称等号。

## 原格历史给 $J_t$ 的上盖

沿用[弱键原格](contact.md)，$S=kR$，$S_X=\sigma_p,S_Y=\tau_q$。取所有细格胞作共同分割，以归一指标为基，$X_i=S^{-3/2}u_R\sigma_{\lfloor i/k\rfloor},Y_i=S^{-3/2}u_S\tau_i$。$L$ 是对粗胞均值施加该稿的 $g$ 权，实际 $w_i=S^{-3/2}$ 乘相应粗胞上的 $g$ 平均。因此 $h_X,h_Y$ 与该稿完全相同。若
$$
             t\ge R^3/\min\{u_R^2,(u_S g_k)^2\},                     \tag{7}
$$
则对每个 $\epsilon>0$ 有常数与 $t,R,k$ 无关，使
$$
             \boxed{\quad J_t\le
                     C_\epsilon e^{-c_\epsilon H_\epsilon(R,k)} .
                    \quad}                                         \tag{8}
$$
例如取 $t=C R^{3-2a}$ 一致足够，$a>1/2$ 取[严格幂](INDEX.md)中的下指数。上盖的方向是不同切线造成的损失，所要的下盖未得。

为证 (8)，仅需核实[弱键 (7)](contact.md)在带噪表仍成立。给定原格，$D_t$ 的各细胞有独立的方差 $2/t$ 的归一坐标噪声，分给两层各 $1/t$。每层的粗胞平均噪声方差是 $R^3/t$，由 (7) 不超过该层初始读数的平方尺度。于是直接用[二值仪器稿 (3) 的树证明][calibrate]，把二值仪器的噪声换成独立高斯。远端系数没有改变，各层的局部私有噪声在分离盒内独立，初始二阶上盖保持，各自同时翻号保持奇性。末端固定窗的新增均方根误差至多 $C/\sqrt t\le C R^{p/2-3/2}$，由 $u_R\le C R^{p/2}$。按弱键稿相同的末窗收缩，得到 $F$ 满足
$$
             \|F(D_t)-L(X)-L(Y)\|_2
                        \le C_\epsilon e^{-c_\epsilon H_\epsilon},
            \qquad T=(F+L)/2,\quad T,L-T\text{ 均非减}.
$$
将 (6) 用于 $T$。上述误差分别用[弱键 (6)](contact.md)除以两层各自的 $h_X,h_Y$，该式对独立噪声可先条件积分。左边至少为 $1-C_\epsilon e^{-c_\epsilon H_\epsilon}$，证明 (8)。

在完全相同的网格和权重上，$J_t=1$，因为零场 $p_t,W_t$ 都是偶函数，(5) 中两卷积相同。一般情形若能在 (7) 范围内对 $J_t$ 取得[弱键稿末节](contact.md)的两档下盖，按 (8) 即得 C。这里的未知量已经是**完全指定的两个正密度卷积**，无需另作保序最优化。

[innovation]: ../20261211-tangent-uniqueness/box/innovation.md
[clock]: ../20261211-tangent-uniqueness/transport/dynamics-clock.md
[tree]: ../20261211-tangent-uniqueness/transport/tree.md
[mesh]: ../20261211-tangent-uniqueness/transport/mesh.md
[calibrate]: ../20261211-tangent-uniqueness/transport/calibrate.md
