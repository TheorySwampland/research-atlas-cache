# 真抛物线荷在软真空放大中的谱下盖

Lacia。题定三维最近邻临界零场自由态的实际切线列 $X_i\to X$。使用[任意本征值的零向平均 (1)–(3)](nullmean.md)、[08 真抛物线荷的谱紧空间 (1)–(2)][tight]、[08 截锥代数及剖面 (1)–(2)][profile]和各自候选前提。本节不需要角紧性，允许 $b_i\to0$ 的非真空腿。本端与 t16x 主端讨论时，后者建议把半轴解析中的三个时间分开。下面按三份时间先取两份相同正虚值，再从第三份的实开区间取回指数矩。

## 结论

$P_n$ 表一根固定零轴的真抛物线荷谱紧投影。在能量紧超积的 $\mathcal P=P_n\mathcal L$ 内记
$$
   Q=\lim Q_i,\qquad Q_i=b_i(Y_i^2+\Lambda_i^2),\qquad
    V(t)=e^{itQ},\qquad E=\mathbf1_{\{b=0\}}|_{\mathcal P}.
$$
$Q$ 的极限按有界连续谱演算读取。在 $P_n$ 上该演算由 [08 谱紧 (4)][tight] 的截断保持能量紧性，紧支光滑函数先逐列作用，再按谱尾得到全部有界连续函数。具体在有界 $Q_i$ 段的平滑截断内，$e^{itQ_i}$ 的半阶图上盖可用该稿的相位估计，常数允许依赖所留段。$Q$ 与 $b$ 强对易。令
$$
    \mathcal E=E\mathcal P,\qquad K=Q|_{\mathcal E},\qquad
                          S(t)=e^{itK}.
$$
$\mathcal E$ 包括真空，也包括可能的有能量零纵动量向量。真空有 $K=0$。

用 07 的提升 $\pi$。先取实时间磁指数酉生成的局域代数，$P_n$ 与其提升交换。后文只需右楔和左楔内的这两批元各自在物理真空上循环。由 [零向平均 (1)](nullmean.md)，对 $\psi=A\Omega_X$ 有等距放大
$$
     J(\psi\otimes\eta)=\pi(A)\eta,\qquad
     J_\psi\eta=J(\psi\otimes\eta),\qquad \eta\in\mathcal E .
$$
用极化和上述循环性即得 $J:\mathcal H_X\otimes\mathcal E\to\mathcal P$。沿用 $u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$ 的规范。则
$$
 \boxed{\qquad
   \mathbf1_{\{Q<L/2\}}\,J(1\otimes\mathbf1_{\{K\ge L\}})=0
                                \qquad(L>0).
   \qquad}                                                          \tag{1}
$$
这对**原二阶矩**成立，未把它换成在有限横窗内用单调极限取到的二阶矩。等价地，对任一 $z$ 若 $Q\le R$，则 $J^*z$ 的旁观荷 $K\le2R$。未断言 $J$ 的像约化 $Q$。更精确地，置
$$
              W_\psi(z)=J_\psi^* e^{izQ}J_\psi,\qquad \Im z\ge0 .
$$
有
$$
 \boxed{\qquad
       \| e^{\tau K/2} W_\psi(i\tau)\|
                               \le \|\psi\|^2\quad(\tau>0).
       \qquad}                                                      \tag{2}
$$
式中包含像在无界因子的定义域内。

## 两份真空波与第三个时间

略去 $\pi$。取 $A$ 为右楔 $u<0<v$ 内紧定位的有界元，$B$ 为左楔内紧定位的有界元，先用上面磁指数酉的有限线性组合及其乘积。设 $\psi=A\Omega_X,\ \varphi=B\Omega_X$。令 $B_v=e^{ivb}B e^{-ivb}$，$v\le0$。有 $\epsilon=\epsilon(A)>0$ 使
$$
                 [\,V(y) A V(-y),B_v\,]=0
                              \qquad(y>-\epsilon).                   \tag{3}
$$
这里 $y$ 是荷参数。确实 $A$ 的定位严格包含在剖面 $\epsilon x_\perp^2$ 的变形楔内，只须 $\epsilon$ 充分小，$x_\perp$ 为横坐标。共轭后剖面为 $(\epsilon+y)x_\perp^2$，仍在右楔内。原网中使用该定位的提升即可，因 $P_n$ 与两份局域提升交换，共轭酉在 $\mathcal P$ 上由原列传递。逐列固定支撑可以先用紧支光滑测试的磁指数酉，它们及伴随在物理柱上强收敛并保持能量紧，[07 局部正规 (1)][local] 给同一提升。$\epsilon$ 与 $B$ 无关。

令 $x=z=i\tau$，在 $0\le\Im y\le\tau$ 取
$$
  F_R(y)=\frac1R\int_{-R}^0
           E A^* V(x-y)B_v^* V(y) A V(z-y)B_v E\,dv
                     \quad\text{限制于 }\mathcal E .
$$
各 $V$ 参数均在闭上半平面，故 $F_R$ 在开带弱全纯，闭带上逐向量配对连续。对实 $y>-\epsilon$，(3) 给
$$
  F_R(y)= E A^* V(x) A V(-y)\left[
           \frac1R\int_{-R}^0 \tau_v(B^* V(z)B)\,dv\right]E .
$$
$V$ 与 $b$ 对易。对最右侧 $E$ 内的向量用平均遍历，有
$$
                  F_R(y)\longrightarrow
                   W_\psi(i\tau)S(-y)W_\varphi(i\tau).              \tag{4}
$$
在每个固定输入上，此收敛对所示实 $y$ 一致。这里若预先合并三份时间，就不能保持中间的 $V(y)$ 在上半平面内。

## 按第二份真空向量的范数取极限

任取单位 $\eta,\eta'\in\mathcal E$。在闭带上，以中间的 $V(y)$ 为收缩，矩阵元受
$$
 \left[\frac1R\int_{-R}^0
               \|B_v V(x-y)^* A\eta\|^2\,dv\right]^{1/2}
 \left[\frac1R\int_{-R}^0
               \|A V(z-y)B_v\eta'\|^2\,dv\right]^{1/2}
                                                                    \tag{5}
$$
控制。第二因子至多 $\|A\|\|\varphi\|$。第一因子由[零向平均 (3)](nullmean.md)作用于 $B^*B$，趋于 $\|\varphi\|\|V(x-y)^* A\eta\|$。对固定 $A,B,\eta$，此处闭带内每个紧集上的收敛一致，因相应测试向量跑在范数紧集内。故 (5) 的上极限至多
$$
                     \|A\|\,\|\psi\|\,\|\varphi\|^2 .
                                                                    \tag{6}
$$
在上边 $y=s+i\tau,\ s>-\epsilon$ 有更好上盖。由 (3)，
$$
 A V(-s) B_v\eta'
          =V(-s) B_v V(s) A V(-s)\eta' .
$$
故第二因子也可用同一平均，极限为 $\|\varphi\|\|\psi\|$，因为 $V(-s)\eta'\in\mathcal E$ 是单位向量。第一因子同样。于是上边在该实开段的紧子集内，(5) 的上极限至多 $\|\psi\|^2\|\varphi\|^2$。

固定 $A$，先固定 $B$ 令 $R\to\infty$ 取标量矩阵元的全纯正常族极限。用 (4)、(6)，所得开带函数以 (6) 为上盖，连续至下边的该实区间且边值为 (4) 的矩阵元。上边在对应区间的模上极限以 $\|\psi\|^2\|\varphi\|^2$ 为界。再用左楔真空循环性选取 $B_j$，只要求 $\varphi_j=B_j\Omega_X\to\psi$。第二次正常族极限得到函数 $F$，使
$$
 \begin{aligned}
   F(s)&=\langle\eta,W_\psi(i\tau)S(-s)W_\psi(i\tau)\eta'\rangle
                                                    &&(s>-\epsilon),\\
   \limsup_{h\uparrow\tau}|F(ih)|&\le\|\psi\|^4 .
 \end{aligned}                                                       \tag{7}
$$
为明确两次边界传递，可在所取边的任一内点作贴边小半盘。对上边用模的次调和上盖，直径用改进界，圆弧用 (6)，先取极限后让内点趋于直径。下边对函数减去该点目标值作同一处理，直径误差可由连续性任取小。第一遍的上盖在固定紧半盘内只多 $o_R(1)$，第二遍的上盖与 $\|B_j\|$ 无关。因而两遍的上边估计都可用同一个半盘的调和测度，保留 (7)。不需要一列共同有界的左楔代表。

## 从实区间到指数矩

在 (7) 取 $\eta'=\eta$。令 $d\nu$ 为 $K$ 在向量 $W_\psi(i\tau)\eta$ 上的正谱测度。函数
$$
                         \int_0^\infty e^{-is\kappa}\,d\nu(\kappa)
$$
在 $\Im s<0$ 全纯，实边连续，且在含零的实开段与 (7) 匹配。用 Morera 即得过实轴全纯。故对 $0\le h<\tau$ 有
$$
                           F(ih)=\int e^{h\kappa}\,d\nu(\kappa).
$$
确实从负 $h$ 向零走，各阶导数以单调收敛给出对应正矩，由圆盘内 Cauchy 上盖有共同正的收敛半径。若可积指数的上端小于 $\tau$，在此上端从左走到边界重复同一论证便能再延伸一段。最后 $h\uparrow\tau$ 用 (7)，得到 (2) 对上述 $\psi$ 成立。由右楔真空循环性逼近所有 $\psi$，$W_\psi(i\tau)$ 按算子范数连续，先对 $K$ 取有界谱截断再撤去即可。

给定 $\eta$ 在 $K\ge L$，由 (2) 及伴随次序，
$$
   \langle J_\psi\eta,e^{-\tau Q}J_\psi\eta\rangle
          =\langle\eta,W_\psi(i\tau)\eta\rangle
                    \le \|\psi\|^2\|\eta\|^2 e^{-\tau L/2}.
$$
取 $\tau\to\infty$ 得 (1)，再以张量的闭张成恢复整个相应谱段。这里是谱支撑结论，没有把无界 $e^{\tau K}$ 直接夹进两个压缩之间。

[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
