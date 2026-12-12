# 随两胞距增长的随机门槛数

ising-04，Lacia。沿用[固定道数 (1)](rank.md)的模型、记号及候选输入，另用[有序壁差 (1)–(6)](chain.md)、[同心壳 (3)](stack.md)、[强场扇区 (1)–(4)](sector.md)。本页把阶数代价限制为多项式，不要求正源列有任何首根留量。

## 结论

在题定三维最近邻单位耦合、精确临界、零场、无限自由原格，取两份非零非负有限站表 $h,k$，各支在 $B_r(0)$。平移第二胞至 $L e_1$。用 $a=|h|, b=|k|$ 表质量，$J_s(L)$ 表两胞共同乘 $\sqrt s$ 后的交叉压强，$l(s)=Q(\sqrt s h)/\sqrt s,\ m(s)=Q(\sqrt s k)/\sqrt s$。写 $R_n F=F(0)-\sum_{j<n}[x^j]F(1-x)$，
$$
      N=n+1,\qquad C_n=R_n(J_s/s),\qquad U_n=R_n(lm)>0.
$$
取[有号图样][signed]中的正幂 $\gamma$，必要时减至 $1/2$。每个固定 $d\ge0$，任意整数 $n\ge1$ 及 $L\ge C N^{16} r$，有
$$
  \boxed{\qquad
     L^d\left|\Delta^d(C_n-q_L U_n)\right|
              \le C_d\, N^{7+16\gamma} (r/L)^\gamma q_L U_n .
   \qquad}                                                         \tag{1}
$$
$\Delta$ 为沿轴的一步前差。因 $(-1)^d L^d\Delta^d q_L\asymp_d q_L$，在 $L/r\to\infty$ 时允许 $n\le (L/r)^\eta$，任意固定 $0<\eta<\gamma/(7+16\gamma)$，同时得到相对渐近式及严格符号。若用实际切线的光滑非负紧支体窗，分别用轴二点和普通导数，(1) 保持。由[随机门槛公式](rank.md#结论)，$C_n$ 对应 $n$ 道独立门槛的最大值，取双胞的读数减两份单胞。任意共同剂量均可并入两窗，常数不变。

## 两胞共用权

记 $D_j(h)=R_j l,\ D_j(k)=R_j m$，置
$$
   w_j=\tfrac12(D_j(h)/a+D_j(k)/b),\qquad \lambda=w_1 .
$$
$w_0=1$，且 $w_j$ 为 $[0,1]$ 上某个概率的矩，由[同心壳 (1)](stack.md)。故 (1) 所需的乘积估计均可使用[有序壁差 (1)](chain.md)。对 $j<n$ 取 $[F]_j=[x^j]F(1-x)$，$\|F\|=\max_{j<n}|[F]_j|/w_j$，有
$$
       \|F G\|\le N\|F\|\|G\|,\qquad \|sF\|\le 2\|F\|/\lambda,
              \qquad U_n\ge ab w_n.                                \tag{2}
$$
末式由两份正系数的计数之和，见[固定道数 (2)](rank.md)。对 $L$ 的差分都可同时在 $L,\ldots,L+d$ 使用相同上盖，选定两侧壳和格面后，只改变两格面之间的层数。

## 质量适中时

先令 $g_r a,g_r b\le C_* N$，取整数 $R=\lceil C_1 N^{16} r\rceil$，$L$ 充分大倍于 $R$。按[同心壳 (4)](stack.md)同一计算，
$$
                  q_r ab/\lambda\le C N^2 .                        \tag{3}
$$
以 $f,e$ 和 $\tilde f,\tilde e$ 表两胞在 $2R$ 壳上的奇偶读数，$E_0 e=E_0\tilde e=0$。写 $[F,H]_L=E_0[F\,\tau_L H]$。于是
$$
       A(s,L)=(e^{J_s(L)}-1)/s
              =[f,\tilde f]_L+s[e,\tilde e]_L .
$$
正点余项作用于奇部配对后恰为
$$
       [R_n f,\tilde f(0)]_L+
                       \sum_{j<n} [[f]_j,R_{n-j}\tilde f]_L .
$$
由[同心壳 (3)](stack.md)和[格面配对 (4)](speed.md)，磁荷首项为 $q_L U_n$，其余项作 $L^d\Delta^d$ 后至多
$$
       C_d N^7(R/L)^\gamma q_L ab\, w_n .
$$
每个配对的代价中各有 $N^3$，求和不超过 $N$ 项，$w_j w_{n-j}\le w_n$。这里用有号图样时内壳半径为 $2R$，常数不依赖 $R/r$。

在两边都传到距本胞约 $L/3$ 的格面后，奇读数在 (2) 范数中分别受 $C N^3 g_L a$、$C N^3 g_L b$ 控制，偶读数受 $C N^7 q_L a^2$、$C N^7 q_L b^2$ 控制。奇部用一般臂，偶部用[偶融合][fusion]，分别从壳上多付 $C g_L/g_R$、$C q_L/q_R$。因此对 $0\le i\le d$，
$$
 \begin{aligned}
      L^i\|\Delta^i[f,\tilde f]_L\|
                           &\le C_d N^7 q_L ab,\\
      L^i\|\Delta^i[e,\tilde e]_L\|
                           &\le C_d N^{15} q_L^2 a^2 b^2 .
 \end{aligned}                                                       \tag{4}
$$
这些差分只对格面间的正转移求差。偶部在 $R_n$ 的贡献取第二行第 $n-1$ 阶系数的相反数，代价至多
$$
           C_d N^{17}(q_L/q_r) q_L ab\,w_n ,
$$
用 (3)。同时 $L^i\|\Delta^i A\|\le C_d N^7 q_L ab$，因为多出的 $N^{10}q_L/q_r$ 可用距离假设控制。

对数的高次项写成
$$
     J_s/s-A=s\,H,\qquad
      H=\sum_{j\ge0}\frac{(-1)^{j+1}}{j+2}(s A)^j A^2 .
$$
在 (2) 的乘法下，一次乘 $sA$ 的代价至多 $C N^8 q_L ab/\lambda\le C' N^{10} q_L/q_r$，可取至 $1/2$ 以下。对差分使用乘积公式，$j+2$ 个因子中至多 $d$ 个需改用 $C_d$，项数至多 $C_d(1+j)^d$。故 $L^d\|\Delta^d H\|\le C_d N^{15}q_L^2a^2b^2$。在 $s=1$ 附近确是原对数，零处只用 $sH$ 为零。$R_n(sH)=-[H]_{n-1}$，遂与偶部同价。由 $(R/L)^\gamma\le C N^{16\gamma}(r/L)^\gamma$ 及 $q_L/q_r\le C r/L$ 得 (1)。

## 质量更大时

充分大固定 $C_*$ 下，若上一节的质量限制失效，则 $U_n\ge ab/2$。因为至少有一份 $D_n$ 大于自身总质量的一半，见[同心壳 (2)](stack.md)。暂记 $A_0=Q(h),B_0=Q(k)$。在复圆 $|s-1|=1-1/N$ 上取正实部平方根 $z$，有
$$
           N^{-1}\le|s|\le2,\qquad
           c_z=\sqrt{\Re s}\ge N^{-1/2},\qquad |z|/c_z\le\sqrt{2N}.
$$
仍用 $2R$ 壳。[扇区证明 (1)–(3)](sector.md)只要求 $(|z|/c_z)g_R/g_r$ 足够小，首个投影上盖的常数至多 $C |z|/c_z$，由沿壁积分的最后一式。$Q(c_z h)\le C Q(h)$，故
$$
       \|\pi(W_{z h}-1)\|_\infty\le C\sqrt N g_R A_0,
       \qquad
       \|\pi(W_{z k}-1)\|_\infty\le C\sqrt N g_R B_0 .
$$
两边的奇部荷为 $Q(z h),Q(z k)$，偶部零均值。按[格面配对](speed.md#两侧的传递)传递，置 $Z=e^{J_s}-1$，每个 $i\le d$ 有
$$
 \begin{aligned}
     L^i|\Delta^i Z|&\le C_d N q_L A_0 B_0,\\
     L^i|\Delta^i(Z-q_L Q(z h)Q(z k))|
            &\le C_d N(R/L)^\gamma q_L A_0 B_0 .
 \end{aligned}
$$
偶部配对多出 $q_L/q_R$，已并入第二行。复配对以实、虚部分开，或直接用双线性形式。$N q_L A_0 B_0\le C N q_L/q_r$ 足够小，故可取对数，另付 $C_d N^2 q_L^2 A_0^2 B_0^2$。圆内使用同一上盖，或用 Lee–Yang 分别对三个非负窗取解析对数，实点核对分支。

除以 $s$ 至多多付 $N$。由 $(1-1/N)^{-n}\le e$，在 $s=1$ 处取 $n$ 项至多另付 $eN$。$s=0$ 的函数值另用两份裸磁窗的 (4) 型格面配对，误差为 $C_d(R/L)^\gamma q_L ab$。合并并以 $U_n\ge ab/2$ 支付，得 (1)。两种情形的距离常数只需固定模型常数，差分阶数只进 $C_d$。

按 01 端的复核，两段中的 $N^{17} q_L/q_r$ 都可收进 $C N^{1+16\gamma}(r/L)^\gamma$，因为 $q_L/q_r\le C r/L$ 且 $r/L\le C N^{-16}$。从而共用奇部的 $N^{7+16\gamma}$，替代初稿的 $N^{18}$。

## 增长的限制

对每一对整数 $n,d$，不等式可如[固定道数稿末节](rank.md)传到实际切线。因常数已经统一，可以在传完以后对所取序列同时使用。没有将阶数与一次格距弱收敛交换。

一般不能使 (1) 的相对误差在固定 $L/r$ 对所有 $n$ 有共同常数。取 01 [纯空带 (1)][band] 的同形正窗双胞，在充分大的固定间隔，双胞首根倒数 $\lambda_+$ 严格大于单胞首根倒数 $\lambda$。门槛读数为各根平方 $x$ 的 $\int_0^x (v/(1+v))^n dv$ 之和。故双胞减两单胞后，其 $n$ 次根趋于 $\lambda_+^2/(1+\lambda_+^2)$，上盖用总方差，下盖仅用最大根旁任意固定小区间。另一方面 $U_n$ 的 $n$ 次根上极限至多 $\lambda^2/(1+\lambda^2)$，由 (1) 所用的正分式支撑及两个几何计数的卷积。因此只取 $d=0$ 已需限制阶数。该例没有推翻全部阶数的单侧速度符号。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[fusion]: ../../20261211-tangent-uniqueness/fk/fusion.md
[band]: ../../20261211-c4-01-dilation-order/rank/band.md
