# 共同纵坐标双磁插入的能带界

**第三批，候选条件定理。** 沿用[窄磁窗矩 (1)](line.md)。另用 t16x [实时间能量 (1)–(5)](../../20261211-ising-kac-fold/modular/energy.md)的磁场构造、锥谱和局域性，t16w [有限带类空点对](../../20261211-conformal-locality/light/vertex.md#固定能带及两种次序)及[两枚横窗 (1)–(3)](../../20261211-conformal-locality/shellflux/pair.md)。固定一枚实际磁切线。普通能量记为 $A$，$P_N=\mathbf1_{A\le N}$，$\mathcal E_s$ 的范数为 $\|(1+A)^s\cdot\|$，负指数取完备化。记 $\delta=\beta-1/2\in(0,1/4)$。

## 两个槽的界

取横轴上两个区间 $I,J$，均在某个固定有界区间内，
$d=\min(1,\operatorname{dist}(I,J))>0$。设 $f\in L^2(I)$、$h\in L^2(J)$。在紧能量带上用类空点对定义
$$
     B(f,h)=\iint f(y)h(z)
             \phi(0,0,y)\phi(0,0,z)\,dy\,dz .
$$
两点在同一普通时间和同一纵坐标，先置于原点。未扣去真空。对 $1\le N\le M$ 有
$$
 \boxed{\quad
  \|P_M B(f,h)P_N\|
       \le C\|f\|_2\|h\|_2\big(N^\beta+M^{2\delta}+d^{-2\delta}\big).
 \quad}                                                             \tag{1}
$$
$C$ 只依赖横窗所在的固定大区间及所引上盖。改用一个横窗的单磁线 $\Phi(f)$，则
$$
 \boxed{\quad
  \|P_M\Phi(f)P_N\|
              \le C\|f\|_2(N^{\beta/2}+M^\delta).
 \quad}                                                             \tag{2}
$$
因而
$$
 \begin{array}{ll}
   B(f,h):\mathcal E_s\to\mathcal E_{-s},
               &s>\max(\beta/2,2\delta),\\
   \Phi(f):\mathcal E_s\to\mathcal E_{-s},
               &s>\max(\beta/4,\delta).
 \end{array}                                                         \tag{3}
$$
这里及以后都可选 $s<1/2$。第一式的范数至多 $C_s d^{-2\delta}\|f\|_2\|h\|_2$。第二式加强 t16w [磁线型 (1)](../../20261211-conformal-locality/shellflux/line.md)中较低一端的能量次数。两式适用于任一固定单位类空直线，只需按 Poincaré 变换搬回并用能量锥。

## 谱分离

先取光滑紧支横窗，二次范数各为一。取实偶 Schwartz 纵窗 $\omega$，其 Fourier 变换在 $[-1,1]$ 为一，支于 $[-2,2]$。记
$$
        F_R=\xi(\omega_{1/R}\otimes f),\qquad
        G_R=\xi(\omega_{1/R}\otimes h),\qquad R\ge1,
$$
同时表示两枚乘法算子。由[窄磁窗 (1)](line.md)可在 $P_N$ 上取二者的乘积，普通能量图内的时间平移保持同一上盖。单磁读数夹在两个带内时，纵向动量差至多 $M+N$，因正能锥上纵向动量绝对值不超过 $A$。所以 $R\ge 4M$ 时 $P_M F_R P_N=P_M\Phi(f)P_N$。可先由紧谱下的平移乘子直接取卷积，再认作点核。这给 (2)。

双磁读数只有**总**纵向转移有界。考虑 $R\ge4M$ 及一笔
$$
            F=F_{2R}-F_R,\qquad G=G_{R'}\quad(R'=R\text{ 或 }2R).
$$
取 $\xi_1=P_M\xi_1,\ \xi_2=P_N\xi_2$ 为单位向量，令 $F(t)=e^{itA}F e^{-itA}$，写
$$
       U(t)=\langle F(t)^*\xi_1,G\xi_2\rangle,\qquad
       W(t)=\langle G^*\xi_1,F(t)\xi_2\rangle .
$$
两者均为连续有界函数，
$$
      |U(t)|+|W(t)|\le C(M^\beta+R^{2\delta}).
$$
这里须改进高度不等时的 $M^\beta$ 费用，后文另作。先注意
$$
 \begin{aligned}
      \operatorname{supp}\widehat U&\subset(-\infty,-R+2M],\\
      \operatorname{supp}\widehat W&\subset[ R-2M,\infty),\\
                             U(t)&=W(t) \qquad (|t|<d).
 \end{aligned}                                                       \tag{4}
$$
约定 $e^{ipt}$ 对应频率 $p$。第一式中 $F(t)^*$ 的转移纵动量绝对值至少为 $R$，输出普通能量至少为 $R-M$。该槽反线性，故净时间频率至多为 $-R+2M$。第二式同理用另一端。严格证明可先把中间态投到任一紧能带，用平移谱和纵窗的 Fourier 支撑验证上式，再取强极限。固定 $t$ 下范数连续，由共同上盖可在温和分布中取限。第三式先把纵窗截到大紧集，因横向相隔 $d$，在相应不同时刻的两份局域谱投影强对易，由实时间磁网及局域性。在两带输入上即可交换两个闭算子的型配对，亦可先截断两算子的谱。按实时间能量图或窄磁窗稿的最后一步去掉纵向空间截断。复窗分实虚部使用。

取光滑频率乘子 $\chi$，在 $p\le-1/3$ 为一，在 $p\ge1/3$ 为零。由 (4)，
$$
             U=\chi(D_t/R)(U-W).
$$
$\chi$ 的逆 Fourier 变换在零点外为 Schwartz 衰减的光滑函数，具体对 $t\ne0$ 可用 $\chi'$ 的逆变换除以 $-it$。若 $Rd\ge1$，则
$$
       |U(0)|\le C_K(Rd)^{-K}(M^\beta+R^{2\delta})
                         \qquad(K\ge1).                             \tag{5}
$$
确实 $U-W$ 在零附近为零，故零处只需对 $|t|\ge d$ 的核作绝对积分。此处可以先在开区间 $|t|<d/2$ 作为分布恒等式计算，卷积的一侧由离对角的光滑核给连续代表，再令 $t=0$。

## 去掉较高能带的多余次数

(5) 若只取 $R\asymp M$、$d\asymp M^{-1}$，$M^\beta$ 未必受 (1) 上盖。此时把两横窗也切成尺度 $1/R$ 的小片。具体令 $f_i,h_j$ 支于 $[i/R,(i+1)/R]$ 与 $[j/R,(j+1)/R]$，用不交的区间分片即可。由[窄磁窗 (2)–(3)](line.md)的证明，任一 $R'\in[R,2R]$，
$$
     \|\xi(\omega_{1/R'}\otimes f_i)P_M\|
                          \le C R^\delta\|f_i\|_2 .                  \tag{6}
$$
确实取 $s=1/R$，给出高面后的均值至多
$C R^\beta\|f_i\|_1\le C R^\delta\|f_i\|_2$，次高斯尺度至多 $C R^\delta\|f_i\|_2$，且 $s M\le1$。对 Schwartz 纵窗按该稿末段分片，仍有相同估计。横向切口可由内侧光滑逼近，端点属零测集。

若 $R d\ge1$，逐片在 (4) 用间隔
$d_{ij}=\max(d,(|i-j|-1)/R)$，在 (5) 用 (6) 乘到两端。$d_{ij}$ 的第二项即使大于一也可使用，因 (4) 的局域性只用实际距离。两片费用至多
$$
          C_K R^{2\delta}(R d_{ij})^{-K}
                          \|f_i\|_2\|h_j\|_2 .
$$
矩阵 $(R d_{ij})^{-K}$ 的行、列和至多 $C_K (Rd)^{1-K}$，$K>1$。故由 Cauchy 有
$$
       \|P_M (F_{2R}-F_R)G_{R'}P_N\|
                    \le C_K R^{2\delta}(R d)^{1-K},
                         \qquad R\ge4M,\quad R d\ge1 .              \tag{7}
$$
等时配对与普通乘积相同，所需乘积的入域由窄磁窗稿 (1) 及 Hölder。交换两枚场同样适用。

## 回到类空点对

取 $R_0=\max(4M,1/d)$。按 $R=2^j R_0$ 对 $F_R G_R$ 作差，每次为 (7) 的两笔。选 $K>1+2\delta$，所得总费用至多 $C R_0^{2\delta}$。起始项用窄磁窗稿 (1) 直接将整份乘积作用于 $P_N$，至多 $C(N^\beta+R_0^{2\delta})$。于是得到 (1) 中的次数。

确认极限。紧能带下的等时乘积矩阵元在相隔的两横窗上就是类空双点核。可先取两份紧支光滑空间窗，在两个时间上各用独立的光滑近似单位，把一枚场作用到左槽，另一枚作用到右槽。由普通能量图上的连续性，极限是等时乘积配对。由严格类空区的点核光滑性，亦为点核的逐点积分。对非紧支纵窗作空间截断，还需核的增长上盖。固定 $d$ 时，移到任意 $x,x'$ 的等时点对均留有同一局部类空余量。按所引有限带类空点对证明，局部 Fourier 截断的温和分布上盖随两纵坐标至多多项式增长，次数在固定 $d$ 及固定能带下可固定。故两份 Schwartz 纵窗可直接使用。再令 $R\to\infty$，逐点积分收敛至 $B(f,h)$。由 (7) 这也是带间算子范数极限。一般横窗由二次范数逼近。

在 (1)、(2) 分别对两端能量取二幂段，$M\ge N$ 时除以 $M^s N^s$。双磁的首项为 $N^{\beta-2s}(N/M)^s$，第二项为 $M^{2\delta-s}N^{-s}$，常数项直接求和。单磁同理，另一半带取伴随。故有 (3)。

**使用范围。** 对 $\eta\in C_c^\infty(I\times J)$，按固定横区间的 Fourier 级数给出的张量分解，$\sum \|f_i\|_2\|h_i\|_2$ 有限，故 (3) 定义 $B_\eta$，与紧带内的原点核相同。这里没有从乘积窗上盖推出对任意 $\eta$ 的 $L^2(I\times J)$ 连续性。$d^{-2\delta}$ 是实际的分离费用，未在 $d=0$ 断言连续型。
