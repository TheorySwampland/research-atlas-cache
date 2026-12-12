# 真面条件能量的随机测度

**ising-c4-05，条件证明。** 采用[平方标定 (1)](square.md)的同一切线、磁窗 $A_h^y$ 和单位 $d(h)\asymp h^{-3}$，包括所列输入。$F,G$ 是有界正高度紧支读数，$\xi$ 是真平面。记
$$
 V_h^{F,G}(y)=d(h)\Gamma_\xi(A_h^y,F)\Gamma_\xi(A_h^y,G),\qquad
 V_h^F=V_h^{F,F}.
$$
$1/2<\alpha<3/4$ 取[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)中 $g(t)/g(s)\lesssim(s/t)^\alpha$ 的指数，$p>1$ 取[自由壁严格臂](../../20261211-conformal-locality/surface/arm.md)的指数，可缩至 $p<3/2$。以下令 $a=3-2p\in(0,1)$。

**结论。** 存在只读 $\xi$ 的局部有限随机测度 $M^F\ge0$ 及极化 $M^{F,G}$，逐有限组正半定。对每枚固定紧面片 $D$，任意 $1\le q<\infty$ 有 $\eta_q>0$ 使
$$
 \boxed{\quad
 \sup_{|f|\le\mathbf1_D}
 \left\|\int f(y)V_h^{F,G}(y)\,d^2y-\int f\,dM^{F,G}\right\|_{L^q(\pi)}
               \le C_{D,F,G,q}h^{\eta_q}.\quad}                    \tag{1}
$$
上确界只取确定性 Borel 权。且
$$
       E M^{F,G}(dy)=e_y(F,G)\,d^2y,qquad
       E M^F(P)=\langle u_F,A u_F\rangle.                            \tag{2}
$$
特别，单个 $M^F$ 在整面几乎处处总质量有限。对 $M^F$–几乎所有 $y$，几乎必然有
$$
 \boxed{\quad 2p-1\le
    \liminf_{l\downarrow0}\frac{\log M^F(B_l(y))}{\log l}
          \le\limsup_{l\downarrow0}\frac{\log M^F(B_l(y))}{\log l}
                      \le 3-2\alpha <2 .\quad}                     \tag{3}
$$
此处 $B_l$ 是平面半宽 $l$ 方片。故单份底面下的测度无原子且与面积奇异，虽其均值有光滑密度。若 $A^{1/2}u_F\ne0$，测度有正概率非零。并未断言每张记录下都非零。

## 两端与近邻

以下中间估计先在原格取底面为零层，所有半径乘共同格宽，省略取整。$h$ 与其他正尺度先固定再传到切线。记 $X_s^y$ 为 $(y,s)$ 上的自旋除以该尺度的 $g$，$b_y(h,S)=\Gamma_\xi(X_h^y,X_S^y)$。取 $h\ll S$，其中 $S$ 是小于读数最低高度充分多的固定数。按[任意固定底面的相对影响](../oscillation.md)、[贴壁 (1)](../wall.md)和[两段相乘 (7)、(9)–(10)](../second.md)，有
$$
 \begin{aligned}
 |\Gamma_\xi(A_h^y,F)|&\le C b_y(h,S),\\
 b_y(h,S)&\lesssim b_y(h,l)b_y(l,S)
                      &&(h\ll l\ll S),\\
 0\le b_y(h,l)&\lesssim(h/l)^p,\\
 E b_y(h,l)^2&\asymp(h/l)^3,\\
 E b_y(h,l)&\lesssim (h/l)^{1+\alpha}.
 \end{aligned}                                                     \tag{4}
$$
第一行可将 $A_h^y$ 换为支在小清洁盒壁的一致有界预测。第二行先给定半宽 $l$ 的半盒侧顶记录，两端的预测振幅分别由[贴壁 (1)](../wall.md)及[两段比较 (7)](../second.md)上盖。第三行来自共同实场的严格壁臂。末行也可直接用反射，
$$
   E b_y(h,l)=\frac{g_{l-h}^2-g_{l+h}^2}{g_h g_l}.
$$
轴上二点凸且在固定倍数内可比，分子至多 $C(h/l)g_l^2$。

$b_y(h,l)$ 与只读 $B_{c l}(y)$ 的非负函数一致可比，$c>0$ 是任一充分小固定数，取 $X_h^y$ 的侧顶振幅。$b_y(l,S)$ 与只读 $B_{K l}(y)$ 外底面的非负函数一致可比，$K$ 是任一大固定数，用[外点灵敏度 (7)](../second.md)并作固定倍率 Harnack。若 $|z-y|_\infty\le l$，还有 $b_z(l,S)\asymp b_y(l,S)$，只需两端分别沿清洁内区走固定步数。这些比较在两尺度相差足够多时使用。

取紧片中 $n$ 个互异点，$l_i$ 是第 $i$ 点到其它点的最小距离，截在某个小于 $S$ 的固定数，$n=1$ 时直接取该数。由 (4)，当 $h\ll l_i$ 时
$$
       V_h^F(y_i)\le C h^{-3} b_{y_i}(h,l_i)^2 l_i^{2p}.
$$
当 $h\gtrsim l_i$ 时用 $C h^{-a}\le C'l_i^{-a}$。各近端因子以支持 $B_{c l_i}(y_i)$ 的局部量代替，它们到其余所有支撑有固定大倍数的余量，按[相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)逐个剥离并用 (4)。因此
$$
               E\prod_{i=1}^n V_h^F(y_i)
                         \le C^n\prod_{i=1}^n l_i^{-a}.           \tag{5}
$$
对每个固定 $n$ 右侧在紧片上可积。确实展开每点选择一枚不同标签的最近邻，各项是一张出度至多一的有向图。依次对入度零的点积分，一条单边只花可积核的行和。余下的环先积任一点，按 Cauchy 付平方核行和，因 $2a<2$，其后按路径积分即可。于是 $\int_D V_h^F$ 的各固定矩有一致上盖。

## 只乘外部面函数的均方标定

设 $h\le k\le2h\ll v\ll1$。对只读 $B_v(y)$ 外的任意非负有界面函数 $W$，有
$$
    |E[(V_h^F(y)-V_k^F(y))W]|
              \le C v^{-6}(h/v)^\delta E W                         \tag{6}
$$
对某个 $\delta>0$。下面给出原格证明，其中 $d(h),d(k)$ 暂用[平方稿](square.md)相同的参考比，分子取固定切线上的 $e_0(A_1,A_1)$，分母在当前格上计算。分母与 $h^3,k^3$ 一致可比。

在 ising-c4-03 的[平均秩一 (2)、(6)–(7)](../../20261211-ising-c4-03-even-channel/annealed.md)中，内半径取 $k$，外参考尺度 $L=c_0 v$，$c_0$ 充分小。写 $b=b_y(k,L)$，$P_2=E b^2\asymp(h/v)^3$，$d\pi_2=b^2d\pi/P_2$。内端读数取 $A_i^y$，$i=h,k$。外端 $J$ 取 $F$ 或 $H=A_1^y$。磁窗均可用清洁小盒壁上的等价预测。该稿给出
$$
    \Gamma_\xi(A_i^y,J)=
       b\left[L_i N_J+O((h/v)^{\delta_0})\right],
$$
$L_i,N_J$ 一致有界，仅读 $B_v$ 中互隔严格幂半径比的内记录及其远方记录，$N_J$ 也可读 $B_v$ 外。$L_i$ 与 $J$ 无关，$N_J$ 与 $i$ 无关。由 (4) 的局部替身及相对混合，$E_{\pi_2}W\le C E W$。用[重权相对混合 (1)](../../20261211-ising-c4-03-even-channel/mixing.md)分开 $L_i^2$ 和 $N_J^2W$，得到
$$
  E[\Gamma_\xi(A_i^y,J)^2 W]
     =P_2\left[L_i'\,E_{\pi_2}(N_J^2W)
                   +O((h/v)^{\delta_1}E W)\right],
               \qquad L_i'=E_{\pi_2}L_i^2 .
$$
对 $J=H,W=1$，除 $P_2$ 后左侧与 $v^3$ 可比。对 $J=F$ 和原 $W$，以这两式取比，比较 $h,k$，主项相同。直接交叉相乘只需支付分母乘积的倒数 $C v^{-6}$，故有 (6)。不要求 $W$ 的上确界与均值可比。

## 另一端记录的补洞

取第二点 $z$，记 $d=|y-z|_\infty\wedge c_1$，$c_1$ 充分小。先设 $h\ll v\ll d$，$i\in\{h,k\}$。将 $B_v(y)$ 内的底面记录填成固定图样，记 $V_i^F(z)$ 的所得量为 $W$。则
$$
   E W\lesssim d^{-3},\qquad
   E[(V_h^F(y)+V_k^F(y))|V_i^F(z)-W|]
                          \lesssim (v/d)^\alpha d^{-6}.             \tag{7}
$$
证明时取 $z$ 处半宽 $c_2 d$ 的半盒侧顶面 $S_z$。给定此面后，$A_i^z$ 的预测未变，其振幅至多 $C b_z(i,c_2d)$。$F$ 的预测在任一 $S_z$ 取值下改变至多 $C(v/d)^\alpha$，而 $S_z$ 的边际密度比为 $1+O((v/d)^\alpha)$。两者均用[共同实场相对表](../../20261211-tangent-uniqueness/box/posterior.md)，因为改动片与所测记录都隔开正比例的 $d$。给出 $S_z$ 后两端分开，于是把前一预测减常数，再比较两个协方差，得到
$$
    |V_i^F(z)-W|\lesssim (v/d)^\alpha i^{-3} b_z(i,c_2d)^2,
       \qquad W\lesssim i^{-3} b_z(i,c_2d)^2 .
$$
两者右端可用同一局部上盖。$y$ 处也只保留半宽 $c_2 d$ 的近端因子。两局部函数分离，平方均值各按 (4) 支付，得 (7)。

由 (6) 应用于 $W$ 并用 (7)，
$$
     |E[(V_h^F(y)-V_k^F(y))V_i^F(z)]|
           \lesssim v^{-6}(h/v)^\delta d^{-3}
                        +(v/d)^\alpha d^{-6}.                      \tag{8}
$$
在固定 $h,k,y,z$ 下，(5)、(8) 左侧只读真实条件均值。先对有界连续柱函数用[整面强收敛 (7)](../../20261211-tangent-uniqueness/fk/sharp.md)，各个磁窗用 Wick 高矩作截断，再用同上界柱函数逼近一般读数即可传到切线。无需假设补洞图样有独立的连续极限。

## 二阶极限及随机测度

当 $d\le h^\omega$，两尺度的每个交叉二点用 (5) 同样的证明，上盖 $C d^{-2a}$。这里用 (5) 的证明时可给不同点取 $h$ 或 $k$，近邻半径不变。对 $D\times D$ 中此带的积分至多 $C_D h^{(2-2a)\omega}$。当 $d>h^\omega$，取 $v=h^\rho$，先取 $0<\rho<\delta/(12+2\delta)$，再取 $\omega>0$ 足够小使 (8) 两项均有严格正幂。于是
$$
     \iint_{D^2}|E[(V_h^F(y)-V_k^F(y))(V_h^F(z)-V_k^F(z))]|\,dy\,dz
                            \le C_D h^{2\eta_2}.
$$
任意确定有界权的积分均有相同的二阶 Cauchy 费用，二幂求和给极限。按 (5) 的高矩界插值得 (1) 的各固定 $q$ 及某个正幂。

对可数稠密紧支连续测试和可数紧集上的质量上盖，可沿一列几乎处处同时取该极限，正性给局部有限随机测度。期望按[平方标定 (1)](square.md)得到 (2)。对任一固定紧支有界 Borel 测试，用连续测试在面积一次范数中逼近，由均值密度在紧片上一致有界，随机积分在一次范数中逼近，故之前的二阶极限就是所构造的测度积分。极化并对任一有限组取有理线性组合即得正半定。所有测度均可选为 $\xi$ 的函数。

## 支撑维数

对 $0<l\ll S$ 和 $h\ll l$，$z\in B_l(y)$，按 (4) 把 $V_h^F(z)$ 上盖为
$$
              C h^{-3} U_z^2 W_y^2 .
$$
其中 $U_z$ 只读 $B_{c l}(z)$，$E U_z^2\lesssim (h/l)^3$。$W_y$ 只读 $B_{K l}(y)$ 外，$E W_y\lesssim l^{1+\alpha}$，$E W_y^4\lesssim l^{3+2p}$，由 (4) 的二阶矩与上确界相乘。对任意非负近端函数，乘 $W_y$ 的均值按相对混合至多花两均值乘积的固定倍。于是
$$
 \begin{aligned}
 E\sqrt{M^F(B_l(y))}&\le C l^{1/2+\alpha},\\
 E[M^F(B_l(y))^2]&\le C l^{1+2p}.
 \end{aligned}                                                      \tag{9}
$$
第一式先取 $W_y$ 再对近端积分用 Jensen。第二式中，$\int_{B_l(y)} h^{-3}U_z^2 dz$ 的二阶矩至多 $C l^{-2}$。这是 (5) 的两点证明以 $l$ 为外尺度、将长度换成 $l$ 单位所得。确切地可取 $U_z$ 为 $b_z(h,l)$ 对应的局部侧顶振幅，$U_z\lesssim b_z(h,l)$。先在原格用积分形式，再以固定正 $h,l$ 传极限，读数与预测在各固定点强收敛且有统一各固定次矩上盖，最后用 (1) 送 $h\downarrow0$。

取固定大框的边长 $l$ 二幂格片，记每片质量为 $m_i$，同心四倍片质量为 $m_i^+$。若 $d>3-2\alpha$，则
$$
          E\sum_{m_i<l^d}m_i\le C l^{d/2-3/2+\alpha}.
$$
若 $d<2p-1$，则
$$
           E\sum_{m_i^+>l^d}m_i\le C l^{2p-1-d}.
$$
均由 (9) 得到，且可按二幂求和。因此几乎处处对测度典型点，第一种轻片与第二种重片只出现有限次。取可数阈值并在相邻二幂间夹逼，得到 (3)。每个 $d>3-2\alpha$ 的非轻片至多 $M^F(P)l^{-d}$ 枚，所以存在一份满质量集合的 Hausdorff 维数至多 $3-2\alpha$。下界排除原子。

本页尚未使用跨尺度场律相同的假设。式 (3) 反而说明不能把条件能量当做对面积有密度的普通梯度平方。
