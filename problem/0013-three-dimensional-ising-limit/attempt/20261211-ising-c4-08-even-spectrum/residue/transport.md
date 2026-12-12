# 有限角共轭足以控制无穷小交换子

采用[角型优化 (1)–(5)](commutator.md)的记号和候选前提。$A$ 非负自伴，$\mathcal V=\operatorname{Dom}\sqrt{1+A}$，$C$ 起初是 $\mathcal V$ 上的 Hermitian 型，$P_\xi=A+2\xi C+\xi^2\ge0$ 对全部实 $\xi$ 成立。记
$$
       R(u)=A[u]-|C[u]|^2/\|u\|^2,\qquad
       K(u,v)=i(C(Au,v)-C(u,Av)).
$$
$R(0)=0$。以下没有假设任何剪切谱总质量的上盖。与[紧交换子稿 (2)](../pencil/compact.md)比较，下面的第一条不要求角共轭差紧，也不必先对角参数在零点给 Lipschitz 上盖。通往压力消项仍须使用物理双簇输入，不能从这一页的抽象结论直接得 $K=0$。

## 正测度的参数集

设有自伴算子 $C_0$，其酉群记作 $V_t=e^{itC_0}$。要求对 $u\in\mathcal V,\ v\in\mathcal V\cap\operatorname{Dom} C_0$ 有 $C(u,v)=\langle u,C_0v\rangle$。设一份正 Lebesgue 测度的可测实数集 $E$ 上，对每个 $t\in E$ 有
$$
 \boxed{\quad
     V_t\mathcal V=\mathcal V,\qquad
        |A[V_tu]-A[u]|\le M_t\|u\|^2\quad(u\in\mathcal V),
                       \qquad M_t<\infty .
      \quad}                                                        \tag{1}
$$
则 $\mathcal V\subset\operatorname{Dom} C_0$，以下 $C$ 也指这个实现。存在 $m_0,m_1,m_2<\infty$ 使
$$
  \boxed{\begin{aligned}
       W[u]:=A[u]-\|Cu\|^2&\ge-m_0\|u\|^2,\\
       |K(u,u)|&\le m_1\|u\|^2+
                     m_2\|u\|\sqrt{R(u)+m_0\|u\|^2}.
  \end{aligned}}                                                     \tag{2}
$$
首式对整个 $\mathcal V$ 成立，次式先在 $\operatorname{Dom}(1+A)^{3/2}$ 使用。因此[压力的低阶界 (2)](commutator.md#精确等价)对任意 $a>0$ 都有某个有限 $b$。若 $K$ 本身有界且范数为 $M$，则第一式的 $m_0$ 可取 $c M^{2/3}$，其中 $c$ 为绝对常数。

### 从部分参数到小区间

记 $\Delta_t[u]=A[V_tu]-A[u]$，有界时亦记其底空间算子为 $\Delta_t$。可先将 $E$ 限于有限区间，再取正测度子集使 $M_t$ 一致有界。具体在 $\mathcal V$ 中取可数稠密表，$A[V_tu]$ 作为允许无穷的函数为 Borel 函数，由 $A$ 有界谱窗穷尽即知。每个给定 $t\in E$ 在 $\mathcal V$ 上作用有界，故逐表上盖足以检验整域上盖。相应负参数有同一上盖，因为 $V_t$ 在该域满射。两参数相减后由群律给两倍上盖。差集包含零的开邻域，取该子集指标函数与其平移作内积，在零点连续且严格正即可。因此存在 $\delta>0$ 和 $M<\infty$ 使得
$$
             \|\Delta_t\|\le M\qquad(|t|\le\delta).
$$
由相加得到整个实轴上的图不变性及紧参数段图作用一致有界。

群在 $\mathcal V$ 图上也强连续。确实轨道的图矩阵元用 $A$ 截断可见为可测。将 $V_s u$ 对光滑紧支时间窗积分，得到的向量在图中沿群强光滑，只需把导数落在窗上。由局部图有界及底空间强连续，时间近似单位所得向量在图中弱趋于 $u$。故这些积分向量的线性张成在图中稠密，图强连续性由统一上盖推广到全域。积分向量也在 $C_0$ 的各阶域内。

### $W$ 的下界

对一枚上述光滑向量 $u$，取 $\eta\in C_c^\infty(-\delta,\delta)$ 实，$\|\eta\|_2=1$。在对数长度上将 $v(x)=\eta(x)V_{-x}u$ 代入非负型 $\mathfrak q$。对每个 $x$，$C$ 作用于所用光滑群向量时由 $C_0$ 给出。由 $p=-i\partial_x$ 与 $p V_{-x}u=-C_0 V_{-x}u$，
$$
    0\le\mathfrak q[v]
      =\|\eta'\|^2\|u\|^2+\int |\eta(x)|^2
                         (A[V_{-x}u]-\|C_0u\|^2)\,dx .
$$
故 $\|C_0u\|^2\le A[u]+(\|\eta'\|^2+M)\|u\|^2$。由图稠密性和 $C_0$ 闭性得 (2) 首行及所称算子域。此时原型在整个 $\mathcal V$ 上与该实现相符。若已知 $\|\Delta_t\|\le M|t|$ 对所有 $t$，取长度 $l$ 的缩放窗给 $m_0\le c_1/l^2+c_2 M l$，优化得所述 $2/3$ 次幂。$M=0$ 时直接令 $l\to\infty$。下节说明有界 $K$ 如何给这个全轴界。

### 磨光一次

固定实非负 $\chi\in C_c^\infty(-\delta,\delta)$，积分一。取
$$
       \bar A[u]=\int \chi(t) A[V_tu]dt=A[u]+\langle u,Bu\rangle ,
                    \qquad B=\int\chi(t)\Delta_t\,dt .
$$
只取弱算子积分，$\|B\|\le M$，$\bar A$ 为非负闭型。由移动时间窗，
$$
       \left.\frac d{ds}\bar A[V_su]\right|_{s=0}
                =-\int\chi'(t)\Delta_t[u]dt .
$$
右边绝对值至多 $M\|\chi'\|_1\|u\|^2$。对 $u\in\operatorname{Dom} A$，$\bar A$ 对应算子在 $u$ 上即 $Au+Bu$。不需 $V_tu$ 对 $t$ 在 $\mathcal V$ 中可微，因为
$$
     \bar A[V_su]-\bar A[u]\ge2\Re\langle (A+B)u,(V_s-I)u\rangle .
$$
用正负两个方向及底空间可微性，得上述导数恰为 $2\Re\langle (A+B)u,i C u\rangle$。在这个实配对中可以从 $C$ 减去任意实常数。对 $u\ne0$ 取 $\mu=C[u]/\|u\|^2$，则
$$
 \begin{aligned}
       |K(u,u)|&\le M\|\chi'\|_1\|u\|^2+
                       2M\|u\|\|(C-\mu)u\|,\\
       \|(C-\mu)u\|^2&=R(u)-W[u]\le R(u)+m_0\|u\|^2 .
 \end{aligned}
$$
这就是 (2)。只用角差有界，未把差除以参数后假定其在算子范数下有界。

## 从小交换子恢复酉群

若起初只知 $|K[u]|\le a A[u]+b\|u\|^2$，则 $C$ 由 $\mathcal V\to\mathcal N$ 的连续对称算子给出，见[角型优化稿的二幂证明](commutator.md#优化频率)。它在 $\mathcal V$ 上本质自伴，闭包的群保持 $\mathcal V$，而且
$$
                 A[V_tu]-A[u]=\int_0^t K(V_su,V_su)\,ds .
                                                                    \tag{3}
$$
这里 $K$ 已按 $\mathcal V$ 连续型延拓。说明从型得到群的域细节。令 $L=1+A,\ P_n=(1+L/n)^{-1}$。由 $i[L,C]=K$ 在 $\operatorname{Dom}L$ 上的伴随配对，
$$
      [C,P_n]=\frac1n P_n[L,C]P_n .
$$
此式先在 $\mathcal V$ 配对，两个 $P_n$ 将底空间送入 $\operatorname{Dom}L$。右边在底空间一致有界且强趋零，因为 $n^{-1/2}L^{1/2}P_n$ 一致有界并逐向量强趋零。给定 $z\in\operatorname{Dom}C^*$，用该式配 $\mathcal V$ 测试可知 $CP_nz=P_nC^*z+[C,P_n]z$。故 $P_nz$ 在图中逼近 $z$，证明本质自伴。

置 $C_n=P_n C P_n$。它是有界自伴算子，且 $i[L,C_n]=P_n K P_n$ 为型。对 $e^{itC_n}$ 作用的 $L$ 型求导，得其在 $\mathcal V$ 的图放大至多 $\exp((a+b)|t|/2)$。$C_n\to C$ 在核 $\mathcal V$ 上逐点成立，因此强预解收敛，酉群在每个固定参数强收敛。前者可在 $(C\pm i)\mathcal V$ 的稠密像上用预解恒等式验证，后者由有界连续谱函数的强收敛得到。闭图下半连续性给 $V_t$ 同一图上盖，负参数给逆。零点附近的图范数收敛与图弱收敛合用，得图强连续。最后沿 $V_tu$ 微分有界谱函数 $L P_n$ 的配对，用 $i[LP_n,C]=P_n K P_n$，积分后去掉 $n$ 得 (3)。这一步只对底空间可微的 $\mathcal V$ 向量使用。

当 $|K[u]|\le M\|u\|^2$，(3) 给全轴 $\|\Delta_t\|\le M|t|$。若已是[优化式 (1)](commutator.md#精确等价)，因 $C[u]$ 沿群不变，$R[V_tu]-R[u]=\Delta_t[u]$，故
$$
         |\Delta_t[u]|
               \le\frac{e^{a|t|}-1}{a}\,(a R(u)+b\|u\|^2),
                                                                    \tag{4}
$$
$a=0$ 按极限。反过来，若给定群保持 $\mathcal V$、$\mathcal V\subset\operatorname{Dom} C$，只要在 $u\in\operatorname{Dom}(1+A)^{3/2}$ 的图核上有
$$
    \liminf_{t\downarrow0}\frac{A[V_{\pm t}u]-A[u]}t
                                    \le a R(u)+b\|u\|^2
$$
对两个符号成立，便已给[角型优化式 (1)](commutator.md#精确等价)。确实 $A[V_{\pm t}u]-A[u]\ge 2\Re\langle Au,(V_{\pm t}-I)u\rangle$。允许正负方向各自沿不同子列检验。

## 不必是底空间有界差

以下给一个不优化频率的弱条件。设 $C$ 的自伴实现满足 $\mathcal V\subset\operatorname{Dom} C$ 且 $V_t$ 在图中强连续并保持 $\mathcal V$。取一枚实非负光滑紧支概率窗 $\chi$，记
$$
         B=\int\chi(t)\Delta_t dt,\qquad
         B'=-\int\chi'(t)\Delta_t dt .
$$
先都按型。若对每个 $\epsilon>0$ 有常数 $c_\epsilon<\infty$，满足
$$
     \|Bu\|\le\epsilon\|u\|_{\mathcal V}+c_\epsilon\|u\|,\qquad
     |B'[u]|\le\epsilon\|u\|_{\mathcal V}^2+c_\epsilon\|u\|^2 ,
                                                                    \tag{5}
$$
其中 $B$ 对 $\mathcal V$ 向量有底空间代表，则
$$
        |K[u]|\le\epsilon A[u]+c'_\epsilon\|u\|^2
                           \qquad(\epsilon>0).
                                                                    \tag{6}
$$
确实上节的磨光微分仍给 $K[u]=B'[u]-2\Re\langle Bu,i C u\rangle$，$C:\mathcal V\to\mathcal N$ 有界由闭图定理。将 (5) 的 $\epsilon$ 取得更小并使用 Young 不等式即可。一个例子是 $\|Bu\|\le c\|(1+A)^{\theta/2}u\|$ 及 $|B'[u]|\le c\|(1+A)^{\theta/2}u\|^2$，$0\le\theta<1$。这里只要求两份平均差的估计，不对逐个实参数的差提出算子上盖。

若改在 (5) 第一式用 $\sqrt{R(u)}$ 代替 $\|u\|_{\mathcal V}$，次式用 $R(u)$ 代替 $\|u\|_{\mathcal V}^2$，并有 $W\ge-m_0$，则同样得到 (6) 的优化版，以 $R(u)$ 代替 $A[u]$。一般的 (6) 自身只控制 $\xi=0$，不能直接套用[全频优化 (1)](commutator.md)。

## 中心局部化

对[中心表示](../../20261211-ising-c4-07-radial-comparison/orbit/center.md#中心在角空间上的作用)中沿伸缩光滑的实函数 $f$，记 $B_f=\beta(f)$。由 $[C,B_f]=-iB_{\dot f}$，在群保持 $\mathcal V$ 且 $C$ 于此域有算子代表时，有
$$
               V_t B_f V_{-t}=B_{f\circ\sigma_t} .
$$
具体将 $V_{-t}B_{f\circ\sigma_t}V_t$ 在两个 $\mathcal V$ 向量间微分，导数为零。对所有连续中心函数由磨光稠密性延拓。由 $[A,B_f]=-i(CB_{\dot f}+B_{\dot f}C)$，把 $A$ 换成 $V_t^* A V_t$，其与 $B_f$ 的型交换子仍为同一式。因此 $\Delta_t$ 与全部这些中心乘子按型对易。它若有底空间有界代表，则也与对应谱投影对易。物理中心在 $\lambda$ 处是 $\beta(f\circ\sigma_{-\log\lambda})$，所以有界角差在物理直积分中也保持每枚中心。对 $\lambda$ 的零谱可补零。此结论不表示 $C$ 在物理中心上按点分解。

这允许先在总质量可无穷的测度上进行角共轭，再在任意有限中心片上使用有界的 $\Delta_t$ 或 (2) 导出的物理图上界。若仅有某些紧中心上的角差上界，且常数随紧集发散，不可据此推出全局 (1)。

## 一个真正无界的交换子

作为范围核验，令 $\mathcal N=L^2(\mathbb R,dy)$，$C=-i\partial_y$，$A=C^2+2+\mathbf1_{\{y>0\}}$。所有 $P_\xi=(C+\xi)^2+2+\mathbf1_{\{y>0\}}$ 非负。角共轭差是两个平移阶跃之差，范数至多一，在 $t\to0$ 时不按算子范数趋零。$K$ 作为型是负的原点取值平方，即 $K[u]=- |u(0)|^2$，不可能由底空间有界算子给出。它仍满足 (2) 的低阶估计。这个例子只测试角型条件的严格性，未给出 Ising 的物理实现。
