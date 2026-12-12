# 真平面的点标记与两类法向配对

本端 ising-c4-03。取题定模型的任一实际磁切线 $X$，轴距一二点为一，写 $g(r)^2=E[X(0)X(r e_3)]$。本页使用[重权混合](mixing.md)、[平均秩一](annealed.md) 和它们列出的上游，另用 t13s 的[整面](../20261211-tangent-uniqueness/fk/sharp.md)、[挖孔片迹](../20261211-tangent-uniqueness/fk/subplane.md)与 ising-c4-05 在版本 5a2c4d9 的[平方标定](../20261211-ising-c4-05/energy/square.md)。均为条件论证。与 ising-c4-05 的[原格根向远处延伸](../20261211-ising-c4-05/evolution/tilt.md)相反，这里保持宏观远端固定，从**内端**缩小窗口。

## 定义和结论

$\xi$ 是真平面 $P=\{x_3=0\}$ 的迹，$\pi$ 为其律，$\Gamma_\xi$ 表给定它的上半空间协方差。用平方标定稿的光滑概率窗 $A_h^y$，即中心在 $(y,h/2)$，半宽 $h/16$，读数除以 $g(h)$。取
$$
 H_y=A_1^y,\quad b_h(y)=\Gamma_\xi(A_h^y,H_y),\quad
 W_{q,h}(y)=b_h(y)^q/E_\pi b_h(y)^q,\qquad 0<h<h_0 .
$$
$h_0>0$ 取充分小的固定常数。水平面上以 $y$ 为中心、半宽 $s$ 的闭方片为 $Q_s^P(y)$，只读此片外部的资料记 $\mathcal F_s^y$。以下用由可数光滑窗或内含方片生成的原始资料，按各自的概率作完备化。

对每个实 $q$ 有唯一相容的穿孔面概率 $\mu_{q,y}$，使得在 $\mathcal F_s^y$ 上有
$$
 \begin{split}
 d\mu_{q,y}&=L_{q,s}(y)\,d\pi,\qquad L_{q,s}(y)\asymp_q W_{q,s}(y),\\
 E_\pi[W_{q,h}(y)\mid\mathcal F_s^y]
             &=L_{q,s}(y)\,[1+O_q((h/s)^\epsilon)],
                \qquad 0<h\ll s\le h_0 .                          \tag{1}
 \end{split}
$$
第一行比较在完整面资料上按 $\pi$ 几乎处处理解。常数可对有界 $q$ 一致。概率空间可直接取二幂挖孔所余方片读数的可数记录，不主张此时点本身存在磁迹。$\mu_{0,y}$ 正是 $\pi$ 的限制。$\mu_{2,y}$ 与它互奇异，有限分辨率的 Hellinger 亲和度为
$$
   E_\pi\sqrt{L_{2,s}(y)}\asymp \frac{1}{\sqrt s\,g(s)}
                   \le C s^{\alpha-1/2},\qquad \alpha>1/2 .         \tag{2}
$$

对任何固定有界、紧支在正高度的读数 $F$，存在同一枚有界穿孔面读数 $D_yF$，有
$$
 \begin{aligned}
 \frac{\Gamma_\xi(A_h^y,F)}{b_h(y)}&=D_y F+O_F(h^\epsilon)
                                                &&\text{于 }L^\infty(\pi),\\
 \|D_y F-E_\pi[D_y F\mid\mathcal F_s^y]\|_\infty
                                    &\le C_F s^\epsilon .          \tag{3}
 \end{aligned}
$$
版本以第二行的外部近似指定，因而也在每个 $\mu_{q,y}$ 下有定义。允许把 $H_y$ 作 $F$，则 $D_y H_y=1$。对固定读数有两式
$$
 \begin{split}
  \partial_3 E[X(y,0) F]
       &= \partial_3 E[X(y,0) H_y]\int D_yF\,d\mu_{1,y},\\
  e_y(F,G)&= e_y(H_y,H_y)\int D_yF\,D_yG\,d\mu_{2,y}.              \tag{4}
 \end{split}
$$
导数只作用于第一个点的竖直坐标。$e_y$ 是[法向能量](../20261211-ising-c4-05/energy/normal.md)中已经扣除面乘法项的密度。(4) 的两个标定系数均为严格正的常数，不依赖 $y$。尚不能将 $\mu_{1,y}$ 和 $\mu_{2,y}$ 换成共同的原面律。

## 分段以及外部密度

先在格上把所有宏观距离乘以格宽，只在此步骤中用整数取整。下面所说的固定倍率，均允许先将中心轴参考高度换成窗中心高度。以 $Y_t$ 表相应高度的格站除以其 $g_t$。记
$$
     b(a,c)=\Gamma_\xi(Y_a,Y_c),\qquad
     a\ll l\ll c .
$$
由[重权稿的中段分解](mixing.md#中间一圈任意改变)，
$$
       b(a,c)\asymp U(a,l) V(l,c) ,                                \tag{5}
$$
其中 $U$ 是 $Y_a$ 在以 $y$ 为心半宽 $\lambda l$ 的半盒侧顶壁上预测的振幅，$V$ 是 $Y_c$ 在半宽 $2l$ 的半盒侧顶壁上预测的振幅，$\lambda>0$ 为小固定数。前者只读 $Q^P_{\lambda l}$ 内部，后者只读 $Q^P_{2l}$ 外部。它们分别与 $b(a,l), b(l,c)$ 可比。由两段清洁 Harnack 及正窗积分，端点任取上述相同位置的磁平均也有相同比较。又有
$$
          c_1(a/c)^D\le b(a,c)\le C_1(a/c)^{1+\kappa}.             \tag{6}
$$
下界在重权稿已给出。上界先将两点分别投影到自身高度的小固定倍完整清洁盒壁，预测除以相应的 $g$ 后有界，再以[任意场赔率](../20261211-tangent-uniqueness/box/posterior.md)和[自由壁严格幂](../20261211-conformal-locality/surface/arm.md)控制两壁的表差。可缩小 $\kappa>0$。到此所有比较均对任意固定底面图样成立。

在 (5) 取 $a=h,l=s,c=1$，大端用 $H_y$。因 $\pi$ 下 $U$ 和 $\mathcal F_s^y$ 的联合律与乘积律双向可比，将 $b_h^q$ 条件投影到 $\mathcal F_s^y$，得
$$
 E_\pi[W_{q,h}\mid\mathcal F_s^y]\asymp
                  V(s,1)^q/E_\pi V(s,1)^q\asymp W_{q,s}.
                                                                    \tag{7}
$$
所有固定正尺度下均可传到切线。具体地，按整面强收敛，$b_h$ 在片迹耦合中强收敛，磁窗可作高矩截断，(6) 则使固定尺度下任意实次幂一致有界。按挖孔片迹强收敛，对 $\mathcal F_s^y$ 的投影也强收敛。此处可先把极限变量用有界连续的有限片迹柱函数作二次逼近，条件期望的收缩性给出所需推广。因此不必对 $U,V$ 单独取极限。

## 相对 Cauchy 估计

在格上固定 $h'\in[h/2,h]$，$x=h/s$。取一枚轴上参考 $Y_R$，$R$ 是远小于一的固定常数，使 $H_y$ 在所需外区。写 $b=b(h,R)$。用[逐底面秩一 (2)、(6)–(7)](annealed.md)，对 $j=h,h'$ 同时有
$$
      b_j/b=L_j N+O(h^\eta),
      \quad L_j=\Gamma_\xi(A_j^y,Y_R)/b,\quad
      N=\Gamma_\xi(Y_h,H_y)/b .
$$
因磁平均的清洁壁替换有界、支撑仍在固定倍半盒内，可以先把内参考高度换为 $2h$ 再作同样比较。三个系数上下均有正的固定常数界。取
$$
   u=h x^{-1/3},\qquad v=s x^{1/3},\qquad
   t=h x^{-\theta},\qquad T=R x^\theta .
$$
在上述 (7) 中对 $L_j$ 只读 $Q_u^P$ 内，对 $N$ 只读 $Q_v^P$ 外。代价分别为
$$
 C[(h/t)^\eta+(t/u)^\lambda(t/h)^D],\qquad
 C[(T/R)^\eta+(v/T)^\lambda(R/T)^D].
$$
这里只用 $s\le h_0\ll R$，取 $\theta>0$ 充分小，两误差均为 $O(x^{\delta})$。对近似系数可截断到相同正常数区间。于是对任一非负外读数 $J\in\mathcal F_s^y$，按 $b^q$ 重权用[相对混合 (1)](mixing.md)，近端的 $L_j^q$ 可与 $N^qJ$ 分开，相对误差 $O_q(x^{\delta'})$。对 $J=1$ 同样分开再归一，得
$$
       E_\pi[W_{q,h}J]
         = E_\pi[W_{q,h'}J]\,[1+O_q((h/s)^{\delta'})].             \tag{8}
$$
可用非负有界连续外部柱测试传到切线，再按单调类取全记录。将 (8) 用于二幂列以及相邻档内任意两半径，余项可和。结合 (7) 得 (1)。不同孔径间的相容性由取极限给出，按可数有限维分布扩张得所说的概率。

## 一阶和二阶

仍在任意实际切线上，
$$
            E b_s\asymp s/g(s),\qquad E b_s^2\asymp s^3 .          \tag{9}
$$
前式为整面条件独立给出的镜像差 $E[(A_s^y-\vartheta A_s^y)H_y]$。二点在参考距离附近光滑且负径向导数双向有界，见[平方标定稿末节](../20261211-ising-c4-05/energy/square.md#远尾及非退化)。后式引用 ising-c4-05 的[二阶矩 (10)](../20261211-ising-c4-05/second.md)与清洁 Harnack。由 (1) 和 (9) 即有 (2)。全穿孔面上的亲和度不大于任一有限分辨率的亲和度，故互奇异。

## 同一份有号响应

取 $R$ 再小以适应 $F$ 的最低高度。按相对 Cauchy 估计中同一逐底面式，对小窗 $A_h^y$ 和外读数 $F,H_y$，
$$
      \Gamma_\xi(A_h^y,F)/b_h
       =\Gamma_\xi(Y_h,F)/\Gamma_\xi(Y_h,H_y)+O_F(h^\eta).
$$
按[远端比值 (6)](annealed.md)，右侧的两个 $Y_h$ 可以同时改为 $Y_T$，代价 $O_F(T^\eta)$，$h\le cT$。取 $T$ 为 $h$ 的足够大固定倍，便可比较 $h'\in[h/2,h]$ 对应的两枚小窗比。传到切线上任意两固定半径，再求二幂尾和，得 (3) 首行及有界性。若只读 $\mathcal F_s^y$，取 $T=s^\theta$，按[定域式 (7)](annealed.md)在 $Q_s^P$ 内固定任意记录，误差至多 $C_F[T^\eta+(s/T)^\lambda T^{-D}]$。格上用该近似与对外部条件期望的差至多是两倍该界，再按强收敛传递并送 $h$ 趋零，得 (3) 第二行。沿二幂 $s$ 的条件期望在每一对相邻档下相差 $O_F(s^\epsilon)$，因为每一对在较小孔径的记录中可测，该界也在 $\mu_{q,y}$ 下成立。以这些近似的极限作为指定版本。

现在按 (1)、(3)，用固定孔径的外测试逼近，再让孔径趋零，有
$$
  \lim_{h\downarrow0} E_\pi\left[W_{q,h}
                  \prod_{j=1}^k\frac{\Gamma_\xi(A_h^y,F_j)}{b_h}\right]
         =\int \prod_{j=1}^k D_yF_j\,d\mu_{q,y}.
$$
有限个固定读数时取 $s=\sqrt h$ 给一致正幂误差。对 $q=k=1$，左端是镜像差之比，由分离核的一阶导数取得 (4) 第一式。对 $q=k=2$，由[平方标定 (1)](../20261211-ising-c4-05/energy/square.md)取得第二式。各式允许固定清洁磁窗。一般读数的逐底面界从有界连续柱函数传递，可保持同一上确界逼近，在每一固定正尺度取条件期望的二次极限即可。

(1)–(4) 给单一实际切线上的结论。没有假设也没有证明不同切线的穿孔面概率相同。
