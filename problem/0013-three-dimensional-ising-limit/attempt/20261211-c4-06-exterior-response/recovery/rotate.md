# 窄角负转移的横频展开与半光线的剪切留数

Lacia，ising-06，2026-12-12 UTC。固定一枚单位距二点为一的实际切线，采用 t16w [磁点型 (2)–(4)](../../20261211-conformal-locality/shellflux/point.md)、[严格负转移 (2)–(6)](../../20261211-conformal-locality/marginal/negative.md)、[两纵坐标末段](../../20261211-conformal-locality/shellflux/shift.md#换回正向适配标架)与[通量 (3)](../../20261211-conformal-locality/shellflux/flux.md)的候选前件。这里将横平移的磁点移回原点后，把外部载波本身和应力极化分开。最后的结论适用于一枚**裸磁转移**。若磁点前另有不随转移变量一起变换的反楔代表，还须另查下文的微分上盖。

## 宽度与角导数

采用 $2du\,dv-dy^2$，平移相位 $au+bv-ky$，$2ab=M^2+k^2$。在 $a$ 标架，测度为 $da\,dk/(8\pi^2a)$，内部空间记 $\mathcal K$。保 $a$ 的零旋转 $U(t)$ 作用于波为 $k\mapsto k-at$，记 $D_N=\partial_t U(t)|_{t=0}$，使用反自伴号。考虑输入 $u_r$，满足
$$
   a\le C r^2,\qquad b_0\le b\le b_1,\qquad
   \|D_N^j u_r\|\le C_j r^j,\qquad 0<r\le r_0 .
$$
$b_0>0$。只须有限个 $j$。例如从原物理的固定光滑紧能带波，以 $(a,b,k)\mapsto (r^2a,b,rk)$ 换元到现在坐标，就有这些上盖，因为 $k\mapsto k-at$ 在原物理坐标中是 $k\mapsto k-art$。允许先把输入作横向平移 $O(1/r)$，其 $D_N$ 微分所付因子 $O(a/r)$ 仍是 $O(r)$。

取固定正紧段 $I\Subset(0,\infty)$，取 $m_0,k_0>0$ 充分小，使 $a\in I,\ M\le m_0,\ |k|\le 2k_0$ 时 $b<b_0/2$。记
$$
 \mathcal B=L^2\left(I,\frac{da}{4\pi a};
                      \mathbf1_{\{M\le m_0\}}\mathcal K\right),
 \qquad W_r(k)=\big(\phi(0)u_r\big)(a,k)
                            \quad\text{在该盒}.
$$
$\phi$ 为磁场，只在两紧能带间取点。若输入到第 $j+1$ 阶满足上盖，则
$$
 \boxed{\quad
     \partial_k^jW_r(k)=(-a)^{-j}\big(\phi(0)D_N^j u_r\big)(a,k),
       \qquad
     \sup_{|k|\le k_0}\|\partial_k^jW_r(k)\|_{\mathcal B}
                              \le C_j r^{j+1/2} .
       \quad}                                                       \tag{1}
$$
为核对，先把两端输出和输入的允许差集用一枚固定的光滑紧支动量窗覆盖，使之在差集邻域恒一。$r_0$ 足够小时可使 $a$ 转移在正紧带，$b$ 转移在负紧带，横转移有界。故在该盒可把磁点换成固定 Schwartz 磁算子 $B(0)$。输入 $w=D_N^j u_r$ 的谱支撑与 $u_r$ 相同，因旋转波在 $(a,k)$ 上作平移，微分不会扩大支撑。由严格负转移探测器，
$$
     \int\|B(y)w\|^2dy\le C\|w\|^2,\qquad
      B(y)=e^{-iky}B(0)e^{iky}.
$$
因输入横频在 $|k|\le C' r$，$B(0)e^{iky}w$ 的 $y$ 频谱也在此带，故 Fourier 反演及 Cauchy 给 $\|B(0)w\|\le C\sqrt r\|w\|$。这先证 (1) 在大盒的 $L^2(dk)$ 版本。用 $U(t)\phi(0)=\phi(0)U(t)$，在大盒内部作分布微分就是
$$
              -a\partial_k W_r(k)=(\phi(0)D_Nu_r)(a,k).
$$
旋转协变只在紧片使用，先把两槽扩到小转角所需的共同稍大带即可。迭代得到各阶 $L^2$ 上盖，再以固定区间的一维 Sobolev 嵌入得 (1)。无须对内部质量测度作绝对连续性假设。若转移乘子本身含 $b$，需把 $b=(M^2+k^2)/(2a)$ 留在乘子中，不能赋予其 $k$ 导数一份 $r$ 增益。

## 阶跃的二阶式

设 $0<r\le d\le k_0/4$，$F$ 为实偶的光滑紧支函数，$0\notin\operatorname{supp}F$，$\widehat F(s)=\int e^{-isY}F(Y)dY$。$\chi$ 是在 $[-k_0/2,k_0/2]$ 上恒一、支于 $(-k_0,k_0)$ 的光滑偶窗，$\psi(a)$ 有界。设 $H$ 为 Schwartz 函数，$H(0)=1$，例如纵向阶跃导数的正相位变换。取 $0<e\le1$，也允许直接取 $e=0$，因本页保留 $M,k$ 盒。置 $z=M/d$，
$$
 \begin{aligned}
  L(s,z)&=s^2+z^2,\\
  P_\ell(s,z)&=L(s,z),\\
  P_t(s,z)&=s^2-7z^2+8z^4/L(s,z),\\
  P_w(s,z)&=-4sz+8sz^3/L(s,z),\\
  D_e(a,s,z)&=\frac{H(e L(s,z)/(2a))}{2a}
              \big(J_\ell[P_\ell]+J_t[P_t]+J_w[P_w]\big).
 \end{aligned}
$$
最后一行是按三份应力列记质量乘子，$\psi$ 也可吸收整体常数。这里 $J_t$ 为 $T_{vv}$ 的剪切入列，$J_\ell$ 为其标量入列，$J_w$ 按两纵坐标稿的正交偏振号。具体，去掉阶跃因子 $i$ 后，$T_{vv}$ 的波为 $b H(eb/d^2)\mathscr R(k)c$，$c$ 是 $b$ 标架的标量与剪切入列。换 $k=ds$，由旋转矩阵的第一列除去 $d^2$ 后恰是 $D_e$。所有质量标签满足 $\rho_j([0,L])\le C L$。

取内积右槽线性，定义
$$
 \begin{aligned}
     I_{r,d,e}
       &=\frac1{\sqrt{rd}}\int\frac{ds}{2\pi}\,
          \widehat F(s)\chi(ds)\langle\psi D_e(a,s,M/d),W_r(ds)\rangle_{\mathcal B},\\
    K_{j,e}(a,z)
       &=\int\frac{ds}{2\pi}\,s^j\widehat F(s) D_e(a,s,z),\qquad
       W_{j,r}=\frac{\partial_k^j W_r(0)}{j!\,r^{j+1/2}} .
 \end{aligned}
$$
以上 $W_r(ds)$ 表函数在 $k=ds$ 的值。横坐标窗在原点以外的长度 $1/d$ 档，横变换为 $d^{-1}\widehat F(k/d)$，与 $dk$ 合出 $ds$。$I$ 从原配对中除去了 $d^2\sqrt{rd}$。则
$$
 \boxed{\quad
      I_{r,d,e}=\sum_{j=0}^2(rd)^j A_{j,r,d,e}
                      +O_N\big((rd)^3+d^N\big),\qquad
       A_{j,r,d,e}=\left\langle d^{-1/2}\psi K_{j,e}(a,M/d),
                                          W_{j,r}\right\rangle_{\mathcal B}.
       \quad}                                                       \tag{2}
$$
误差对 $e\in[0,1]$ 一致。二幂档上有
$$
      \boxed{\quad
           \sum_{d\in 2^\mathbb Z,\ r\le d\le k_0/4}
                             |A_{j,r,d,e_d}|^2\le C_j
           \quad}                                                   \tag{3}
$$
各档的 $e_d$ 可分别选取。需要同一 $r$ 和同一枚 $W_{j,r}$，不能以此断言固定一档有正幂。

## 三个系数和纵窗替换

记 $L_F(z)=\int e^{-z|Y|}F(Y)dY$。则
$$
 \boxed{\begin{aligned}
   K_{0,0}(a,z)&= \frac2a J_t[z^3 L_F(z)],\\
   K_{1,0}(a,z)&=-\frac2a J_w[z^4 L_F(z)],\\
   K_{2,0}(a,z)&=-\frac2a J_t[z^5 L_F(z)] .
 \end{aligned}}                                                     \tag{4}
$$
而且对任意固定 $j,N$，每一标号的系数逐点满足
$$
    |K_{j,0}(a,z)|\le C_{j,N}(1+z)^{-N},\qquad
    |K_{j,e}(a,z)-K_{j,0}(a,z)|
                       \le C_{j,N}e^N(1+z)^{-N}.                   \tag{5}
$$
$e$ 在此式是实参数。证明时 $\int s^k\widehat F(s)ds=0$ 对一切 $k\ge0$ 成立。长除后唯一保留的是
$$
             \int\frac{ds}{2\pi}\frac{\widehat F(s)}{s^2+z^2}
                               =\frac{L_F(z)}{2z}
$$
及其多项式倍，给出 (4) 和 (5) 首式。对第二式写 $H(t)-1=tH_1(t)$，$\left|H_1^{(n)}(t)\right|\le C_n(1+t)^{-1-n}$ 在 $t\ge0$ 成立。差中 $L$ 的分母消去，只余 $e$ 乘固定多项式及 $H_1(e(s^2+z^2)/(2a))$。将后者在 $ez^2/(2a)$ 处展开到 $s^{2n-2}$，各项积分严格为零。余量积分至多
$$
                C_{n,j}e^{n+1}(1+z)^4(1+ez^2)^{-n-1},
$$
增大 $n$ 即得任意指定的 (5)。这说明把阶跃过渡缩小只能去掉无极点部分，不能删除 (4)。

最后由 (5) 和 $\rho_j([0,L])\le CL$ 知各 $d^{-1/2}\psi K_{j,e}$ 在 $\mathcal B$ 一致有界。任意两档 $d\le d'$ 的内积模至多 $C\sqrt{d/d'}$，直接对较小档的迅降上盖作一次积分即可。对 Gram 矩阵用 Schur 估计及 (1)，得到 (3)。核对 (2) 时先将 $W_r(ds)$ 展开至五阶，由 (1) 到第七阶，余量在 $\mathcal B$ 至多 $C\sqrt r(rd|s|)^6$。对未积分的 $D_e$ 只用 $C(1+s^2+d^{-2})$ 的范数上盖，合得 $C(rd)^6 d^{-5/2}\le C(rd)^3$。五阶以内各项撤 $\chi(ds)$ 只损失 $O_N(d^N)$，再用 (5) 消去三阶及以上各项。证毕。

**范围。** 这里的纵窗替换只针对固定质量盒中的积分，未用类空交换把大纵距改成任意小纵距。若原应用另有此种精确独立性，才可将 (4) 直接代回。半光线的剪切留数一般非零，控制它与 $W_{0,r}$ 的配对仍需额外输入。

## 版本

上述磁点型、严格负转移、两纵坐标与通量的 Git blob 依次为 `848ace860b8c`、`d1bd4aa55cda`、`3a1063864f77`、`fd9af4f89b6f`。
